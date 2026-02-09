FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install uvicorn
RUN pip install "uvicorn[standard]"

# Copy the rest of the application
COPY . .

# Expose port (Hugging Face will set the PORT environment variable)
EXPOSE 8000

# Run the application with the new entry point
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]