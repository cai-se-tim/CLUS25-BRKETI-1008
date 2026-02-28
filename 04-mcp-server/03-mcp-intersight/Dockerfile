FROM python:3.13-slim

WORKDIR /app

COPY server/ .
COPY secrets.env .env
RUN pip install --no-cache-dir -r requirements.txt

# This needs to match the value in the .env file
EXPOSE 60001

CMD ["python", "/app/mcp_intersight.py"]
