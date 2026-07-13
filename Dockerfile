FROM python:3.13-slim

WORKDIR /app

# Install required Linux packages
RUN apt-get update && apt-get install -y \
    iputils-ping \
    iproute2 \
    net-tools \
    procps \
    dnsutils \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN mkdir -p reports

CMD ["python", "main.py"]
