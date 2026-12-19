# Class 7 run-sheet · Python for AI engineers II (instructor)

Saturday/Sunday 12:00–15:00 · one 10-minute break · PDF: Class 07 - Python for AI Engineers II.pdf (22 pages). Timings are a plan — adjust live.

## Before class (11:30)
- PDF open in Noteful on the iPad; screen share + camera tested.
- Run every cell of `code/c07_types_pydantic_rest.ipynb` once so outputs are cached in case the API or Colab is slow.

## Timeline
| start | end | min | segment | pages | notes |
|---|---|---|---|---|---|
| 12:00 | 12:10 | 10 | Start: recap + today's question | p1–2 | Camera on, PDF open in Noteful. Ask the room the cover question; take 2–3 answers. |
| 12:10 | 12:25 | 15 | Part 1 · Type hints | p3–4 | Check: “Type hints in Python are enforced…” |
| 12:25 | 13:00 | 35 | Part 2 · Pydantic | p5–8 | Live/demo: p6 · Check: “Best way to send JSON with httpx?” |
| 13:00 | 13:55 | 55 | Part 3 · REST and JSON | p9–15 | Live/demo: p10, p11, p15 · Check: “What does `Retry-After` tell you?” |
| 13:55 | 14:05 | 10 | Break | — | Leave the cover question on screen. |
| 14:05 | 14:35 | 30 | Build lab | p16–19 | Check: “Why isn't `json.loads` enough for LLM output?” |
| 14:35 | 14:50 | 15 | Hands-on: notebook walkthrough + assignment brief | code/c07_types_pydantic_rest.ipynb | Run the setup cell live, show one result, open `c07_assignment.ipynb` and read the brief + rubric together. |
| 14:50 | 15:00 | 10 | Wrap-up: interview questions, homework, closing | p20–22 | Pick 2 interview questions to answer aloud; point to homework.md and PREP.md for next class; closing page (LinkedIn + Get SDE Ready). |

## If something goes wrong
- **API 429 / quota / outage:** switch to the cheaper model (`CHEAP`), lower the sample size, or show the cached output and the PDF numbers — keep teaching, don't debug live for more than 2 minutes.
- **Colab slow or no GPU:** use the pre-run notebook; explain the result; students run it after class.
- **Dataset download slow:** the notebooks sample small slices first; restart and run the setup cell again.
- **Running late:** shorten the hands-on block to the setup cell + assignment brief; move one interview question to the next class.

## Mistakes to pre-empt (say them before students make them)
- Trusting LLM JSON without validation.
- Retrying 400 errors forever.
- Logging full request bodies with keys or personal data.

## After class
- Share: the PDF, `cheatsheet.md`, `homework.md`, `flashcards.csv`, `interview_questions.md` and the assignment notebook (never `code/instructor/`).
- Next class prep: `../Class-08-Async-FastAPI-Docker/PREP.md`
