# Task Management System

Quản lý công việc theo vai trò (Admin, Manager, Staff) sử dụng Django, DRF, Celery, Redis.

## 🚀 Các chức năng
- Đăng ký/Đăng nhập (JWT)
- CRUD Task có phân quyền
- Gửi email khi tạo/đổi trạng thái task
- Nhắc deadline tự động (Celery Beat)
- Thống kê task theo trạng thái
- Docker hóa toàn bộ hệ thống

## 🧱 Công nghệ
- Django, Django REST Framework
- PostgreSQL, Redis
- Celery, Celery Beat
- Docker, Docker Compose
- Pytest

## 🛠️ Cách chạy
```bash
docker compose up --build
