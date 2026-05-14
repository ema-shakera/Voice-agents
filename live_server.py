import asyncio
import os
import json
import websockets
from google import genai
from google.genai import types

API_KEY = os.environ.get("GEMINI_API_KEY")
# Using the latest live model available for this API key
model = "gemini-3.1-flash-live-preview" 

async def gemini_bridge(websocket):
    if not API_KEY:
        await websocket.send(json.dumps({"error": "GEMINI_API_KEY is not set. Please set the key in the terminal before running."}))
        return

    print("\n🌐 Browser connected! Initializing Gemini Live...")
    client = genai.Client()
    
    config = types.LiveConnectConfig(
        system_instruction="You are a helpful customer support agent for a Bangladeshi e-commerce company. You must ONLY speak in Bengali or Banglish. Be very concise.",
        response_modalities=["AUDIO"]
    )

    try:
        async with client.aio.live.connect(model=model, config=config) as session:
            print("🚀 Connected to Gemini Live API! Listening for browser audio...")
            await websocket.send(json.dumps({"status": "connected"}))
            
            async def receive_from_browser():
                try:
                    async for message in websocket:
                        if isinstance(message, bytes):
                            # Browser sends raw 16kHz Int16 PCM audio bytes
                            await session.send_realtime_input(
                                audio=types.Blob(data=message, mime_type="audio/pcm;rate=16000")
                            )
                except websockets.exceptions.ConnectionClosed:
                    print("🛑 Browser connection closed.")

            async def receive_from_gemini():
                try:
                    async for response in session.receive():
                        server_content = response.server_content
                        if server_content and server_content.model_turn:
                            for part in server_content.model_turn.parts:
                                # DEBUG: print the keys/attributes available on the part
                                print(f"Received part attributes: {dir(part)}")
                                if part.text:
                                    print(f"Transcript chunk: {part.text}")
                                    await websocket.send(json.dumps({"transcript": part.text}))
                                if part.inline_data and part.inline_data.data:
                                    await websocket.send(part.inline_data.data)
                except asyncio.CancelledError:
                    pass

            # Run both streaming loops simultaneously
            await asyncio.gather(receive_from_browser(), receive_from_gemini())
            
    except Exception as e:
        print(f"❌ Gemini connection error: {e}")
        try:
            await websocket.send(json.dumps({"error": str(e)}))
        except:
            pass

async def main():
    port = 8080
    print("="*60)
    print(f"🎙️ Starting WebSocket Server for Gemini Live on ws://localhost:{port}")
    print("="*60)
    async with websockets.serve(gemini_bridge, "localhost", port):
        await asyncio.Future()  # run forever

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nServer shutting down.")
