2:46 PMClaude responded: Great practical question.Great practical question. The challenge is that during a live voice conversation, most metrics are invisible — you can’t see milliseconds or WER scores just by talking. So you need to set up a proper measurement environment before you start talking. Here’s the complete step-by-step system.

The core principle first
You need to separate testing into two modes:
Mode 1 — API/programmatic testing: You send audio files to each platform via code and measure the numbers precisely. This gives you WER, latency, cost, and RAG accuracy.
Mode 2 — Human listening testing: You actually talk to the agent and rate what you hear. This gives you MOS score, naturalness, and conversational feel.
You cannot measure WER by just talking — you need Mode 1 for that. But you cannot measure naturalness by just running code — you need Mode 2 for that. Both are required.

Phase 1 — Prepare before testing anything
Step 1: Build your Bengali test audio set
Record 30 audio clips yourself (or hire a native BD Bengali speaker). Use your phone’s voice recorder app. Save as .wav files, 16kHz mono.
Structure your 30 clips like this:
Clip #TypeExample sentence1–5Standard Dhaka Bengali"আমার অ্যাকাউন্টের ব্যালেন্স কত?"6–10Banglish code-switch"আমার account এ problem হচ্ছে, please help করুন"11–15Number-heavy"আমার নম্বর শূন্য-এক-সাত-one-two-three-four-five-six"16–20Noisy backgroundSame sentences but recorded with fan/TV noise in background21–25Fast speechSame sentences spoken quickly26–30Sylheti/regionalRegional dialect sentences if your users speak them
Also write down the exact correct transcript for every clip. This is your “ground truth” file — you’ll compare every platform’s output against it.
Step 2: Build your knowledge base test set
Create a small Bengali knowledge base — 10–15 documents relevant to your actual app (product info, FAQs, policies, whatever your agent will actually use). Save as .txt or .pdf files.
Then write 20 test questions:

10 questions whose answers are clearly inside the documents
5 questions needing information from multiple documents combined
5 questions that are completely outside the knowledge base (the agent should say “I don’t know”)

Write the expected correct answer for each question. This is your RAG ground truth.
Step 3: Set up your measurement spreadsheet
Create a Google Sheet or Excel file with these columns:
Platform | Clip# | Platform_transcript | Correct_transcript |
WER | Latency_ms | Notes
You will fill this in for every single clip on every platform.

Phase 2 — Measure STT accuracy (WER)
You cannot measure WER by listening. You must do this programmatically. Here is exactly how.
Step 4: Sign up for API access on each platform
Every major platform has a free tier or trial credits. Sign up for:

Soniox (free credits at soniox.com)
ElevenLabs (free tier)
OpenAI (Whisper is very cheap, ~$0.006/min)
Google Cloud (free $300 credit for new accounts)
Azure (free tier available)
Deepgram (free $200 credits)
Gladia (10 hours free/month)
AssemblyAI (free tier)

Step 5: Send your audio files to each platform’s API
You don’t need to be a programmer. Use these tools depending on your comfort level.
Option A — No coding at all: Use Postman (free desktop app). Every STT provider has a Postman collection. You drag and drop your .wav file, click Send, and the platform returns the transcript as text.
Option B — Simple Python script (copy-paste, no programming knowledge needed):
pythonimport requests

audio_file = “clip_01.wav”
api_key = “YOUR_API_KEY_HERE”

with open(audio_file, “rb”) as f:
response = requests.post(
“https://api.openai.com/v1/audio/transcriptions”,
headers={“Authorization”: f"Bearer {api_key}"},
files={“file”: f},
data={“model”: “whisper-1”, “language”: “bn”}
)

