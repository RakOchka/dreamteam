FROM python:3.11-slim

WORKDIR /app

# Чтобы print() сразу попадал в логи пайплайна без буферизации
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

CMD ["python", "app.py"]
