FROM python:3.12-slim

WORKDIR /app

# Install dependencies first (cached layer)
COPY pyproject.toml .
RUN pip install --no-cache-dir -e .

# Copy application source
COPY sapphire_user/ sapphire_user/

EXPOSE 10003

CMD ["python", "-m", "sapphire_user.server"]
