# HR Intelligence Assistant

A personal prototype that answers HR policy questions in English and Roman English with sources, and checks paid leave eligibility from a SQL database.

![Leave check demo](demo.png)

## How it works
1. Streamlit sends the question and the selected employee ID to the agent.
2. Code blocks questions that mention another employee's ID, before the LLM is called.
3. Gemini chooses a tool: policy search (ChromaDB) or leave check (SQLite and Python rules).
4. Gemini writes the answer from the tool result, with a source for policy answers.

Leave eligibility is calculated in Python, not by the LLM.

## Results (15-question test set)
| Test | Result |
|---|---|
| Keyword search, correct page in top 3 | [11]/12 |
| Embedding search, correct page in top 3 | [11]/12 |
| Agent answers correct (checked by hand) | 15/15 |

## What I learned
- A similarity cutoff could not separate answerable from unanswerable questions, so the LLM reads the results and can return NOT_FOUND.
- The agent once gave E002's result under E001's name. I added a check in code and tests for it.

## Run it
Create a `.env` file with `GEMINI_API_KEY=your_key`, then:
```
python -m pip install -r requirements.txt
python seed_db.py
python ingest.py
python -m pytest -q
python -m streamlit run app.py
```

## Limitations
- The employee selector is not a real login.
- Employee IDs are blocked in code, but names depend on the LLM.
- The test set is small, and all data is fictional.
- Policies were generated with AI. AI was also used for starter code and review.
