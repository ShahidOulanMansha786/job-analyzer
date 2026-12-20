# 1. Start from a small Linux that already has Python
FROM python:3.13-slim

# 2. Bring in uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# 3. Work inside /app in the box
WORKDIR /app

# 4. Install packages FIRST (this step is cached)
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

# 5. THEN copy your code
COPY . .

# 6. Use the packages uv installed
ENV PATH="/app/.venv/bin:$PATH"

# 7. Start the API when the container starts
CMD ["fastapi", "run", "app.py", "--host", "0.0.0.0", "--port", "8000"]