# Sử dụng image Python chính thức
FROM python:3.10-slim

# Cài đặt các dependency hệ thống
RUN apt-get update && \
    apt-get install -y --no-install-recommends \
        gcc \
        libpq-dev \
        netcat-openbsd \
    && rm -rf /var/lib/apt/lists/*

# Tạo thư mục làm việc
WORKDIR /code

# Sao chép requirements vào container và cài đặt
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Sao chép toàn bộ project vào container
COPY . .

# Lệnh mặc định (sẽ override trong docker-compose)
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
