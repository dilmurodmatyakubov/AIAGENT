# Use Python:3.12-slim as the base image
FROM python:3.12-slim

# Set /app as the working directory
WORKDIR /app

# Copy requirements.txt and install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app.py into the container
COPY app.py .

# Expose TCP port 5000
EXPOSE 5000

# Start the application using CMD ["python", "app.py"]
CMD ["python", "app.py"]
