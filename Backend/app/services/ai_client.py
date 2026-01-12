import os
import asyncio

async def call_groq(prompt: str):
    # Use GROQ if API key is set; otherwise return mock
    groq_key = os.getenv('GROQ_KEY')
    if not groq_key:
        # Mock response
        return f"Mock answer for: {prompt}", 1
    # Minimal placeholder: in production implement real HTTP calls
    # Keep function async
    await asyncio.sleep(0.1)
    return f"GROQ answer for: {prompt}", 10

async def call_cohere_summarize(text: str):
    cohere_key = os.getenv('COHERE_KEY')
    if not cohere_key:
        return f"Mock summary: {text[:120]}..."
    await asyncio.sleep(0.1)
    return f"Cohere summary for text"

async def call_cohere_plan(context: str):
    cohere_key = os.getenv('COHERE_KEY')
    if not cohere_key:
        return f"Mock plan based on: {context[:120]}..."
    await asyncio.sleep(0.1)
    return f"Cohere plan for context"
