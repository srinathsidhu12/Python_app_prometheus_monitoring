# Step 1: Use official Python image
FROM python:3.9-slim

# Step 2: Set working directory
WORKDIR /app

# Step 3: Copy project files
COPY app.py .

# Step 4: Install dependencies
RUN pip install flask prometheus_client

# Step 5: Expose application port
EXPOSE 5000

# Step 6: Start the application
CMD ["python", "app.py"]

