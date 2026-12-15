"""
AI Mock Interview Coach
A voice-first interview practice tool: ask a question -> user answers out loud -> AI scores and gives feedback.
Built by Ayush Singh as an AI PM portfolio project. See docs/04-PRD.md for the full product spec.
"""

import json
import os
import time

import streamlit as st
from google import genai
from google.genai import types

# ---------------------------------------------------------------------------
# Settings
# ---------------------------------------------------------------------------

# Main model + a backup model used when the main one is busy.
# If Google renames its models, change these defaults, or set GEMINI_MODEL / GEMINI_FALLBACK_MODEL in Streamlit secrets.
DEFAULT_MODEL = "gemini-3.5-flash"
DEFAULT_FALLBACK_MODEL = "gemini-3.5-flash-lite"
RETRY_WAITS = [2, 5]  # seconds to wait before retrying a busy model

ROLES = ["Product Manager", "Associate Product Manager", "AI Product Manager"]

QUESTION_TYPES = {
    "Behavioural": "Past-experience questions (conflict, failure, leadership, stakeholders). Strong answers use the STAR method: Situation, Task, Action, Result.",
    "Product Design": "Design or improve a product for a specific user group. Strong answers clarify the goal, pick a user segment, list pain points, suggest and prioritise solutions, and define success metrics.",
    "Metrics": "Define, measure or debug product metrics. Strong answers name a North Star metric, supporting metrics and guardrail metrics, and explain why.",
    "Guesstimate": "Estimate a number such as market size or daily users. Strong answers state assumptions clearly, break the problem into parts, calculate step by step, and sanity-check the result.",
    "AI Product": "Questions about building AI products: choosing use cases, evaluating model quality, handling hallucination and bias, and measuring success of AI features.",
}

AREAS = {
    "structure": "Structure",
    "relevance": "Relevance",
    "depth": "Depth & Insight",
    "communication": "Communication",
}

st.set_page_config(page_title="AI Mock Interview Coach", page_icon="🎤", layout="centered")


# ---------------------------------------------------------------------------
# Gemini helpers
# ---------------------------------------------------------------------------

def get_setting(name, default=None):
    """Read a setting from Streamlit secrets (local file or Streamlit Cloud), then environment variables."""
    try:
        return st.secrets[name]
    except Exception:
        return os.getenv(name, default)


def get_api_key():
    return get_setting("GEMINI_API_KEY")


@st.cache_resource
def get_client(api_key):
    return genai.Client(api_key=api_key)


def is_busy_error(error):
    text = str(error)
    return any(code in text for code in ["503", "UNAVAILABLE", "429", "RESOURCE_EXHAUSTED", "500", "INTERNAL", "overloaded"])


def is_model_missing_error(error):
    text = str(error)
    return "404" in text or "NOT_FOUND" in text


def ask_gemini(contents, temperature):
    """
    Send a request to Gemini and return its answer as a Python dict (the AI is told to reply in JSON).
    If the model is busy, wait and retry, then switch to the backup model.
    """
    client = get_client(get_api_key())
    models = [get_setting("GEMINI_MODEL", DEFAULT_MODEL), get_setting("GEMINI_FALLBACK_MODEL", DEFAULT_FALLBACK_MODEL)]
    models = list(dict.fromkeys(m for m in models if m))  # remove empty or duplicate names

    last_error = None
    for model in models:
        for attempt in range(len(RETRY_WAITS) + 1):
            try:
                response = client.models.generate_content(
                    model=model,
                    contents=contents,
                    config=types.GenerateContentConfig(
                        temperature=temperature,
                        response_mime_type="application/json",
                    ),
                )
                return json.loads(response.text)
            except Exception as e:
                last_error = e
                if is_model_missing_error(e):
                    break  # this model name doesn't exist: try the backup model
                if not is_busy_error(e):
                    raise  # a different problem (e.g. wrong API key): show it straight away
                if attempt < len(RETRY_WAITS):
                    time.sleep(RETRY_WAITS[attempt])
    raise last_error


def generate_question(role, qtype, minutes, asked):
    prompt = f"""
You are an experienced interviewer hiring for a {role} role at a technology company in India.

Ask ONE realistic interview question of this type: {qtype}.
About this question type: {QUESTION_TYPES[qtype]}

Rules:
- The question must be clear, one or two sentences long, and answerable out loud in about {minutes} minute(s).
- Use realistic products and situations (Indian or global companies are both fine).
- Do NOT repeat or closely resemble any of these earlier questions: {asked if asked else "none"}

Reply ONLY with JSON in this format:
{{"question": "..."}}
"""
    data = ask_gemini([prompt], temperature=0.9)
    return data["question"].strip()


