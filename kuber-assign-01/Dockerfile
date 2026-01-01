FROM python:3.11-slim

# Install build dependencies for netifaces
RUN apt-get update && apt-get install -y \
    gcc \
    python3-dev \
    net-tools \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 5000

CMD ["python", "main.py"]
