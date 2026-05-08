from html import escape

import streamlit as st

from analyzer import (
    apply_answer,
    build_answer_summary,
    get_option_tags,
    get_option_traits,
    generate_analysis,
    initialize_behavioral_tags,
    initialize_traits,
)
from questions import QUESTIONS


st.set_page_config(
    page_title="PsyTrace",
    page_icon=":brain:",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background-color: #0d0d0d !important;
    color: #f0f0f0 !important;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stAppViewContainer"], [data-testid="stHeader"], section[data-testid="stMain"] {
    background-color: #0d0d0d !important;
}

h1, h2, h3, h4 {
    font-family: 'Syne', sans-serif !important;
    color: #f0f0f0 !important;
}

.block-container {
    max-width: 680px !important;
    padding-top: 3rem !important;
    padding-bottom: 3rem !important;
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

.stProgress > div > div {
    background: linear-gradient(90deg, #3a3a3a, #888) !important;
    border-radius: 4px !important;
}

.stProgress {
    background: #1a1a1a !important;
}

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

.mt-hero-title {
    font-family: 'Syne', sans-serif;
    font-size: 52px;
    font-weight: 800;
    color: #f0f0f0;
    letter-spacing: 0;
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

.mt-insight-wrap {
    min-height: 48vh;
    display: flex;
    flex-direction: column;
    justify-content: center;
    text-align: center;
}

.mt-needle-line {
    font-family: 'Syne', sans-serif;
    font-size: clamp(34px, 7vw, 58px);
    font-weight: 800;
    line-height: 1.08;
    color: #f4f4f4;
    margin: 0 auto 28px;
    max-width: 780px;
}

.mt-explain {
    border-top: 1px solid #222;
    margin: 28px auto 0;
    padding-top: 22px;
    max-width: 520px;
    text-align: left;
}

.mt-explain-row {
    margin-bottom: 16px;
}

.mt-explain-label {
    font-family: 'Syne', sans-serif;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #666;
    margin-bottom: 5px;
}

.mt-explain-text {
    font-family: 'DM Sans', sans-serif;
    font-size: 16px;
    line-height: 1.5;
    color: #e8e8e8;
}
</style>
""", unsafe_allow_html=True)


def init_state():
    defaults = {
        "step": "intro",
        "q_index": 0,
        "answers": [],
        "traits": initialize_traits(),
        "behavioral_tags": initialize_behavioral_tags(),
        "result": None,
        "selected_option": None,
        "show_explanation": False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def restart():
    for key in list(st.session_state.keys()):
        del st.session_state[key]
    init_state()


def go_to_question(index):
    st.session_state.q_index = index
    st.session_state.selected_option = None
    st.session_state.step = "question"


init_state()


if st.session_state.step == "intro":
    st.markdown('<div class="mt-hero-title">PsyTrace</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="mt-hero-sub">Answer quickly. Get one line that catches the pattern.</div>',
        unsafe_allow_html=True,
    )

    st.markdown("""
    <div class="mt-card">
        <div class="mt-card-label">How it works</div>
        <div class="mt-card-text">
            Answer 8 real-life questions. No right or wrong answers, just the option closest to what you usually do.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    if st.button("Start ->", use_container_width=False):
        go_to_question(0)
        st.rerun()

elif st.session_state.step == "question":
    total = len(QUESTIONS)
    idx = st.session_state.q_index
    question = QUESTIONS[idx]

    st.markdown(
        f'<div class="mt-progress-label">Question {idx + 1} of {total}</div>',
        unsafe_allow_html=True,
    )
    st.progress(idx / total)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(f'<div class="mt-question-text">{escape(question["text"])}</div>', unsafe_allow_html=True)

    option_labels = [option[0] for option in question["options"]]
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
        if idx > 0 and st.button("<- Back"):
            if st.session_state.answers:
                previous_answer_idx = st.session_state.answers.pop()
                previous_question = QUESTIONS[idx - 1]
                previous_option = previous_question["options"][previous_answer_idx]
                previous_deltas = get_option_traits(previous_option)
                previous_tags = get_option_tags(previous_option)
                for trait, delta in previous_deltas.items():
                    if trait in st.session_state.traits:
                        st.session_state.traits[trait] -= delta
                for tag in previous_tags:
                    if tag in st.session_state.behavioral_tags:
                        st.session_state.behavioral_tags[tag] = max(
                            0,
                            st.session_state.behavioral_tags[tag] - 1,
                        )
            go_to_question(idx - 1)
            st.rerun()

    with col2:
        next_label = "Next ->" if idx < total - 1 else "Analyze ->"
        if st.button(next_label, disabled=(selected is None)):
            answer_idx = option_labels.index(selected)
            selected_option = question["options"][answer_idx]
            trait_deltas = get_option_traits(selected_option)
            answer_tags = get_option_tags(selected_option)

            if len(st.session_state.answers) > idx:
                st.session_state.answers[idx] = answer_idx
            else:
                st.session_state.answers.append(answer_idx)

            (
                st.session_state.traits,
                st.session_state.behavioral_tags,
            ) = apply_answer(
                st.session_state.traits,
                trait_deltas,
                st.session_state.behavioral_tags,
                answer_tags,
            )

            if idx < total - 1:
                go_to_question(idx + 1)
                st.rerun()
            else:
                st.session_state.step = "loading"
                st.rerun()

elif st.session_state.step == "loading":
    st.markdown("<br><br>", unsafe_allow_html=True)
    with st.spinner("Finding the line..."):
        answer_summary = build_answer_summary(QUESTIONS, st.session_state.answers)
        try:
            st.session_state.result = generate_analysis(
                st.session_state.traits,
                answer_summary,
                st.session_state.behavioral_tags,
            )
            st.session_state.step = "result"
        except Exception as error:
            st.session_state.result = {"error": str(error)}
            st.session_state.step = "result"
    st.rerun()

elif st.session_state.step == "result":
    result = st.session_state.result

    if "error" in result:
        st.error(f"Analysis failed: {result['error']}")
        st.caption("Check your API key in config.py")
        if st.button("Try Again"):
            restart()
            st.rerun()
    else:
        needle_insight = escape(
            result.get("needle_insight", "Something in your pattern is quieter than it looks.")
        )
        explanation = result.get("explanation") or {}
        if not isinstance(explanation, dict):
            explanation = {}
        what_you_do = escape(
            explanation.get("what_you_do", "You change your response before you explain why.")
        )
        what_it_leads_to = escape(
            explanation.get("what_it_leads_to", "People notice the shift before they understand the reason.")
        )

        st.markdown(f"""
        <div class="mt-insight-wrap">
            <div class="mt-needle-line">{needle_insight}</div>
        </div>
        """, unsafe_allow_html=True)

        col_left, col_mid, col_right = st.columns([1, 1, 1])
        with col_mid:
            if st.button("Why this?", use_container_width=True):
                st.session_state.show_explanation = not st.session_state.show_explanation

        if st.session_state.show_explanation:
            st.markdown(f"""
            <div class="mt-explain">
                <div class="mt-explain-row">
                    <div class="mt-explain-label">What you do</div>
                    <div class="mt-explain-text">{what_you_do}</div>
                </div>
                <div class="mt-explain-row">
                    <div class="mt-explain-label">What it leads to</div>
                    <div class="mt-explain-text">{what_it_leads_to}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Restart"):
            restart()
            st.rerun()
