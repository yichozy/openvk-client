FROM python:3.12-slim

# Set the working directory
WORKDIR /app

# Install system dependencies required for openviking (AGFS) compilation
RUN apt-get update && apt-get install -y \
    build-essential \
    cmake \
    golang \
    && rm -rf /var/lib/apt/lists/*

# Copy the requirements file and install dependencies
COPY requirements.txt .

# Install dependencies needed by the application
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose the application port
EXPOSE 8000

# Command to run the application
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
