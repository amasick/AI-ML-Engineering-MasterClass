"""A local stand-in for an LLM REST API (Gemini-style JSON), for practising HTTP without a key.
Run:  python mock_llm_server.py      → http://127.0.0.1:8765
It is NOT a model: replies are canned so the class can see status codes, Retry-After, streaming and messy JSON."""
import json, re, time, asyncio
from fastapi import FastAPI, Request, Header
from fastapi.responses import JSONResponse, StreamingResponse
app = FastAPI()
CALLS = {"n": 0, "flood": 0}

def gemini_shape(text, finish="STOP", prompt_tokens=40):
    return {"candidates": [{"content": {"role": "model", "parts": [{"text": text}]}, "finishReason": finish}],
            "usageMetadata": {"promptTokenCount": prompt_tokens, "candidatesTokenCount": max(1, len(text) // 4), "totalTokenCount": prompt_tokens + max(1, len(text) // 4)}}

VARIANTS = {
 "1": '{"order_id": "TB-4521", "issue": "late", "minutes_late": 25, "refund_requested": false}',
 "2": '```json\n{"order_id": "TB-4521", "issue": "late", "minutes_late": 25, "refund_requested": false}\n```',
 "3": '{"order_id": "TB-4521", "issue": "late"}',
 "4": '{"order_id": "4521", "issue": "very late", "minutes_late": "twenty five", "refund_requested": "no"}',
}

@app.post("/v1beta/models/{model}:generateContent")
async def generate(model: str, req: Request, x_goog_api_key: str | None = Header(default=None)):
    if not x_goog_api_key:
        return JSONResponse({"error": {"code": 401, "message": "API key missing", "status": "UNAUTHENTICATED"}}, 401)
    CALLS["n"] += 1
    body = await req.json()
    prompt = body["contents"][-1]["parts"][0]["text"]
    if "flood" in prompt:
        CALLS["flood"] += 1
    if "flood" in prompt and CALLS["flood"] % 3 != 0:          # 2 of every 3 "flood" calls are rate-limited
        return JSONResponse({"error": {"code": 429, "message": "Resource exhausted", "status": "RESOURCE_EXHAUSTED"}}, 429, headers={"Retry-After": "1"})
    if "max_tokens_demo" in prompt:
        return gemini_shape("Sorry about the delay with TB-4521. We have", finish="MAX_TOKENS")
    m = re.search(r"variant=(\d)", prompt)
    if m:
        return gemini_shape(VARIANTS[m.group(1)])
    return gemini_shape("Sorry! TB-4521 is 25 minutes late. A ₹50 coupon is on its way.", prompt_tokens=max(1, len(prompt) // 4))

@app.post("/v1beta/models/{model}:streamGenerateContent")
async def stream(model: str, x_goog_api_key: str | None = Header(default=None)):
    words = "Sorry! TB-4521 is 25 minutes late. A coupon is on its way.".split(" ")
    async def gen():
        for w in words:
            yield "data: " + json.dumps(gemini_shape(w + " ")) + "\r\n\r\n"
            await asyncio.sleep(0.05)
    return StreamingResponse(gen(), media_type="text/event-stream")

if __name__ == "__main__":
    import uvicorn; uvicorn.run(app, host="127.0.0.1", port=8765)
