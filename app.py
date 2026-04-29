import streamlit as st
from questions import QUESTIONS
from analyzer import (
    initialize_traits,
    apply_answer,
    build_answer_summary,
    generate_analysis,
)
from config import APP_TITLE, APP_SUBTITLE

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="PsyTrace",
    page_icon="🧠",
    layout="centered",
    initial_sidebar_state="collapsed",
)
 
# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');
 
html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d0d !important;
    color: #f0f0f0 !important;
    font-family: 'DM Sans', sans-serif;
}
 
[data-testid="stAppViewContainer"] {
    background-color: #0d0d0d !important;
}
 
[data-testid="stHeader"] {
    background-color: #0d0d0d !important;
}
 
section[data-testid="stMain"] {
    background-color: #0d0d0d;
}
 
h1, h2, h3, h4 {
    font-family: 'Syne', sans-serif !important;
    color: #f0f0f0 !important;
}
 
.stButton > button {
    background: #1a1a1a !important;
    color: #f0f0f0 !important;
    border: 1px solid #2e2e2e !important;
    border-radius: 10px !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 14px !important;
    font-weight: 500 !important;
    padding: 10px 24px !important;
    transition: all 0.2s ease !important;
    cursor: pointer !important;
}
 
.stButton > button:hover {
    background: #252525 !important;
    border-color: #555 !important;
    color: #fff !important;
}
 
.stRadio > div {
    gap: 8px !important;
}
 
.stRadio label {
    color: #ccc !important;
    font-family: 'DM Sans', sans-serif !important;
}
 
.stProgress > div > div {
    background: linear-gradient(90deg, #3a3a3a, #888) !important;
    border-radius: 4px !important;
}
 
.stProgress {
    background: #1a1a1a !important;
}
 
div[data-testid="stRadio"] label {
    background: #141414;
    border: 1px solid #222;
    border-radius: 8px;
    padding: 10px 14px;
    margin-bottom: 4px;
    display: block;
    transition: border-color 0.15s;
}
 
div[data-testid="stRadio"] label:hover {
    border-color: #444;
}
 
.block-container {
    max-width: 680px !important;
    padding-top: 3rem !important;
    padding-bottom: 3rem !important;
}
 
/* Cards */
.mt-card {
    background: #111111;
    border: 1px solid #1f1f1f;
    border-radius: 14px;
    padding: 24px 28px;
    margin-bottom: 16px;
}
 
.mt-card-label {
    font-family: 'Syne', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2.5px;
    text-transform: uppercase;
    color: #555;
    margin-bottom: 10px;
}
 
.mt-card-text {
    font-family: 'DM Sans', sans-serif;
    font-size: 15px;
    line-height: 1.7;
    color: #ddd;
}
 
.mt-final-line {
    background: #161616;
    border: 1px solid #2a2a2a;
    border-left: 3px solid #888;
    border-radius: 10px;
    padding: 20px 24px;
    margin-top: 28px;
    font-family: 'Syne', sans-serif;
    font-size: 17px;
    font-weight: 600;
    color: #f0f0f0;
    line-height: 1.5;
}

.mt-card-highlight {
    background: #141414;
    border: 1px solid #2b2b2b;
    border-left: 3px solid #888;
}

.mt-card-highlight .mt-card-label {
    color: #7a7a7a;
}

.mt-card-highlight .mt-card-text {
    color: #f0f0f0;
    font-size: 18px;
    line-height: 1.6;
    font-weight: 500;
}
 
.mt-hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 52px;
    font-weight: 800;
    color: #f0f0f0;
    letter-spacing: -1px;
    line-height: 1.1;
    margin-bottom: 12px;
}
 
.mt-hero-sub {
    font-family: 'DM Sans', sans-serif;
    font-size: 16px;
    color: #666;
    margin-bottom: 40px;
    line-height: 1.6;
}
 
.mt-question-text {
    font-family: 'Syne', sans-serif;
    font-size: 20px;
    font-weight: 700;
    color: #f0f0f0;
    line-height: 1.45;
    margin-bottom: 24px;
}
 
.mt-progress-label {
    font-family: 'DM Sans', sans-serif;
    font-size: 12px;
    color: #444;
    margin-bottom: 6px;
    letter-spacing: 0.5px;
}
 
