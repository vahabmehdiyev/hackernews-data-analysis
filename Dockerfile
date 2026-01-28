# Use Python 3.11-slim as the base image to match your local environment
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Upgrade pip to ensure the latest package compatibility
RUN pip install --upgrade pip

# Copy and install dependencies first to leverage Docker caching
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application files
COPY . .

# Run the application
CMD ["python", "task.py"]