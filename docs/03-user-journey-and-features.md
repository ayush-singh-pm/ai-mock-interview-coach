# 03 · User Journey & Feature Prioritization: AI Mock Interview Coach

Persona in focus: **Rahul, the Career Switcher** (see [02-user-personas.md](02-user-personas.md))

---

## 🗺️ Part 1: Current journey (how Rahul prepares today)

| Stage | What Rahul does | What he feels | Pain point |
|---|---|---|---|
| **1. Gets an interview call** | Receives an email from a recruiter | 😃 Excited, then 😟 anxious | Doesn't know what this company will ask |
| **2. Plans prep** | Searches "PM interview questions" on YouTube and Google | 😵 Overwhelmed | Too much content, no clear plan |
| **3. Practises** | Reads answers, types questions into ChatGPT, rehearses in his head | 😐 Unsure | No realistic practice, no pressure, no voice |
| **4. Checks himself** | Guesses whether his answers are good | 🤷 Confused | **No feedback** |
| **5. Gives the interview** | Freezes on a guesstimate, rambles on "tell me about yourself" | 😰 Nervous | Never practised out loud |
| **6. Gets the result** | Rejection email, no reason given | 😞 Demotivated | **Doesn't know what to fix** |
| **7. Next interview** | Repeats the same steps | 🔁 Stuck | Same mistakes repeat |

**Biggest moments of pain:** stages 4 and 6. He never finds out what's wrong. This is where our product must win.

---

## ✨ Part 2: Future journey (with the AI Mock Interview Coach)

| Stage | What Rahul does | What he feels |
|---|---|---|
| **1. Gets an interview call** | Opens the AI coach and picks role (PM) and question type | 🙂 In control |
| **2. Practises** | The AI asks a realistic question; he answers **out loud** | 😬 Real pressure, but safe |
| **3. Gets feedback** | Instantly sees a score (1–10), what was good, what was missing, and a better sample answer | 💡 "Now I know what to fix" |
| **4. Retries** | Answers again with the feedback in mind; score improves | 💪 Confident |
| **5. Reviews** | Sees a session summary: strong areas and weak areas | 🎯 Clear focus |
| **6. Gives the interview** | Has practised out loud many times | 😎 Prepared |

---

## 💡 Part 3: Feature brainstorm

1. Choose target role (PM, Associate PM, AI PM)
2. Choose question type (behavioural, product design, metrics, guesstimates, AI)
3. AI generates a realistic interview question
4. AI reads the question out loud (text-to-speech)
5. Answer by **voice** (speech-to-text)
6. Answer by text (backup option)
7. AI scores the answer on a clear rubric
8. Feedback: strengths, gaps, improved sample answer
9. Follow-up questions, like a real interviewer
10. Retry the same question
11. End-of-session summary report
12. Progress tracking across sessions
13. Upload resume → personalised "Tell me about yourself" practice
14. Company-specific questions (e.g., "Swiggy PM interview")
15. Hindi / Hinglish mode
16. Video analysis of body language and eye contact
17. Timer per answer (real interview pressure)

---

## 🧮 Part 4: Prioritization with MoSCoW

| Priority | Features | Why |
|---|---|---|
| **Must have** (MVP) | 1, 2, 3, 5, 6, 7, 8, 11, 17 | The core loop: **question → answer out loud under time pressure → score → feedback → summary**. Without these, the product doesn't solve the problem. (Summary and timer were moved up after RICE scoring, see Part 5) |
| **Should have** | 4, 10 | Make practice feel more real and useful, but the core loop works without them |
| **Could have** | 9, 12, 13, 15 | Valuable later; need more build time or user data |
| **Won't have (for now)** | 14, 16 | Company-specific questions need a large, trusted question bank. Video analysis is complex, raises privacy concerns, and is too heavy for an MVP |

---

## 📊 Part 5: RICE scoring (for the debatable features)

**RICE = (Reach × Impact × Confidence) ÷ Effort**
- **Reach:** out of 10 users, how many would use it
- **Impact:** 3 = massive, 2 = high, 1 = medium, 0.5 = low
- **Confidence:** how sure we are (100% / 80% / 50%)
- **Effort:** build time in person-weeks

*Scores below are early estimates, to be updated after survey results.*

| Feature | Reach | Impact | Confidence | Effort | **RICE score** |
|---|---|---|---|---|---|
| Voice answer (speech-to-text) | 9 | 3 | 80% | 1 | **21.6** |
| Feedback + sample answer | 10 | 3 | 100% | 1 | **30.0** |
| Session summary | 8 | 2 | 80% | 0.5 | **25.6** |
| Answer timer | 7 | 1 | 80% | 0.25 | **22.4** |
| Text-to-speech question | 7 | 1 | 50% | 0.5 | **7.0** |
| Resume-based questions | 6 | 2 | 50% | 1.5 | **4.0** |
| Hindi / Hinglish mode | 4 | 2 | 50% | 1 | **4.0** |
| Video body-language analysis | 5 | 2 | 50% | 4 | **1.25** |

**Insight:** Feedback, session summary, timer and voice answers score highest, so they go first. Video analysis scores lowest because of very high effort, which confirms it as a "Won't have" for now.

---

## 🚀 MVP scope (final)

> **Rahul picks a role and question type → the AI asks a realistic question → he answers out loud (or types) within a timer → the AI scores the answer, explains strengths and gaps, and shows a better sample answer → at the end he gets a session summary.**

**Out of scope for MVP:** company-specific questions, video analysis, user accounts and long-term progress tracking.
