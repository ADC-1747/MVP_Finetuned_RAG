FROM python:3.11-slim

WORKDIR /app

# Install system dependencies including CA certificates
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    git \
    ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Copy and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install hot reload dependency
RUN pip install --no-cache-dir watchfiles

# Copy the application code
COPY ./app ./app

# Run the FastAPI application with reload for development
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
