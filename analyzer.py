import json
import time
from collections import Counter
from google import genai
from config import GEMINI_API_KEY, TRAITS
from insight_library import INSIGHTS
from questions import QUESTIONS


PRIMARY_GEMINI_MODEL = "gemini-2.5-flash"
FALLBACK_GEMINI_MODEL = "gemini-2.0-flash"

FALLBACK_ANALYSIS = {
    "needle_insight": "You turn discomfort into distance before you turn it into words.",
    "explanation": {
        "what_you_do": "You pause or pull back when something feels difficult to say.",
        "what_it_leads_to": "People feel the distance before they understand what caused it.",
    },
}

COMPATIBLE_TAGS = {
    frozenset(("conflict_delay", "late_expression")),
    frozenset(("conflict_delay", "quiet_withdrawal")),
    frozenset(("emotional_masking", "emotional_carryover")),
    frozenset(("emotional_masking", "quiet_withdrawal")),
    frozenset(("internal_processing", "certainty_seeking")),
    frozenset(("internal_processing", "late_expression")),
    frozenset(("reassurance_seeking", "repair_urgency")),
    frozenset(("social_monitoring", "certainty_seeking")),
    frozenset(("adaptive_pivoting", "emotional_carryover")),
    frozenset(("pressure_persistence", "certainty_seeking")),
    frozenset(("contingency_planning", "conflict_delay")),
}


def initialize_traits() -> dict:
    return {trait: 0 for trait in TRAITS}


def initialize_behavioral_tags() -> dict:
    return {tag: 0 for tag in INSIGHTS}


def apply_answer(
    traits: dict,
    trait_deltas: dict,
    behavioral_tags: dict | None = None,
    answer_tags: list[str] | None = None,
    tag_delta: int = 1,
) -> dict | tuple[dict, dict]:
    for trait, delta in trait_deltas.items():
        if trait not in traits:
            continue

        next_value = traits[trait] + delta
        if trait == "emotional_expression":
            traits[trait] = next_value
        else:
            traits[trait] = max(0, next_value)

    if behavioral_tags is None:
        return traits

    for tag in answer_tags or []:
        if tag not in behavioral_tags:
            behavioral_tags[tag] = 0
        behavioral_tags[tag] = max(0, behavioral_tags[tag] + tag_delta)

    return traits, behavioral_tags


def build_answer_summary(questions, answers) -> str:
    lines = []
    for i, (question, ans_index) in enumerate(zip(questions, answers)):
        option_label = question["options"][ans_index][0]
        lines.append(f"Q{i + 1}: {question['text']}\nAnswer: {option_label}")
    return "\n\n".join(lines)


def get_option_traits(option) -> dict:
    return option[1]


def get_option_tags(option) -> list[str]:
    return list(option[2]) if len(option) > 2 else []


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


def strongest_tags(behavioral_tags: dict, limit: int = 4) -> list[str]:
    scored = [
        (tag, score)
        for tag, score in behavioral_tags.items()
        if score > 0 and tag in INSIGHTS
    ]
    scored.sort(key=lambda item: (-item[1], item[0]))
    return [tag for tag, _ in scored[:limit]]


def find_compatible_pair(tags: list[str]) -> tuple[str, str] | None:
    for left_index, left in enumerate(tags):
        for right in tags[left_index + 1:]:
            if frozenset((left, right)) in COMPATIBLE_TAGS:
                return left, right
    return None


def word_signature(text: str) -> set[str]:
    stop_words = {
        "you",
        "your",
        "the",
        "and",
        "but",
        "then",
        "that",
        "with",
        "into",
        "before",
        "after",
        "people",
    }
    cleaned = "".join(char.lower() if char.isalnum() else " " for char in text)
    return {word for word in cleaned.split() if len(word) > 3 and word not in stop_words}


