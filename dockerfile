# Dockerfile
FROM python:3.10

# نصب ffmpeg
RUN apt-get update && apt-get install -y \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /src

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./cert/YOURPUBLIC.pem . 

COPY . .

CMD ["python", "main.py"]
