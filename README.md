# 🐳 Docker Compose - Flask + Redis Hit Counter

## Use Case
ระบบ Web Application นับจำนวนผู้เข้าชม (Hit Counter)
ใช้ Flask เป็น Web Framework และ Redis เป็น In-memory Database

## Architecture
[User Browser] → [Flask Container :5000] → [Redis Container :6379]

## Services
| Service | Image | Port |
|---------|-------|------|
| web | Flask (custom build) | 5000 |
| redis | redis:7-alpine | 6379 (internal) |

## วิธีรัน

### 1. Clone project
git clone https://github.com/jibcnx/docker-compose-webapp

### 2. Start ทุก container
docker compose up -d

### 3. เปิดเว็บ
http://localhost:5000

### 4. Stop ทุก container
docker compose down
