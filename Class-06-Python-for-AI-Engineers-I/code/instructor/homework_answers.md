# Class 6 homework — answer key (instructor only) · Python for AI engineers I

## Easy (10 min each)
1. Get the reply text from {'choices': [{'message': {'content': 'Hi'}}]}.
   - **Answer:** resp['choices'][0]['message']['content']
2. What's wrong with def add(msg, history=[])?
   - **Answer:** The default list is shared across calls — one user's chat leaks into another's.

## Medium (30 min each)
1. Write a function that reads orders.json and returns total amount per city, handling a missing file gracefully.
   - **Answer:** Use pathlib.Path.exists / try FileNotFoundError, json.load, a dict accumulator or collections.Counter.
2. You committed a key. List the steps.
   - **Answer:** Revoke/rotate the key now, remove it from code, purge history if needed, add .env to .gitignore, check usage logs.

## Hard (2–4 hours)
1. Build a small CLI that loads a JSONL of chats, keeps a Chat dataclass per user, and writes a summary CSV (messages per user, last message time). Include tests.
   - **Answer:** Look for dataclasses, pathlib, csv/json, specific exceptions and at least 3 pytest tests.

## Marking guide
- Easy: correct idea in their own words.
- Medium: correct numbers or working code, with the method shown.
- Hard: runs end to end, reports numbers, explains one trade-off.