def pick_insight_for_tag(tag: str, score: int, used_words: Counter) -> str:
    options = INSIGHTS[tag]
    best = options[0]
    best_penalty = None

    for offset in range(len(options)):
        candidate = options[(score + offset - 1) % len(options)]
        signature = word_signature(candidate)
        penalty = sum(used_words[word] for word in signature)
        if best_penalty is None or penalty < best_penalty:
            best = candidate
            best_penalty = penalty

    used_words.update(word_signature(best))
    return best


def split_behavior_and_consequence(insight: str) -> tuple[str, str]:
    markers = (" so ", " which ", " but ", " then ")
    for marker in markers:
        if marker in insight:
            left, right = insight.split(marker, 1)
            return left.strip().rstrip("."), right.strip().rstrip(".")
    return insight.strip().rstrip("."), "That pattern changes what people understand in the moment"


def combine_insights(primary: str, secondary: str) -> str:
    primary_behavior, primary_consequence = split_behavior_and_consequence(primary)
    secondary_behavior, _ = split_behavior_and_consequence(secondary)

    line = f"{primary_behavior}, and {secondary_behavior.lower()}, so {primary_consequence.lower()}."
    words = line.replace(",", "").replace(".", "").split()
    if len(words) <= 20:
        return line

    return primary


def build_local_analysis(behavioral_tags: dict) -> dict:
    tags = strongest_tags(behavioral_tags)
    if not tags:
        return FALLBACK_ANALYSIS.copy()

    used_words = Counter()
    selected = [
        {
            "tag": tag,
            "score": behavioral_tags.get(tag, 0),
            "insight": pick_insight_for_tag(tag, behavioral_tags.get(tag, 1), used_words),
        }
        for tag in tags
    ]

    pair = find_compatible_pair(tags)
    selected_by_tag = {item["tag"]: item["insight"] for item in selected}

    if pair:
        primary = selected_by_tag[pair[0]]
        secondary = selected_by_tag[pair[1]]
        needle_insight = combine_insights(primary, secondary)
    else:
        needle_insight = selected[0]["insight"]

    what_you_do, what_it_leads_to = split_behavior_and_consequence(needle_insight)

    return {
        "needle_insight": needle_insight,
        "explanation": {
            "what_you_do": what_you_do[:90],
            "what_it_leads_to": what_it_leads_to[:100],
        },
        "selected_tags": tags,
        "selected_insights": selected,
    }


def with_local_context(refined_analysis: dict, local_analysis: dict) -> dict:
    result = local_analysis.copy()
    result.update(refined_analysis)
    if not isinstance(result.get("explanation"), dict):
        result["explanation"] = local_analysis.get("explanation", {})
    return result


def extract_json_object(raw_text: str) -> str:
    if not raw_text:
        raise ValueError("Gemini response was empty.")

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


def is_temporary_gemini_error(error: Exception) -> bool:
    status_code = getattr(error, "status_code", None) or getattr(error, "code", None)
    if status_code in (429, 500, 502, 503, 504):
        return True

    message = str(error).lower()
    temporary_markers = (
        "503",
        "unavailable",
        "overloaded",
        "temporarily",
        "temporary",
        "timeout",
        "timed out",
        "rate limit",
        "quota",
        "try again",
    )
    return any(marker in message for marker in temporary_markers)


def fallback_analysis(local_analysis: dict | None = None) -> dict:
    print("Using local fallback JSON")
    return local_analysis or FALLBACK_ANALYSIS.copy()


def generate_model_analysis(client, model: str, prompt: str, retry_prompt: str) -> dict:
    last_error = None

    for attempt in range(3):
        attempt_prompt = prompt if attempt == 0 else retry_prompt

        try:
            print(f"Calling Gemini model: {model}")
            response = client.models.generate_content(
                model=model,
                contents=attempt_prompt
            )
            print(f"Gemini response received from model: {model}")
        except Exception as error:
            print(f"Gemini error: {error}")
            last_error = error
            if not is_temporary_gemini_error(error):
                raise
        else:
            parsed = parse_analysis_response(getattr(response, "text", ""))
            if parsed:
                return parsed
            last_error = ValueError("Gemini response was empty, malformed, or missing needle_insight.")

        if attempt < 2:
            time.sleep(2)

    raise last_error


