
# Job Post Analyzer

Turns any job post into clean, structured data (title, skills, experience, work mode, salary) using an LLM with validated JSON output.

## Why

Job posts are messy free text. Code needs structured data to compare, filter, and match jobs. This API does that in one call.

## How it works

1. FastAPI receives the job post and checks the input (50–20,000 characters).
2. The text goes to `openai/gpt-oss-20b` on Groq at temperature 0 with a JSON schema.
3. Pydantic validates the answer. If it's invalid, the call is retried once.
4. Missing facts come back as `null`: the model is told never to guess.

## Run it

```bash
uv sync
echo "GROQ_API_KEY=your_key" > .env
uv run fastapi dev app.py
```

Open http://127.0.0.1:8000/docs to try it.

## Example

Input: "Junior AI Engineer at DataNest, Lahore... hybrid role..."
Output:

```json
{"title": "Junior AI Engineer", "company": "DataNest", "work_mode": "hybrid", ...}
```

## Design decisions

- **`work_mode` is a fixed choice (onsite/hybrid/remote), not true/false.**
  A yes/no field forced "hybrid" jobs into the wrong answer.
- **Input limited to 20,000 characters**, so one request can't run up the bill.

## Next

- [ ] Evaluation set with accuracy score
- [ ] Docker + live deployment
