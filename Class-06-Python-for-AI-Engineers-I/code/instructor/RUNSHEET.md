# Class 6 run-sheet · Python for AI engineers I (instructor)

Saturday/Sunday 12:00–15:00 · one 10-minute break · PDF: Class 06 - Python for AI Engineers I.pdf (23 pages). Timings are a plan — adjust live.

## Before class (11:30)
- PDF open in Noteful on the iPad; screen share + camera tested.
- Run every cell of `code/c06_python_basics.ipynb` once so outputs are cached in case the API or Colab is slow.

## Timeline
| start | end | min | segment | pages | notes |
|---|---|---|---|---|---|
| 12:00 | 12:10 | 10 | Start: recap + today's question | p1–2 | Camera on, PDF open in Noteful. Ask the room the cover question; take 2–3 answers. |
| 12:10 | 12:40 | 30 | Part 1 · Data types | p3–6 | Check: “What does `def f(x, tags=[])` get wrong?” |
| 12:40 | 13:10 | 30 | Part 2 · Functions and errors | p7–10 | Live/demo: p10 · Check: “Why catch `ValueError` instead of a bare `except:`?” |
| 13:10 | 13:30 | 20 | Part 3 · Classes for state | p11–13 | Check: “`frozen=True` on a dataclass makes instances…” |
| 13:30 | 13:40 | 10 | Break | — | Leave the cover question on screen. |
| 13:40 | 14:10 | 30 | Part 4 · Git for AI projects | p14–17 | Live/demo: p16 · Check: “A generator is useful for a 10 GB log file because…” |
| 14:10 | 14:35 | 25 | Build lab | p18–20 | Live/demo: p18, p19 · Check: “Which structure gives O(1) average membership checks?” |
| 14:35 | 14:50 | 15 | Hands-on: notebook walkthrough + assignment brief | code/c06_python_basics.ipynb | Run the setup cell live, show one result, open `c06_assignment.ipynb` and read the brief + rubric together. |
| 14:50 | 15:00 | 10 | Wrap-up: interview questions, homework, closing | p21–23 | Pick 2 interview questions to answer aloud; point to homework.md and PREP.md for next class; closing page (LinkedIn + Get SDE Ready). |

## If something goes wrong
- **API 429 / quota / outage:** switch to the cheaper model (`CHEAP`), lower the sample size, or show the cached output and the PDF numbers — keep teaching, don't debug live for more than 2 minutes.
- **Colab slow or no GPU:** use the pre-run notebook; explain the result; students run it after class.
- **Dataset download slow:** the notebooks sample small slices first; restart and run the setup cell again.
- **Running late:** shorten the hands-on block to the setup cell + assignment brief; move one interview question to the next class.

## Mistakes to pre-empt (say them before students make them)
- def f(history=[]) — shares one list across all users.
- Bare except: hides real bugs.
- Committing .env or a notebook with an API key in its output.

## After class
- Share: the PDF, `cheatsheet.md`, `homework.md`, `flashcards.csv`, `interview_questions.md` and the assignment notebook (never `code/instructor/`).
- Next class prep: `../Class-07-Python-II-Types-Pydantic-REST/PREP.md`
