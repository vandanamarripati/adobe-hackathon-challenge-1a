FROM --platform=linux/amd64 python:3.9-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir PyMuPDF==1.22.3

CMD ["python3", "main.py"]

