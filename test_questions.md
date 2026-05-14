Viewed inspect_api.py:1-13

Here is a curated list of short, specific questions designed to test the different capabilities of a Speech-to-Speech (S2S) model like Gemini Live, especially for a Bangla/Banglish context. 

I've broken them down into categories so you can test specific metrics like latency, ASR comprehension, and interruption handling.

### 1. Latency & Response Time Tests (TTFA)
*Use these to measure exactly how fast the AI responds. They are short and have factual, direct answers.*
* **Bangla:** "বাংলাদেশের রাজধানী কি?" (What is the capital of Bangladesh?)
* **Bangla:** "আকাশের রং কি?" (What is the color of the sky?)
* **Banglish:** "Bhai, 2 plus 2 koto?" (Brother, what is 2 plus 2?)
* **Banglish:** "Ajke ki bar?" (What day is it today?)

### 2. Complex ASR & Entity Comprehension
*Use these to test if the model's STT (Speech-to-Text) correctly captures numbers, dates, and English terms mixed with Bangla.*
* **Numbers:** "আমার ফোন নাম্বার হলো জিরো ওয়ান সেভেন ডাবল ওয়ান, টু থ্রি ফোর।" (My phone number is 01711-234...) -> *Check if it reads the digits correctly.*
* **Dates/Time:** "আগামী শুক্রবার সকাল ১০ টায় আমার একটা মিটিং আছে, মনে করিয়ে দিতে পারবে?" (I have a meeting next Friday at 10 AM, can you remind me?)
* **Context/E-commerce:** "আমার অর্ডারের স্ট্যাটাস কি? অর্ডার আইডি: এ বি সি ওয়ান টু থ্রি।" (What is my order status? Order ID: ABC123.)

### 3. Code-Mixing (Banglish & English Integration)
*Testing how well it transitions between languages, as this is critical for call centers.*
* **Banglish 1:** "Amar ekta order cancel korte hobe, process ta ki?" (I need to cancel an order, what's the process?)
* **Banglish 2:** "Apnader return policy ta ektu details e bolben?" (Could you explain your return policy in detail?)
* **Banglish 3:** "Ami amar product ta track korte parchi na, help korben?" (I can't track my product, can you help?)

### 4. Interruption & Full-Duplex Tests
*Since Gemini Live is "full-duplex" (listens while speaking), test how quickly it stops and recalculates when you interrupt it.*
* **Step 1:** Ask a long question: "বাংলাদেশের ইতিহাস সম্পর্কে আমাকে বিস্তারিত বলুন।" (Tell me in detail about the history of Bangladesh.)
* **Step 2:** *Wait for it to start speaking, then loudly interrupt with:* "থামুন! আমি শুধু মুক্তিযুদ্ধের সালটা জানতে চাই।" (Stop! I just want to know the year of the liberation war.) -> *Measure how fast it cuts off its previous audio and answers the new prompt.*

### 5. Emotional / Persona Tone
*Testing the TTS (Text-to-Speech) quality and how natural the voice sounds.*
* **Frustrated Customer:** "আমি তিন দিন ধরে অপেক্ষা করছি, এখনো প্রোডাক্ট পাইনি! এটা কেমন সার্ভিস?" (I've been waiting for three days, still haven't received the product! What kind of service is this?) -> *Listen to see if the agent responds with a calm, empathetic tone.*

You can read these exact prompts directly into the Web UI microphone to see how it handles them!