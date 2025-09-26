# Use official Python image
FROM python:3.10-slim


# Prevent interactive prompts
ENV DEBIAN_FRONTEND=noninteractive


# Set working directory
WORKDIR /app


# Install system dependencies for librosa, opencv, etc.
RUN apt-get update && apt-get install -y \
ffmpeg \
libsndfile1 \
libgl1 \
&& rm -rf /var/lib/apt/lists/*


# Copy requirements and install
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt


# Copy app source
COPY . .


# Expose FastAPI port
EXPOSE 8000


# Run app with Uvicorn
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
