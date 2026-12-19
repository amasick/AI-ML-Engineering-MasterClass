# Class 7 homework — answer key (instructor only) · Python for AI engineers II

## Easy (10 min each)
1. Which status codes should you retry?
   - **Answer:** 429, 500, 502, 503, 504 (with backoff); not 400/401/403/404.
2. Why is json.loads not enough?
   - **Answer:** It checks syntax, not types, ranges or allowed values.

## Medium (30 min each)
1. Write a Pydantic model for a refund request with order id pattern, amount 1–2000 and reason from a fixed list.
   - **Answer:** BaseModel with Field(pattern=...), Field(ge=1, le=2000), Literal[...].
2. Convert a curl POST with a JSON body and an auth header to Python httpx.
   - **Answer:** httpx.post(url, headers={'Authorization': ..., 'Content-Type': 'application/json'}, json=body, timeout=30).

## Hard (2–4 hours)
1. Write a client for a flaky API: timeouts, retries with backoff and jitter on 429/5xx, Pydantic validation of responses, and tests using httpx.MockTransport.
   - **Answer:** Look for bounded retries, no retry on 4xx, validated outputs and deterministic tests.

## Marking guide
- Easy: correct idea in their own words.
- Medium: correct numbers or working code, with the method shown.
- Hard: runs end to end, reports numbers, explains one trade-off.
