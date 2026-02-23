FROM python:3.12-slim

WORKDIR /app

COPY simple_web_server.py /app/simple_web_server.py

RUN pip install --no-cache-dir flask

EXPOSE 80

CMD ["python", "simple_web_server.py"]
