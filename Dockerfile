FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir flask pymysql cryptography
COPY src/ /app/
CMD ["python", "app.py"]