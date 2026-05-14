from google.genai import types
from google.genai.live import AsyncSession

import inspect
print("--- LiveConnectConfig ---")
print(inspect.signature(types.LiveConnectConfig))
print("\n--- AsyncSession.send ---")
print(inspect.signature(AsyncSession.send))
print("\n--- AsyncSession.send_realtime_input ---")
print(inspect.signature(AsyncSession.send_realtime_input))
print("\n--- LiveClientRealtimeInput ---")
print(inspect.signature(types.LiveClientRealtimeInput))
