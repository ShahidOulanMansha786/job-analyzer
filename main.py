import json
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, ValidationError
from typing import Literal


load_dotenv()      # reads GROQ_API_KEY from the .env file
client = Groq()    # uses that key automatically


# 1. The shape we want back
class JobPost(BaseModel):
    title: str
    company: str | None              # None = not mentioned
    skills: list[str]
    min_years_experience: int | None
    work_mode: Literal["onsite", "hybrid", "remote"] | None
    salary: str | None


# 2. The rules for the model
SYSTEM_PROMPT = (
    "You extract information from job posts. "
    "Only use facts written in the post. "
    "If something is not mentioned, use null. Never guess."
)


# 3. Call the model, check the answer, retry once if it's broken
def analyze(job_text: str) -> JobPost:
    for attempt in range(2):
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            temperature=0,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": job_text},
            ],
            response_format={
                "type": "json_schema",
                "json_schema": {
                    "name": "job_post",
                    "schema": JobPost.model_json_schema(),
                },
            },
        )
        raw = response.choices[0].message.content
        try:
            job = JobPost.model_validate(json.loads(raw))
            print(f"Tokens used: {response.usage.total_tokens}")
            return job
        except (json.JSONDecodeError, ValidationError) as error:
            print(f"Attempt {attempt + 1} failed: {error}")
    raise RuntimeError("No valid answer after 2 tries")


if __name__ == "__main__":
    post = """
    We are hiring a Junior AI Engineer at DataNest, Lahore.
    You will build chatbots using Python and LangChain.
    Requirements: 1+ years of Python, knowledge of SQL and Docker.
    This is a hybrid role. Salary: PKR 150,000 - 200,000.
    """
    job = analyze(post)
    print(job.model_dump_json(indent=2))