# Doclerfile
FROM python:3.10


WORKDIR /src

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./cert/YOURPUBLIC.pem . 

COPY . .

CMD ["python", "main.py"]