def parse_analysis_response(raw_text: str) -> dict | None:
    try:
        raw = extract_json_object(raw_text)
        parsed = json.loads(raw)
    except (TypeError, ValueError, json.JSONDecodeError):
        return None

    if not isinstance(parsed, dict):
        return None
    needle_insight = parsed.get("needle_insight")
    if not needle_insight:
        return None
    if len(str(needle_insight).split()) > 20:
        return None

    return parsed


def generate_analysis(traits: dict, answer_summary: str, behavioral_tags: dict | None = None) -> dict:
    local_analysis = build_local_analysis(behavioral_tags or {})

    if not GEMINI_API_KEY:
        return fallback_analysis(local_analysis)

    client = genai.Client(api_key=GEMINI_API_KEY)

    trait_text = build_trait_summary(traits)
    selected_insights = "\n".join(
        f"- {item['tag']} ({item['score']}): {item['insight']}"
        for item in local_analysis.get("selected_insights", [])
    )
    selected_tags = ", ".join(local_analysis.get("selected_tags", []))

    prompt = f"""You refine selected behavioral insights. Do not generate a new insight from scratch.
Write in second person ("you").
Keep output fast, personal, and consequence-based.
Avoid clinical, academic, report, therapy, motivational, or personality-label language.
Do not mention traits, tags, scores, quiz answers, questions, options, or Gemini.

Your job:
- Use only the selected library insights below as source material.
- You may lightly combine two compatible insights when it improves flow.
- Preserve the behavioral pattern and consequence.
- Improve wording, rhythm, and emotional impact.
- Keep the main line under 20 words.
- One sentence only.
- No long paragraph.
- No generic personality description.

Selected behavioral tags:
{selected_tags}

Selected source insights:
{selected_insights}

Local draft:
{local_analysis["needle_insight"]}

Trait context for nuance only; do not name these:
{trait_text}

Situational responses for evidence only; do not quote or paraphrase them:
{answer_summary}

Return ONLY valid JSON with exactly this structure:
{{
  "needle_insight": "...",
  "explanation": {{
    "what_you_do": "...",
    "what_it_leads_to": "..."
  }}
}}

Rules:
- "needle_insight" must be exactly 1 sentence.
- "needle_insight" must be under 20 words.
- Use behavior -> consequence.
- The explanation must only clarify the selected line.
- Do not add claims unsupported by the selected source insights.
- Do not repeat or paraphrase any answer choice.
- Return only raw JSON.
- No markdown.
- No extra text."""

    retry_prompt = f"""{prompt}

Your previous response was missing "needle_insight", left it empty, too long, invented a new insight, or echoed the user's answers.
Return the same required JSON structure again.
Refine only the selected library insights.
Make "needle_insight" one sentence under 20 words with behavior + consequence.
Keep the explanation to two short one-line strings.
Do not repeat or paraphrase any answer choice."""

    print(f"Using primary Gemini model: {PRIMARY_GEMINI_MODEL}")
    try:
        return with_local_context(
            generate_model_analysis(client, PRIMARY_GEMINI_MODEL, prompt, retry_prompt),
            local_analysis,
        )
    except Exception as primary_error:
        print(f"Primary Gemini model failed after retries: {primary_error}")

    print(f"Fallback activated: switching to Gemini model: {FALLBACK_GEMINI_MODEL}")
    try:
        return with_local_context(
            generate_model_analysis(client, FALLBACK_GEMINI_MODEL, prompt, retry_prompt),
            local_analysis,
        )
    except Exception as fallback_error:
        print(f"Fallback Gemini model failed: {fallback_error}")

    return fallback_analysis(local_analysis)
