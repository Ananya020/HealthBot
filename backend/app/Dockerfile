# -------- Base Image --------
FROM python:3.11-slim

# Set environment variables
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# -------- Install system dependencies --------
RUN apt-get update && \
    apt-get install -y build-essential ffmpeg libgl1 libglib2.0-0 tesseract-ocr poppler-utils && \
    rm -rf /var/lib/apt/lists/*

# -------- Create app directory --------
WORKDIR /app

# -------- Copy requirements --------
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# -------- Copy app code --------
COPY ./app ./app
COPY ./data ./data

# -------- Create TTS folder --------
RUN mkdir -p ./data/tts

# -------- Expose port --------
EXPOSE 8000

# -------- Start FastAPI --------
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
