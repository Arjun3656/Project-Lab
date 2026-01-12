from app.services.ai_client import call_groq, call_cohere_summarize, call_cohere_plan
from app.utils.rate_limiter import check_and_increment_usage


def ask_ai(prompt: str, user_id: str, model: str = "cohere") -> dict:
    # For simplicity these are sync calls to the placeholder async clients
    allowed = check_and_increment_usage(user_id, api=model, cost=1)
    if not allowed:
        return {"error": "rate_limit_exceeded"}
    if model == "groq":
        # call_groq is async; run it synchronously for now
        import asyncio
        result, cost = asyncio.get_event_loop().run_until_complete(call_groq(prompt))
        return {"answer": result}
    # default to cohere
    # use summarize/plan depending on prompt (simple heuristic)
    if prompt.lower().startswith("summarize:"):
        text = prompt[len("summarize:"):].strip()
        import asyncio
        result = asyncio.get_event_loop().run_until_complete(call_cohere_summarize(text))
        return {"answer": result}
    if prompt.lower().startswith("plan:"):
        context = prompt[len("plan:"):].strip()
        import asyncio
        result = asyncio.get_event_loop().run_until_complete(call_cohere_plan(context))
        return {"answer": result}
    # fallback: echo
    return {"answer": f"I would process: {prompt[:120]}"}