.mt-result-title {
    font-family: 'Syne', sans-serif;
    font-size: 30px;
    font-weight: 800;
    color: #f0f0f0;
    margin-bottom: 6px;
}
 
.mt-result-sub {
    font-family: 'DM Sans', sans-serif;
    font-size: 13px;
    color: #444;
    margin-bottom: 32px;
    letter-spacing: 0.5px;
}
 
.mt-divider {
    border: none;
    border-top: 1px solid #1a1a1a;
    margin: 28px 0;
}
 
.mt-trait-row {
    display: flex;
    justify-content: space-between;
    font-family: 'DM Sans', sans-serif;
    font-size: 13px;
    color: #555;
    padding: 6px 0;
    border-bottom: 1px solid #161616;
}
 
.mt-trait-name {
    text-transform: capitalize;
    color: #666;
}
 
.mt-trait-bar-wrap {
    display: flex;
    align-items: center;
    gap: 10px;
}
 
.mt-trait-bar {
    height: 4px;
    background: linear-gradient(90deg, #333, #777);
    border-radius: 2px;
}
</style>
""", unsafe_allow_html=True)
 
 
# ── Session state init ────────────────────────────────────────────────────────
def init_state():
    defaults = {
        "step": "intro",       # intro | question | result
        "q_index": 0,
        "answers": [],
        "traits": initialize_traits(),
        "result": None,
        "selected_option": None,
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v
 
 
init_state()
 
 
# ── Helpers ───────────────────────────────────────────────────────────────────
def restart():
    for k in list(st.session_state.keys()):
        del st.session_state[k]
    init_state()
 
 
def go_to_question(index):
    st.session_state.q_index = index
    st.session_state.selected_option = None
    st.session_state.step = "question"
 
 
# ── INTRO SCREEN ──────────────────────────────────────────────────────────────
if st.session_state.step == "intro":
    st.markdown('<div class="mt-hero-title">PsyTrace</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="mt-hero-sub">Understand how your mind works.<br>See where it leads.</div>',
        unsafe_allow_html=True,
    )
 
    st.markdown("""
    <div class="mt-card">
        <div class="mt-card-label">How it works</div>
        <div class="mt-card-text">
            Answer 8 situational questions. No right or wrong answers — just honest ones.<br><br>
            Psytrace maps your behavioral patterns across 6 traits and uses AI to show you
            what it sees: your strengths, your blind spots, and where you're likely headed.
            Warning! This is an AI generated anaylsis based on your answers, so it may surprise you — but that's the point. The more honest you are, the more accurate and insightful the result will be.
            Note: This is not a psychological test and should not be taken as a professional assessment. It's just a fun way to reflect on your behavioral tendencies and see what patterns emerge.
        </div>
    </div>
    """, unsafe_allow_html=True)
 
    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Start →", use_container_width=False):
        go_to_question(0)
        st.rerun()
 
 
# ── QUESTION SCREEN ───────────────────────────────────────────────────────────
elif st.session_state.step == "question":
    total = len(QUESTIONS)
    idx = st.session_state.q_index
    q = QUESTIONS[idx]
 
    # Progress
    st.markdown(
        f'<div class="mt-progress-label">Question {idx + 1} of {total}</div>',
        unsafe_allow_html=True,
    )
    st.progress((idx) / total)
    st.markdown("<br>", unsafe_allow_html=True)
 
    # Question text
    st.markdown(f'<div class="mt-question-text">{q["text"]}</div>', unsafe_allow_html=True)
 
    # Options
    option_labels = [opt[0] for opt in q["options"]]
    selected = st.radio(
        label="Choose an option:",
        options=option_labels,
        index=None,
        key=f"radio_{idx}",
        label_visibility="collapsed",
    )
 
    st.markdown("<br>", unsafe_allow_html=True)
 
    col1, col2, col3 = st.columns([1, 1, 2])
 
    with col1:
        if idx > 0:
            if st.button("← Back"):
                # Remove last answer and trait contribution
                if st.session_state.answers:
                    prev_answer_idx = st.session_state.answers.pop()
                    prev_q = QUESTIONS[idx - 1]
                    prev_deltas = prev_q["options"][prev_answer_idx][1]
                    for trait, delta in prev_deltas.items():
                        if trait in st.session_state.traits:
                            st.session_state.traits[trait] -= delta
                go_to_question(idx - 1)
                st.rerun()
 
    with col2:
        next_label = "Next →" if idx < total - 1 else "Analyze →"
        if st.button(next_label, disabled=(selected is None)):
            if selected is not None:
                answer_idx = option_labels.index(selected)
                _, trait_deltas = q["options"][answer_idx]
 
                if len(st.session_state.answers) > idx:
                    st.session_state.answers[idx] = answer_idx
                else:
                    st.session_state.answers.append(answer_idx)
 
                st.session_state.traits = apply_answer(
                    st.session_state.traits, trait_deltas
                )
 
                if idx < total - 1:
                    go_to_question(idx + 1)
                    st.rerun()
                else:
                    # Final question answered → generate result
                    st.session_state.step = "loading"
                    st.rerun()
 
 
# ── LOADING / ANALYSIS ────────────────────────────────────────────────────────
elif st.session_state.step == "loading":
    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.spinner("Analyzing patterns..."):
        answer_summary = build_answer_summary(QUESTIONS, st.session_state.answers)
        try:
            result = generate_analysis(st.session_state.traits, answer_summary)
            st.session_state.result = result
            st.session_state.step = "result"
        except Exception as e:
            st.session_state.result = {"error": str(e)}
            st.session_state.step = "result"
    st.rerun()
 
 
# ── RESULT SCREEN ─────────────────────────────────────────────────────────────
elif st.session_state.step == "result":
    result = st.session_state.result
 
    if "error" in result:
        st.error(f"Analysis failed: {result['error']}")
        st.caption("Check your API key in config.py")
        if st.button("Try Again"):
            restart()
            st.rerun()
    else:
        st.markdown('<div class="mt-result-title">Your Analysis</div>', unsafe_allow_html=True)
        st.markdown('<div class="mt-result-sub">Based on your behavioral patterns</div>', unsafe_allow_html=True)

        # Needle Insight
        st.markdown(f"""
        <div class="mt-card mt-card-highlight">
            <div class="mt-card-label">Needle Insight</div>
            <div class="mt-card-text">{result.get("needle_insight", "—")}</div>
        </div>
        """, unsafe_allow_html=True)
 
        # Core Pattern
        st.markdown(f"""
        <div class="mt-card">
            <div class="mt-card-label">Core Pattern</div>
            <div class="mt-card-text">{result.get("core_pattern", "—")}</div>
        </div>
        """, unsafe_allow_html=True)
 
        # Hidden Strength
        st.markdown(f"""
        <div class="mt-card">
            <div class="mt-card-label">Hidden Strength</div>
            <div class="mt-card-text">{result.get("hidden_strength", "—")}</div>
        </div>
        """, unsafe_allow_html=True)
 
        # Blind Spot
        st.markdown(f"""
        <div class="mt-card">
            <div class="mt-card-label">Blind Spot</div>
            <div class="mt-card-text">{result.get("blind_spot", "—")}</div>
        </div>
        """, unsafe_allow_html=True)
 
        # Future Prediction
        st.markdown(f"""
        <div class="mt-card">
            <div class="mt-card-label">Future Prediction</div>
            <div class="mt-card-text">{result.get("future_prediction", "—")}</div>
        </div>
        """, unsafe_allow_html=True)
 
        # Final Line
        st.markdown(
            f'<div class="mt-final-line">"{result.get("final_line", "")}"</div>',
            unsafe_allow_html=True,
        )
 
        # Trait breakdown (minimal)
        st.markdown("<hr class='mt-divider'>", unsafe_allow_html=True)
        st.markdown(
            '<div class="mt-card-label" style="margin-bottom:14px;">Trait Breakdown</div>',
            unsafe_allow_html=True,
        )
 
        traits = st.session_state.traits
        total_score = sum(traits.values()) or 1
        for trait, score in traits.items():
            pct = max(4, round((score / total_score) * 100))
            st.markdown(f"""
            <div class="mt-trait-row">
                <span class="mt-trait-name">{trait.replace("_", " ")}</span>
                <div class="mt-trait-bar-wrap">
                    <div class="mt-trait-bar" style="width:{pct * 2}px;"></div>
                    <span style="color:#444;font-size:12px;">{pct}%</span>
                </div>
            </div>
            """, unsafe_allow_html=True)
 
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("↺ Restart"):
            restart()
            st.rerun()
