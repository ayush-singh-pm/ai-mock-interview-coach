# 05 · Wireframes: AI Mock Interview Coach

Low-fidelity wireframes for the MVP. They show **layout and flow only**, not final colours or styling.

![AI Mock Interview Coach wireframes](wireframes-v1.png)

---

## 🔁 User flow

**Setup → Interview question → Feedback → (Try again or Next question) → Session summary**

---

## 🧩 Screen-by-screen notes

### 1. Setup
| Element | Why it's there | PRD link |
|---|---|---|
| Role dropdown + question-type chips | User practises what matters to them | US-1, FR-1 |
| Answer time + questions per session | Lets user control session length | US-4 |
| "Your voice is not stored" note | Builds trust; reduces privacy worry about speaking | Risk: privacy |
| One clear "Start Interview" button | Only one main action per screen = less confusion | — |

### 2. Interview question
| Element | Why it's there | PRD link |
|---|---|---|
| Progress bar + "Question 2 of 5" | User knows how much is left | — |
| Countdown timer | Real interview pressure | US-4, FR-6 |
| Big mic button | Voice is the main way to answer | US-3, FR-3 |
| "Or type your answer" box | Backup when mic fails or surroundings are noisy | FR-5, Risk: transcription |
| "Listen" button | Question read aloud (later version) | FR-11 (P2) |
| Skip | User isn't stuck on a question they can't answer | — |

### 3. Feedback
| Element | Why it's there | PRD link |
|---|---|---|
| Big overall score | Instant, clear result | US-5 |
| 4 rubric bars | Shows *why* the score is what it is, so it feels fair | AI rubric (7.2) |
| Strengths shown **before** gaps | Encouraging tone; motivates nervous users | AI rule (7.3), Risk: harsh feedback |
| Better sample answer (collapsed) | User can learn, but tries on their own first | US-5 |
| Transcript (collapsed) | User can check the AI heard them correctly | Risk: transcription |
| Try again | Apply feedback straight away | US-6, FR-9 |

### 4. Session summary
| Element | Why it's there | PRD link |
|---|---|---|
| 4 stat cards | Quick overview of the session | US-7, FR-10 |
| Top 3 tips | Clear actions for next time | US-7 |
| "Practise weakest area" | Encourages a return session (return-rate metric) | Metric: return rate |
| "Was this feedback helpful?" | Measures feedback quality | Guardrail metric |

---

## 🎨 Design decisions

1. **Mobile-sized screens.** Many target users browse on phones, and narrow screens force a simple, focused layout.
2. **One main action per screen.** The dark button is always the next step.
3. **Score + reasons together.** A number alone feels random; the rubric bars explain it.
4. **Hidden by default:** sample answer and transcript are collapsed to keep the feedback screen clean.

---

## ✅ Next
- [ ] Get feedback on these wireframes from 2–3 people
- [ ] Build the working prototype (Streamlit)
