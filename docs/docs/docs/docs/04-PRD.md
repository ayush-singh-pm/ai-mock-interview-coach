# 04 · PRD: AI Mock Interview Coach

| | |
|---|---|
| **Product Manager** | Ayush Singh |
| **Status** | Draft v1.0 |
| **Last updated** | 14 Dec 2026 |
| **Related docs** | [Problem Statement](01-problem-statement.md) · [User Personas](02-user-personas.md) · [User Journey & Features](03-user-journey-and-features.md) |

---

## 1. 📌 Overview

The **AI Mock Interview Coach** is a voice-first practice tool. It asks job seekers realistic interview questions, listens to their spoken answers, and gives instant, structured, scored feedback, so every practice session leads to clear improvement.

---

## 2. 😣 Problem

Job seekers, especially career switchers moving into Product Management, prepare alone. They have no realistic practice and no feedback, and companies rarely explain rejections. As a result they repeat the same mistakes across interviews.

> *"I've given 5 interviews and I still don't know what I'm doing wrong."* (user research)

---

## 3. 🎯 Goals & Non-Goals

### Goals
1. Let users **practise interview answers out loud** in a realistic, low-pressure setting
2. Give **specific, actionable feedback** on every answer
3. Help users **see their weak areas** at the end of each session

### Non-Goals (v1)
- ❌ Replacing human coaches or mentors
- ❌ Guaranteeing job offers
- ❌ Company-specific question banks
- ❌ Video / body-language analysis
- ❌ User accounts and long-term history

---

## 4. 👤 Target User

**Primary:** Rahul, the Career Switcher. 28, tier-2 city, 4+ years in sales/client servicing, completed a PM course, getting interviews but being rejected without feedback.

---

## 5. 📖 User Stories & Acceptance Criteria

| # | User story | Acceptance criteria |
|---|---|---|
| **US-1** | As a job seeker, I want to **choose my target role and question type**, so I can practise what matters to me | User can pick a role (PM / APM / AI PM) and a question type (Behavioural, Product Design, Metrics, Guesstimate, AI) before starting |
| **US-2** | As a job seeker, I want the AI to **ask me a realistic interview question**, so practice feels like the real thing | A new, relevant question appears in under 5 seconds; it matches the selected role and type; no repeats within a session |
| **US-3** | As a job seeker, I want to **answer by speaking**, so I practise the way I'll be interviewed | User can record an answer with the mic; the answer is transcribed and shown back to them; typing is available as a backup |
| **US-4** | As a job seeker, I want a **timer**, so I feel real interview pressure | A visible timer runs during the answer (default 2 minutes; 3 for product design and guesstimates) |
| **US-5** | As a job seeker, I want a **score and clear feedback**, so I know exactly what to improve | Feedback shows: overall score (1–10), scores per rubric area, 2 strengths, 2 gaps, and an improved sample answer |
| **US-6** | As a job seeker, I want to **retry a question**, so I can apply the feedback straight away | A "Try again" button lets the user re-answer the same question and see the new score next to the old one |
| **US-7** | As a job seeker, I want a **session summary**, so I know my strong and weak areas | After ending a session, the user sees: questions attempted, average score, best area, weakest area, top 3 tips |

---

## 6. ⚙️ Functional Requirements

| ID | Requirement | Priority |
|---|---|---|
| FR-1 | Role and question-type selection screen | P0 |
| FR-2 | AI question generation using the selected role and type | P0 |
| FR-3 | Voice recording in the browser | P0 |
| FR-4 | Speech-to-text transcription of the answer | P0 |
| FR-5 | Text answer input (fallback) | P0 |
| FR-6 | Answer timer | P0 |
| FR-7 | AI scoring against the rubric (see section 7) | P0 |
| FR-8 | Feedback display: score, strengths, gaps, sample answer | P0 |
| FR-9 | Retry question with score comparison | P1 |
| FR-10 | End-of-session summary | P0 |
| FR-11 | Question read aloud (text-to-speech) | P2 |

*P0 = must have for launch · P1 = should have · P2 = nice to have*

---

## 7. 🤖 AI Requirements

### 7.1 Model
- **Model:** Google Gemini (free tier API). It handles question generation, audio transcription and answer scoring.
- **Why:** free to use, supports audio input, good quality for structured feedback, works on a low-spec laptop because it runs in the cloud.
- **Backup option:** Groq (free tier) for faster text responses.

### 7.2 Scoring Rubric

Every answer is scored 1–10 on four areas. The rubric is shown to the user so the score feels fair and understandable.

| Area | What we look for |
|---|---|
| **Structure** | Clear beginning, middle and end; uses a framework (e.g., STAR for behavioural, CIRCLES for product design) |
| **Relevance** | Actually answers the question that was asked |
| **Depth & Insight** | Specific examples, user thinking, trade-offs, numbers |
| **Communication** | Concise, confident, no rambling |

