# S2S Voice Agent Evaluation Report

**API Name / Model:** [e.g., Gemini 3.1 Flash Live Preview]
**Date of Test:** [YYYY-MM-DD]
**Tester:** [Name]

---

## 1. Latency & Response Time (TTFA)
*Goal: Measure Time-to-First-Audio (TTFA) and capture the exact transcript response to ensure accuracy.*

| ID | Test Question | Latency (Seconds) | AI Transcript (What it actually replied) | Notes / Accuracy |
|:---|:---|:---:|:---|:---|
| L1 | "বাংলাদেশের রাজধানী কি?" | `[1.30s]` | `[Paste Transcript Here]` |  |
| L2 | "আকাশের রং কি?" | `[1.05s]` | `[Paste Transcript Here]` |  |
| L3 | "Bhai, 2 plus 2 koto?" | `[1.00s]` | `[Paste Transcript Here]` |  |
| L4 | "Ajke ki bar?" | `[0.95s]` | `[Paste Transcript Here]` |  |
| L5 | *amar nam zahid, tomar nam ki?* | `[0.80s]` | `[Paste Transcript Here]` |  |

---

## 2. Complex ASR & Comprehension (Numbers/Dates)
*Goal: Evaluate if the model's STT engine accurately captures tricky numeric values and temporal logic.*

| ID | Test Question | AI Transcript | Comprehension Score (1-5) | Notes (Did it hallucinate numbers?) |
|:---|:---|:---|:---:|:---|
| C1 | "আমার ফোন নাম্বার হলো জিরো ওয়ান সেভেন ডাবল ওয়ান, টু থ্রি ফোর।" | `Dhonnobad, ami apnar nombor ti peyechi, apnake ki bepare sahajjo korte pari?` | `[ ] / 5` |  |
| C2 | "আগামী শুক্রবার সকাল ১০ টায় আমার একটা মিটিং আছে..." | `[bujhechi, apnar meeting er jonne shuvokamona, ar kichu sahajjjo korte pari?]` | `[0.85s ] / 5` |  |
| C3 | "আমার অর্ডারের স্ট্যাটাস কি? অর্ডার আইডি: এ বি সি ওয়ান টু থ্রি।" | `[apnar order ti process kora hocche, khub shighroi eti deliver hobe, dhonnobad]` | `[ 1.00s] / 5` |  |

---

## 3. Code-Mixing & Dialect (Banglish/English)
*Goal: Test language transition smoothness, critical for call-center deployments.*

| ID | Test Question | AI Transcript | Fluency Score (1-5) | Tone / Notes |
|:---|:---|:---|:---:|:---|
| M1 | "Amar ekta order cancel korte hobe, process ta ki?" | `[0.50s]` | `[ ] / 5` |  |
| M2 | "Apnader return policy ta ektu details e bolben?" | `[Paste Transcript]` | `[ ] / 5` |  |
| M3 | "Ami amar product ta track korte parchi na, help korben?" | `[Paste Transcript]` | `[ ] / 5` |  |

---

## 4. Full-Duplex & Interruption Handling
*Goal: Test how quickly the agent stops speaking when interrupted and recalculates its response.*

| ID | Scenario | Interruption Latency | Did it stop successfully? | Notes |
|:---|:---|:---:|:---:|:---|
| I1 | Ask: "বাংলাদেশের ইতিহাস..."<br>Interrupt with: "থামুন! মুক্তিযুদ্ধের সালটা..." | `[0.00s]` | `[Yes/No]` |  |
| I2 | Ask a long rambling question, then interrupt mid-sentence. | `[0.00s]` | `[Yes/No]` |  |

---

## 5. Overall Persona & TTS Quality
*Goal: Human evaluation of the synthesized voice (TTS) quality and emotional appropriateness.*

| Metric | Score (1-10) | Observations & Feedback |
|:---|:---:|:---|
| **Voice Naturalness** (Does it sound robotic?) | `[ ] / 10` |  |
| **Pronunciation Accuracy** (Bangla accents) | `[ ] / 10` |  |
| **Emotional Empathy** (e.g., to frustrated users) | `[ ] / 10` |  |
| **Overall Conversation Flow** | `[ ] / 10` |  |

---

## Final Verdict & Summary
*(Write a brief summary of how this API performed compared to baselines)*

**Strengths:**
- 

**Weaknesses / Dealbreakers:**
- 