print(response.json()[“text”])
Replace the URL and parameters for each platform. Run the same script 30 times (once per audio clip) and copy each transcript into your spreadsheet.
Step 6: Calculate WER automatically
Once you have all transcripts in your spreadsheet, use this free online tool: jiwer.readthedocs.io or simply use the website wer.io where you paste the correct transcript and the platform’s transcript and it calculates WER instantly.
Or use this simple formula in your spreadsheet:
WER = (Substitutions + Deletions + Insertions) / Total words in correct transcript × 100
For Bengali specifically, count by words separated by spaces. A substitution is a wrong word, a deletion is a missing word, an insertion is an extra word the platform hallucinated.
Step 7: Document your STT results
Fill your spreadsheet. For each platform, you now have:

Average WER across all 30 clips
WER for standard Bengali only (clips 1–5)
WER for Banglish (clips 6–10)
WER for numbers (clips 11–15)
WER for noisy audio (clips 16–20)

Phase 3 — Measure latency
Step 8: Set up a simple latency test
Latency cannot be measured by listening with your ears — humans cannot reliably judge the difference between 300ms and 600ms. You need a timestamp.
The simplest method — use a free tool called Audacity:

Download Audacity (free, audacityteam.org)
Open a terminal/command prompt
Call the platform’s voice endpoint and record the entire session (your audio out + agent audio back) as one continuous recording
In Audacity, zoom into the waveform — you can visually see exactly where your speech ends (flat line) and where the agent’s audio begins (new waveform)
Click on the exact point where your speech ends — Audacity shows the timestamp at the bottom in milliseconds
Click on the exact point where agent audio begins — read that timestamp
Subtract: that gap is your end-to-end latency

The more accurate method — use a Python script:
pythonimport time
import sounddevice as sd
import numpy as np

Record your voice

print(“Start speaking…”)
start_time = time.time()
recording = sd.rec(int(3 * 16000), samplerate=16000, channels=1)
sd.wait()
speech_end_time = time.time()

Send to API and measure response

response_start = time.time()

… your API call here …

first_audio_byte_time = time.time()

latency_ms = (first_audio_byte_time - speech_end_time) * 1000
print(f"Latency: {latency_ms:.0f}ms")
Run this test 20 times per platform and record the median value (not average — latency has outliers that skew averages).
Step 9: Test latency under load
Sign up for a free account at loader.io or k6.io. These tools can simulate multiple simultaneous requests. Send 10 simultaneous API requests using your test audio file and measure if latency degrades. This tells you if the platform slows down when multiple users call at the same time.

Phase 4 — Measure TTS voice quality (the human test)
Step 10: Generate test audio clips from each platform
Take these 10 Bengali sentences and generate TTS audio from every platform you’re testing:

1. আপনার অর্ডার নম্বর ৭৮৪৩২ সফলভাবে নিশ্চিত করা হয়েছে।
2. আপনি কি আপনার ডেলিভারির তারিখ পরিবর্তন করতে চান?
3. আপনার অ্যাকাউন্টে এই মাসে ৳৫,২৩০ টাকা জমা হয়েছে।
4. দুঃখিত, আমি আপনার সমস্যাটি সম্পূর্ণভাবে বুঝতে পারছি না।
5. ধন্যবাদ আমাদের সাথে যোগাযোগ করার জন্য।
6. আপনার পরবর্তী EMI payment তারিখ হলো ১৫ই জুন।
7. কোনো সমস্যার জন্য আমাদের হেল্পলাইনে কল করুন।
8. আপনার নতুন পাসওয়ার্ড সেট করতে OTP টি দিন।
9. আমাদের সার্ভিস সকাল ৯টা থেকে রাত ৯টা পর্যন্ত পাওয়া যাবে।
10. আপনার complaint টি নথিভুক্ত করা হয়েছে, ২৪ ঘণ্টার মধ্যে সমাধান করা হবে।
Save each platform’s output as named files: elevenlabs_01.mp3, google_01.mp3, azure_01.mp3, etc.
Step 11: Run blind human evaluation
This is the most important part of TTS testing. Do not listen yourself — you are biased because you know which platform is which.
Find 3–5 native Bangladeshi Bengali speakers (friends, colleagues, family). Give each of them this simple rating sheet:
AUDIO CLIP RATING FORM
Listen to each clip and rate without knowing which platform it came from.

