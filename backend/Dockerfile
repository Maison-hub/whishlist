FROM python:3.11-slim

WORKDIR /app

# Copy requirements first for better Docker layer caching
COPY requirements.txt .
RUN pip install --no-cache-dir --default-timeout=100 -i https://mirrors.aliyun.com/pypi/simple/ -r requirements.txt || \
    pip install --no-cache-dir --default-timeout=100 -r requirements.txt

# Copy app code
COPY . .

ENV PYTHONUNBUFFERED=1

EXPOSE 5000

# Run Flask app
CMD ["python", "app.py"]