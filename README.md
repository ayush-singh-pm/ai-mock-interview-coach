# 🎤 AI Mock Interview Coach

**Practise interviews out loud. Get instant, honest, scored feedback.**

[![Live Demo](https://img.shields.io/badge/▶%20Try%20the%20Live%20Demo-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://ayush-ai-interview-coach.streamlit.app/)

> An AI PM portfolio project by **Ayush Singh**: from user research to a live AI product.

---

## 😣 The problem

> *"I've given 5 interviews and I still don't know what I'm doing wrong."*

Job seekers, especially career switchers moving into Product Management, prepare **alone**. They watch videos and chat with AI tools, but they never practise **out loud**, and companies almost never explain why they were rejected. So the same mistakes repeat, interview after interview.

## 💡 The solution

A **voice-first AI interview coach** that:
1. 🎯 Asks realistic questions for your role and question type
2. 🎙️ Lets you **answer out loud** under a real interview timer
3. 📊 Scores your answer on a clear 4-part rubric: **Structure, Relevance, Depth, Communication**
4. ✅ Shows strengths, gaps and an improved sample answer
5. 🔁 Lets you **retry** and see your score improve
6. 📋 Ends with a session summary and your top 3 tips

**👉 [Try it live](https://ayush-ai-interview-coach.streamlit.app/)**: no login needed.

---

## 🧭 How I built it: the PM process

| Step | What I did | Document |
|---|---|---|
| 1. Problem | Defined the problem from first-hand user research | [Problem Statement](docs/01-problem-statement.md) |
| 2. Users | Built 3 personas and chose one primary persona for the MVP | [User Personas](docs/02-user-personas.md) |
| 3. Prioritization | Mapped the user journey; prioritised 17 features with MoSCoW and RICE | [Journey & Features](docs/03-user-journey-and-features.md) |
| 4. PRD | User stories, AI requirements, scoring rubric, metrics, risks | [PRD](docs/04-PRD.md) |
| 5. Design | Low-fidelity wireframes for all 4 screens | [Wireframes](docs/05-wireframes.md) |
| 6. Build | Working MVP in Python + Streamlit + Google Gemini, deployed live | [`app.py`](app.py) |
| 7. Research | User survey shared with job seekers on LinkedIn | *Results coming soon* |
| 8. Evaluation | Testing AI scoring quality on a 20-answer test set | *Coming soon* |

---

## 🤖 Key AI product decisions

| Decision | Why |
|---|---|
| **Voice-first, with a text fallback** | Real interviews are spoken; typing remains available if the mic fails or it's noisy |
| **A visible 4-part rubric**, not just one score | A score alone feels random; showing *why* builds trust |
| **Strengths shown before gaps** | Nervous users need encouragement to keep practising |
| **Structured JSON output from the AI** | Lets the app display feedback reliably every time |
| **Low temperature for scoring, high for questions** | Scores should be consistent; questions should be varied |
| **Prompt rule: don't penalise Indian English or Hinglish** | Judge ideas and clarity, not accent; reduces bias for target users |
| **Automatic retry + backup model** | Free AI APIs get overloaded; the product should stay available |
| **No login, no stored answers** | Lowers the barrier to try it and reduces privacy worries |

### Lesson learned during testing
On launch day the app hit **503 "high demand"** errors from the AI provider. I added **automatic retries** and a **fallback to a lighter model**, trading a little answer quality for much better reliability, plus a friendly message if everything fails.

---

## 📊 How success will be measured

- ⭐ **North Star:** answers that receive feedback per week
- **Input metrics:** session completion rate · retry rate · score improvement on retry · 7-day return rate
- **Guardrails:** "not helpful" feedback ratings · AI error rate · feedback wait time

Full details are in the [PRD](docs/04-PRD.md#9--success-metrics).

---

## 🛠️ Tech stack

| Layer | Tool |
|---|---|
| App & UI | Python, Streamlit |
| AI (questions, transcription, scoring) | Google Gemini API (free tier) |
| Hosting | Streamlit Community Cloud |
| Design | Wireframes (SVG) |
| Research | Google Forms survey |

<details>
<summary><b>Run it yourself</b></summary>

1. Get a free Gemini API key from [Google AI Studio](https://aistudio.google.com)
2. Install the libraries: `pip install -r requirements.txt`
3. Create `.streamlit/secrets.toml` containing: `GEMINI_API_KEY = "your-key"`
4. Run: `streamlit run app.py`

</details>

---

## 🔭 What's next

- [ ] Add survey results to the problem statement
- [ ] Run the AI evaluation (20 test answers, human vs AI scores)
- [ ] Beta test with survey volunteers
- [ ] Questions read aloud (text-to-speech)
- [ ] Hindi / Hinglish mode

---

## 👋 About me

I'm **Ayush Singh**, an aspiring **AI Product Manager** with 4+ years in client servicing, sales and product marketing. I'm open to remote AI PM / APM roles.

📫 [GitHub profile](https://github.com/ayush-singh-pm)