Clip ID: ___

1. How natural does this sound? (1 = very robotic, 5 = sounds human)  ___
2. Are any words mispronounced?  Yes / No
If yes, which words: _______________
3. Does the voice sound Bangladeshi?  Yes / Sounds Indian / Sounds foreign
4. Is the sentence rhythm natural?  Yes / Sounds choppy / Sounds too fast
Play the clips in random order (shuffle them so evaluators don’t hear all clips from one platform in sequence). Average the scores across all evaluators per platform.

Phase 5 — Measure RAG accuracy
Step 12: Upload your knowledge base to each platform
Go to each platform’s dashboard and upload your 10–15 Bengali documents to their knowledge base feature. For platforms that don’t have a hosted KB (Soniox, Gladia), skip this step — they’re STT-only tools.
Step 13: Test with your 20 questions
Ask each of your 20 test questions to the agent. For each response, record in your spreadsheet:
Question | Expected answer | Platform’s answer | Score
Score each response:

The agent gave the correct answer clearly = 2 points
The agent gave a partially correct answer = 1 point
The agent said “I don’t know” when it should have = 0 points (honest but unhelpful)
The agent gave a wrong answer from the KB = -1 point (retrieval failure)
The agent made up an answer not in KB = -2 points (hallucination — most dangerous)

For the 5 out-of-KB questions specifically: the correct behavior is to say “I don’t have that information.” If the agent confidently gives a made-up answer, that’s a critical failure.
Step 14: Test Bengali text encoding
Many platforms have bugs with Bengali Unicode text in their knowledge bases. Test this specifically: upload a document that contains Bengali numerals (০১২৩৪৫৬৭৮৯), special characters (ৎ, ়, ঁ), and compound letters (ক্ষ, জ্ঞ, ট্ট). Ask a question whose answer contains these characters. If the agent misreads or skips them, mark it as an encoding issue.

Phase 6 — Measure cost
Step 15: Calculate your real all-in cost per minute
After running all your tests, check your billing dashboard on each platform. You will see exactly what you were charged for your test usage. Divide the total cost by the total minutes of audio you processed.
For platforms with multiple billing components (Vapi charges platform fee + STT + LLM tokens + TTS separately), add them all together. This gives you the true cost per minute at your actual usage pattern.

Phase 7 — Fill your scorecard and decide
Step 16: Score each dimension 1–10
Use this conversion table to turn your measured numbers into scores:
WER (standard Bengali) → STT score:
WERScoreBelow 5%105–8%88–12%612–18%418–25%2Above 25%1
Median TTFA → Latency score:
TTFAScoreBelow 300ms10300–500ms8500–800ms6800–1200ms41200–2000ms2Above 2s1
Human MOS → TTS score:
MOSScore4.5–5.0104.0–4.483.5–3.963.0–3.442.5–2.92Below 2.51
RAG accuracy (out of 40 points max) → LLM+RAG score:
Points scoredScore36–401030–35822–29614–2148–132Below 81
Step 17: Calculate your weighted total
Apply the formula from the framework:
Total = (STT × 0.25) + (Latency × 0.20) + (TTS × 0.15) + (LLM_RAG × 0.25) + (Reliability × 0.10) + (Cost × 0.05)
The platform with the highest weighted total score is your best option for your specific use case. Compare the scores side by side and also look at where each platform’s weakest dimension is — sometimes a platform scores high overall but has one critical failure (like 40% WER on numbers) that disqualifies it for your use case even if everything else is good.

The entire process from setup to final decision takes about 5–7 days of part-time work. The most time-consuming part is collecting the 20 human TTS ratings, so start that process early by sending the audio clips to your evaluators while you’re still running the programmatic tests in parallel.