def evaluate_answer(role, qtype, question, text_answer=None, audio_bytes=None):
    prompt = f"""
You are a supportive but honest senior Product Manager coaching a candidate for a {role} role.

Interview question ({qtype}): "{question}"
What a strong answer looks like for this type: {QUESTION_TYPES[qtype]}

The candidate's answer is {"in the attached audio recording. First transcribe it exactly as spoken." if audio_bytes else "the text below."}

Score the answer from 1 to 10 on each area:
- structure: clear beginning, middle and end; uses a suitable framework
- relevance: actually answers the question that was asked
- depth: specific examples, user thinking, trade-offs, numbers
- communication: concise, confident, easy to follow, no rambling

Rules:
- Be specific. Say exactly what was missing (e.g. "You didn't define a success metric"), never generic praise like "Good answer".
- Always give 2 real strengths, even for a weak answer. Then give 2 gaps.
- Do not penalise Indian English or Hinglish. Judge the ideas and clarity, not the accent or grammar.
- Do not invent facts about the candidate or about real companies.
- The sample answer is an improved version of THEIR answer, about 120-180 words, written in first person.
- If the answer is empty, silent, unrelated to the question, or too short to judge (under about 15 words), set valid_answer to false, leave scores at 0, and explain kindly in "message" what to do.

Reply ONLY with JSON in this format:
{{
  "valid_answer": true,
  "transcript": "the candidate's answer word for word",
  "scores": {{"structure": 0, "relevance": 0, "depth": 0, "communication": 0}},
  "strengths": ["...", "..."],
  "gaps": ["...", "..."],
  "sample_answer": "...",
  "message": ""
}}
"""
    contents = [prompt]
    if audio_bytes:
        contents.append(types.Part.from_bytes(data=audio_bytes, mime_type="audio/wav"))
    else:
        contents.append(f"Candidate's answer:\n{text_answer}")

    data = ask_gemini(contents, temperature=0.2)

    # Keep scores inside 1-10 and calculate the overall score ourselves (average of the 4 areas, as in the PRD).
    if data.get("valid_answer"):
        scores = {}
        for key in AREAS:
            try:
                scores[key] = max(1, min(10, int(round(float(data["scores"].get(key, 1))))))
            except (TypeError, ValueError):
                scores[key] = 1
        data["scores"] = scores
        data["overall"] = round(sum(scores.values()) / len(scores), 1)
    return data


def generate_tips(results):
    gaps = [gap for r in results for gap in r["feedback"].get("gaps", [])]
    prompt = f"""
A candidate just finished a mock interview session. These were the gaps found in their answers:
{gaps}

Write the 3 most useful, specific tips for their next practice session. Each tip is one short sentence.

Reply ONLY with JSON in this format:
{{"tips": ["...", "...", "..."]}}
"""
    return ask_gemini([prompt], temperature=0.3)["tips"][:3]


# ---------------------------------------------------------------------------
# App state
# ---------------------------------------------------------------------------

