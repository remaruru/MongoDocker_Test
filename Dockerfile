# Use official Python image
FROM python:3.9-slim

# Set working directory
WORKDIR /app

# Copy requirements and install
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY app/ .

# Copy the frontend so Flask can serve it!
COPY frontend/ ../frontend/

# Run the app using Gunicorn for better performance
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "main:app"]
