FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt ./
COPY 06-testing-agents/requirements.txt ./agents-requirements.txt
RUN pip install --no-cache-dir -r requirements.txt -r agents-requirements.txt

COPY . .

CMD ["pytest"]
