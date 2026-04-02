import json
from google import genai
from config import GEMINI_API_KEY, GEMINI_MODEL, TRAITS
from questions import QUESTIONS


def initialize_traits() -> dict:
    return {trait: 0 for trait in TRAITS}


def apply_answer(traits: dict, trait_deltas: dict) -> dict:
    for trait, delta in trait_deltas.items():
        if trait not in traits:
            continue

        next_value = traits[trait] + delta
        if trait == "emotional_expression":
            traits[trait] = next_value
        else:
            traits[trait] = max(0, next_value)
    return traits


def build_answer_summary(questions, answers) -> str:
    lines = []
    for i, (question, ans_index) in enumerate(zip(questions, answers)):
        option_label = question["options"][ans_index][0]
        lines.append(f"Q{i + 1}: {question['text']}\nAnswer: {option_label}")
    return "\n\n".join(lines)


def get_trait_bounds() -> dict[str, dict[str, int]]:
    bounds = {}
    for trait in TRAITS:
        min_score = 0
        max_score = 0

        for question in QUESTIONS:
            deltas = [option[1].get(trait, 0) for option in question["options"]]
            min_score += min(deltas)
            max_score += max(deltas)

        bounds[trait] = {"min": min_score, "max": max_score}

    return bounds


def normalize_trait_score(score: int, min_score: int, max_score: int) -> int:
    spread = max_score - min_score
    if spread <= 0:
        return 50
    return round(((score - min_score) / spread) * 100)


def infer_trait_notes(traits: dict) -> list[str]:
    notes = []

    if traits["analytical"] >= 7 and traits["emotional_intensity"] >= 7:
        notes.append(
            "You think in a structured way, but your inner reactions are still intense; logic manages your feelings, it does not erase them."
        )

    if traits["emotional_intensity"] >= 7 and traits["emotional_expression"] <= 2:
        notes.append(
            "You feel things more deeply than you show, so other people may underestimate how much hits you."
        )

    if traits["emotional_expression"] >= 5 and traits["emotional_intensity"] <= 4:
        notes.append(
            "You are relatively open on the outside, but your external expression can move faster than your deeper attachment."
        )

    if traits["drive"] >= 5 and traits["adaptability"] >= 5:
        notes.append(
            "You are not just persistent; you can redirect without losing momentum."
        )

    if traits["social_style"] >= 5 and traits["decisiveness"] >= 5:
        notes.append(
            "You can be socially aware without becoming passive; you still move when a decision is needed."
        )

    return notes


def build_trait_summary(traits: dict) -> str:
    bounds = get_trait_bounds()
    lines = []

    for trait in TRAITS:
        score = traits[trait]
        min_score = bounds[trait]["min"]
        max_score = bounds[trait]["max"]
        normalized = normalize_trait_score(score, min_score, max_score)
        lines.append(
            f"{trait}: raw={score}, normalized={normalized}/100, range={min_score}..{max_score}"
        )

    notes = infer_trait_notes(traits)
    if notes:
        lines.append("")
        lines.append("Pattern notes:")
        lines.extend(f"- {note}" for note in notes)

    return "\n".join(lines)


def extract_json_object(raw_text: str) -> str:
    raw = raw_text.strip()

    if raw.startswith("```"):
        parts = raw.split("```")
        raw = parts[1] if len(parts) > 1 else raw
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    start = raw.find("{")
    end = raw.rfind("}")
    if start == -1 or end == -1:
        raise ValueError("Gemini response did not contain a valid JSON object.")

    return raw[start : end + 1]


def generate_analysis(traits: dict, answer_summary: str) -> dict:
    if not GEMINI_API_KEY:
        raise ValueError("Missing Gemini API key.")

    client = genai.Client(api_key=GEMINI_API_KEY)

    trait_text = build_trait_summary(traits)

    prompt = f"""Write in second person ("you"), not third person.
Avoid clinical or academic tone.
Sound like a sharp personal observation, not a report.
Include at least one line that feels unexpectedly accurate and slightly confronting.
Write in a way that makes the user feel recognized, not just described.

Do not assume low emotional_expression means low emotional_intensity.
Detect contradictions, especially combinations like analytical thinking with high emotional intensity.
Highlight the difference between what happens internally and what you show externally.

Keep every section specific, direct, and grounded in the answers below.
No generic phrases. No astrology tone. No filler.

Avoid poetic metaphors or overly decorative language.
Prefer sharp, grounded phrasing over artistic wording.

Include one sentence that points out a behavior the user likely does but may not consciously notice.
Make it specific and slightly confronting, but not harsh.
You MUST include a field called "needle_insight".
needle_insight must be:
- exactly one sentence
- highly specific to the user's behavior
- slightly confronting
- something they likely do but may not consciously notice
This is the most important part of the output.
Do NOT skip it. Do NOT make it generic.
needle_insight should be the sharpest and most memorable line in the entire output.

TRAIT SCORES:
{trait_text}

SITUATIONAL RESPONSES:
{answer_summary}

Return ONLY valid JSON with exactly this structure:
{{
  "core_pattern": "...",
  "hidden_strength": "...",
  "blind_spot": "...",
  "future_prediction": "...",
  "needle_insight": "...",
  "final_line": "..."
}}

Rules:
- Each value must be no more than 2 sentences.
- "needle_insight" must be exactly 1 sentence.
- "final_line" should be 1 sentence.
- Make the writing feel personal, sharp, and accurate.
- Do not flatten emotional reserve into emotional emptiness.
- If the person has internal contradictions, name them clearly.
- Do not use report language, therapy language, or vague motivational language.
- Return only raw JSON.
- No markdown.
- No extra text."""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    raw = extract_json_object(response.text)
    parsed = json.loads(raw)
    parsed.setdefault("needle_insight", "—")
    return parsed