def init_state():
    defaults = {
        "stage": "setup",      # setup -> question -> feedback -> summary
        "role": ROLES[0],
        "qtype": "Behavioural",
        "time_limit": 120,
        "n_questions": 5,
        "q_index": 0,
        "question": "",
        "asked": [],
        "attempt": 0,
        "start_time": 0.0,
        "prev_score": None,
        "feedback": None,
        "results": {},         # question number -> list of attempts
        "tips": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def load_question():
    s = st.session_state
    minutes = max(1, s.time_limit // 60)
    s.question = generate_question(s.role, s.qtype, minutes, s.asked)
    s.asked.append(s.question)
    s.attempt = 0
    s.prev_score = None
    s.start_time = time.time()
    s.stage = "question"


def go_to_next_question():
    s = st.session_state
    s.q_index += 1
    if s.q_index >= s.n_questions:
        s.stage = "summary"
    else:
        load_question()


def start_session(role, qtype, minutes, n_questions, custom_question=""):
    s = st.session_state
    s.role, s.qtype = role, qtype
    s.time_limit, s.n_questions = minutes * 60, n_questions
    s.q_index, s.asked, s.results, s.tips = 0, [], {}, None
    if custom_question.strip():
        # The user brought their own question (e.g. one they were asked in a real interview).
        s.question = custom_question.strip()
        s.asked.append(s.question)
        s.attempt = 0
        s.prev_score = None
        s.start_time = time.time()
        s.stage = "question"
    else:
        load_question()


def show_error(error):
    if is_busy_error(error):
        st.error(
            "😅 The AI coach is very busy right now (Google's free AI service has high demand). "
            "Please wait about a minute and click the button again."
        )
    else:
        st.error("Sorry, the AI coach couldn't respond just now. Please try again in a few seconds.")
    with st.expander("Technical details"):
        st.code(str(error))


# ---------------------------------------------------------------------------
# Screens
# ---------------------------------------------------------------------------

def setup_screen():
    st.title("🎤 AI Mock Interview Coach")
    st.markdown("#### Practise out loud. Get instant, honest feedback.")

    role = st.selectbox("Target role", ROLES)
    qtype = st.radio("Question type", list(QUESTION_TYPES.keys()), horizontal=True)
    col1, col2 = st.columns(2)
    minutes = col1.selectbox("Answer time", [1, 2, 3], index=1, format_func=lambda m: f"{m} minute{'s' if m > 1 else ''}")
    n_questions = col2.selectbox("Questions per session", [3, 5, 7], index=1)
    custom_question = st.text_input(
        "Optional: practise your own question",
        placeholder="e.g. paste a question you were asked in a real interview",
        help="Your question comes first. The rest of the session uses AI-generated questions.",
    )

    if st.button("Start Interview", type="primary", use_container_width=True):
        with st.spinner("Preparing your first question..."):
            ok = False
            try:
                start_session(role, qtype, minutes, n_questions, custom_question)
                ok = True
            except Exception as e:
                show_error(e)
            if ok:
                st.rerun()

    st.caption("🔒 No login needed. Your answer is sent to Google Gemini only to transcribe and score it, and this app doesn't save it. Please don't share personal details in your answers.")


@st.fragment(run_every=1)
def countdown():
    s = st.session_state
    remaining = max(0, s.time_limit - int(time.time() - s.start_time))
    minutes, seconds = divmod(remaining, 60)
    if remaining > 0:
        st.markdown(f"<h2 style='text-align:center;margin:0'>⏱️ {minutes:02d}:{seconds:02d}</h2>", unsafe_allow_html=True)
    else:
        st.markdown("<h3 style='text-align:center;margin:0'>⏰ Time's up! Wrap up and submit.</h3>", unsafe_allow_html=True)


def question_screen():
    s = st.session_state
    st.caption(f"Question {s.q_index + 1} of {s.n_questions} · {s.qtype} · {s.role}")
    st.progress(s.q_index / s.n_questions)
    countdown()

    with st.container(border=True):
        st.markdown(f"### {s.question}")
        if s.attempt > 0:
            st.caption(f"🔁 Retry #{s.attempt}. Your last score was {s.prev_score}/10. Use the feedback!")

    key = f"{s.q_index}_{s.attempt}"
    audio = st.audio_input("🎙️ Tap to record your answer", key=f"audio_{key}")
    text = st.text_area("...or type your answer", key=f"text_{key}", height=120, placeholder="Type here...")

    col1, col2 = st.columns([3, 1])
    if col1.button("Submit answer", type="primary", use_container_width=True):
        if not audio and not text.strip():
            st.warning("Please record or type an answer first.")
            return
        time_taken = int(time.time() - s.start_time)
        with st.spinner("Your coach is reviewing your answer..."):
            try:
                if audio:
                    feedback = evaluate_answer(s.role, s.qtype, s.question, audio_bytes=audio.getvalue())
                else:
                    feedback = evaluate_answer(s.role, s.qtype, s.question, text_answer=text.strip())
            except Exception as e:
                show_error(e)
                return
        if not feedback.get("valid_answer"):
            st.warning(feedback.get("message") or "I couldn't understand that answer. Please try again.")
            if feedback.get("transcript"):
                st.caption(f"What I heard: \"{feedback['transcript']}\"")
            return
        feedback["time_taken"] = time_taken
        s.feedback = feedback
        s.results.setdefault(s.q_index, []).append({"question": s.question, "feedback": feedback})
        s.stage = "feedback"
        st.rerun()

    if col2.button("Skip", use_container_width=True):
        with st.spinner("Loading the next question..."):
            ok = False
            try:
                go_to_next_question()
                ok = True
            except Exception as e:
                show_error(e)
            if ok:
                st.rerun()


def feedback_screen():
    s = st.session_state
    fb = s.feedback
    st.caption(f"Feedback · Question {s.q_index + 1} of {s.n_questions}")

    delta = None
    if s.prev_score is not None:
        delta = round(fb["overall"] - s.prev_score, 1)
    st.metric("Your score", f"{fb['overall']} / 10", delta=delta)

    for key, label in AREAS.items():
        score = fb["scores"][key]
        st.progress(score / 10, text=f"{label}: **{score}/10**")

    st.success("**Strengths**\n\n" + "\n".join(f"- {x}" for x in fb.get("strengths", [])))
    st.warning("**Gaps to work on**\n\n" + "\n".join(f"- {x}" for x in fb.get("gaps", [])))

    with st.expander("💡 See a better sample answer"):
        st.caption("Example only. Make it your own, don't memorise it.")
        st.write(fb.get("sample_answer", ""))
    with st.expander("📝 Your transcript"):
        st.write(fb.get("transcript", ""))
        over = fb["time_taken"] - s.time_limit
        st.caption(f"Time taken: {fb['time_taken']} s" + (f" ({over} s over the limit)" if over > 0 else ""))

    is_last = s.q_index + 1 >= s.n_questions
    col1, col2 = st.columns(2)
    if col1.button("🔁 Try again", use_container_width=True):
        s.prev_score = fb["overall"]
        s.attempt += 1
        s.start_time = time.time()
        s.stage = "question"
        st.rerun()
    if col2.button("See summary" if is_last else "Next question ➜", type="primary", use_container_width=True):
        with st.spinner("Loading..."):
            ok = False
            try:
                go_to_next_question()
                ok = True
            except Exception as e:
                show_error(e)
            if ok:
                st.rerun()


def summary_screen():
    s = st.session_state
    st.title("🎉 Session complete!")

    answered = [attempts for attempts in s.results.values() if attempts]
    if not answered:
        st.info("You skipped every question. Start a new session and give one a try!")
    else:
        final = [attempts[-1]["feedback"] for attempts in answered]
        avg = round(sum(f["overall"] for f in final) / len(final), 1)
        area_avg = {key: sum(f["scores"][key] for f in final) / len(final) for key in AREAS}
        best = AREAS[max(area_avg, key=area_avg.get)]
        weakest = AREAS[min(area_avg, key=area_avg.get)]

        col1, col2 = st.columns(2)
        col1.metric("Questions answered", len(answered))
        col2.metric("Average score", f"{avg} / 10")
        col3, col4 = st.columns(2)
        col3.metric("Strongest area", best)
        col4.metric("Weakest area", weakest)

        st.subheader("Your questions")
        for attempts in answered:
            first, last = attempts[0]["feedback"]["overall"], attempts[-1]["feedback"]["overall"]
            change = f" → **{last}** after {len(attempts) - 1} retr{'y' if len(attempts) == 2 else 'ies'}" if len(attempts) > 1 else ""
            st.markdown(f"- {attempts[0]['question']}  \n  Score: **{first}**{change}")

        st.subheader("Top 3 tips for next time")
        if s.tips is None:
            with st.spinner("Writing your tips..."):
                try:
                    s.tips = generate_tips([a[-1] for a in answered])
                except Exception as e:
                    show_error(e)
        for i, tip in enumerate(s.tips or [], 1):
            st.markdown(f"{i}. {tip}")

        st.write("")
        st.markdown("**Was this feedback helpful?**")
        rating = st.feedback("thumbs", key="helpful")
        if rating is not None:
            st.caption("Thanks! Your rating helps improve the coach.")

    col1, col2 = st.columns(2)
    if col1.button("Practise again (same settings)", type="primary", use_container_width=True):
        with st.spinner("Preparing your first question..."):
            ok = False
            try:
                start_session(s.role, s.qtype, s.time_limit // 60, s.n_questions)
                ok = True
            except Exception as e:
                show_error(e)
            if ok:
                st.rerun()
    if col2.button("Start new session", use_container_width=True):
        st.session_state.clear()
        st.rerun()


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

init_state()

if not get_api_key():
    st.title("🎤 AI Mock Interview Coach")
    st.error("No Gemini API key found. Add GEMINI_API_KEY to .streamlit/secrets.toml (see the setup guide in the README).")
    st.stop()

screens = {
    "setup": setup_screen,
    "question": question_screen,
    "feedback": feedback_screen,
    "summary": summary_screen,
}
screens[st.session_state.stage]()