**Overall score** = average of the four areas, rounded to one decimal place.

### 7.3 AI Behaviour Rules
- Feedback must be **specific** ("You didn't mention any metric to measure success"), never generic ("Good answer!")
- Tone is **honest but encouraging**, like a supportive senior PM
- Always give at least one strength, even for weak answers
- Must **not** invent facts about the user or about real companies
- If the answer is empty, off-topic or unclear, say so and ask the user to retry, rather than scoring it

### 7.4 Structured Output
The AI returns feedback in a fixed format (JSON), so the app can display it reliably:
```json
{
  "overall_score": 6.5,
  "scores": { "structure": 7, "relevance": 8, "depth": 5, "communication": 6 },
  "strengths": ["...", "..."],
  "gaps": ["...", "..."],
  "sample_answer": "..."
}
```

---

## 8. 🛡️ Non-Functional Requirements

| Area | Requirement |
|---|---|
| **Speed** | Question appears in < 5 s; feedback appears in < 15 s |
| **Cost** | ₹0 to run, using free-tier APIs and free hosting (Streamlit Community Cloud) |
| **Privacy** | Voice recordings are **not stored** after transcription; no login or personal data required; a clear privacy note on screen |
| **Device** | Works in Chrome on a laptop; mobile browser as a stretch goal |
| **Reliability** | If the AI call fails, show a friendly error and a "Try again" button |

---

## 9. 📊 Success Metrics

### ⭐ North Star Metric
**Number of answers that receive feedback per week.** Each one is a moment where a user learns something they couldn't learn before.

### Input Metrics
| Metric | Target (first 4 weeks) |
|---|---|
| Session completion rate (users who answer 3+ questions) | ≥ 60% |
| Retry rate (users who retry at least one question) | ≥ 40% |
| Score improvement on retry | Average +1.0 point |
| Return rate (second session within 7 days) | ≥ 30% |

### Guardrail Metrics (must not get worse)
| Metric | Limit |
|---|---|
| Feedback rated "not helpful" by users | < 20% |
| Error / failed AI responses | < 5% |
| Average feedback wait time | < 15 s |

*Targets are early assumptions for a portfolio MVP and will be revised after beta testing.*

---

## 10. 🧪 AI Evaluation Plan

Before launch, test the AI on a fixed **evaluation set**:
1. Write **20 test answers** across all 5 question types: some strong, some average, some weak, plus edge cases (empty, off-topic, Hinglish)
2. Score each answer **manually** using the same rubric
3. Compare the AI's scores with the manual scores
4. **Pass criteria:**
   - AI score within ±1.5 points of the manual score for ≥ 80% of answers
   - Strong answers always score higher than weak answers
   - 100% of empty or off-topic answers are flagged, not scored
   - Same answer submitted twice gets a score within ±1 point (consistency)
5. Record results and failures in `docs/06-ai-evaluation.md`

---

## 11. ⚠️ Risks & Mitigations

| Risk | Impact | Mitigation |
|---|---|---|
| **AI scores feel random or unfair** | Users lose trust | Show the rubric; test consistency in the evaluation; low temperature setting |
| **AI hallucinates** (invents facts or frameworks) | Wrong advice | Strict prompt rules; sample answers labelled "example only"; evaluation set checks |
| **Feedback is too harsh** | Demotivates nervous users | Always include strengths; encouraging tone rule |
| **Poor transcription** (accents, background noise) | Unfair low scores | Show the transcript so the user can check it; allow text-answer fallback |
| **Bias** (e.g., penalising Indian English or Hinglish) | Unfair to target users | Include Indian English and Hinglish answers in the evaluation set |
| **Privacy concerns about voice** | Users avoid speaking | Don't store audio; clear on-screen privacy note |
| **Free-tier API limits** | App stops working at high usage | Show a friendly "busy" message; backup model option |

---

## 12. 🚀 Release Plan

| Phase | What | Who |
|---|---|---|
| **Phase 1: Build** | Working MVP with all P0 features | Me |
| **Phase 2: Evaluate** | Run the 20-answer evaluation set; fix prompt issues | Me |
| **Phase 3: Beta** | Share with survey respondents who volunteered as beta testers; collect feedback | 5–10 beta users |
| **Phase 4: Launch** | Public demo link on GitHub and LinkedIn, with a demo video | Public |
| **Phase 5: Iterate** | Add P1/P2 features based on beta feedback | Me |

---

## 13. ❓ Open Questions

- Will users prefer voice or text answers? *(Validate in beta)*
- Is a 1–10 score motivating or stressful for nervous users? *(Validate in beta)*
- Should Hindi/Hinglish support move up in priority? *(Check survey results)*
- How many questions make an ideal session length? *(Track in beta)*
