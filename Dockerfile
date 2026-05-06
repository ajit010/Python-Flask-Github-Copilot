FROM python:3.12-slim

# Set work directory
WORKDIR /app

# Install build dependencies if needed, then remove cache
RUN pip install --upgrade pip

# Copy dependency files first for better caching
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . /app

# Default Flask port
EXPOSE 5000

# Run the Flask app. Adjust APP_MODULE if your entrypoint differs.
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
CMD ["flask", "run"]