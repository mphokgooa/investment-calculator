FROM python:3.11-slim

WORKDIR /app
COPY investment.py .

ENTRYPOINT ["python", "investment.py"]
