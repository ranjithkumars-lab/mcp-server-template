# Production Dockerfile
FROM python:3.11-slim

WORKDIR /app

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

# Copy dependencies
COPY pyproject.toml uv.lock ./

# Install dependencies without the project itself
RUN uv sync --frozen --no-dev --no-install-project

# Copy the rest of the application
COPY app ./app

# Expose port if using HTTP transport in the future
# EXPOSE 8000

# Set entrypoint
CMD ["uv", "run", "-m", "app.server"]
