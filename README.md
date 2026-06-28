## Architecture

```
[Browser]
    │
    ├── Port 5000 ──▶ [Container 1: Flask]  ──▶ [Container 2: MySQL]
    │                   Web Application            Database
    │
    └── Port 8080 ──▶ [Container 3: Adminer]──▶ [Container 2: MySQL]
                        DB Web Manager             Database
```

---

## Services

| Container | Image | Port | หน้าที่ |
|-----------|-------|------|--------|
| `flask-guestbook` | Python 3.11 (custom build) | `5000` | Web Application รับ-แสดงข้อความ |
| `mysql-db` | mysql:8.0 | `3306` (internal) | เก็บข้อมูลข้อความทั้งหมด |
| `adminer-ui` | adminer | `8080` | Web UI สำหรับจัดการ Database |

---

## Project Structure

```
my-new-webapp/
├── docker-compose.yml   # กำหนด services, network, volume
├── Dockerfile           # build Flask image
├── app.py               # Flask application
├── requirements.txt     # Python dependencies
├── templates/
│   └── index.html       # หน้าเว็บ Guestbook
└── README.md
```

---

## Key Configurations

### Network
Containers ทั้งหมดอยู่ใน `app-network` (bridge) เดียวกัน ทำให้ Flask เรียก MySQL ผ่าน hostname `db` ได้โดยตรง โดยไม่ต้องใช้ IP Address

### Volume
ใช้ Named Volume `mysql-data` mount ไว้ที่ `/var/lib/mysql` ภายใน MySQL container เพื่อให้ข้อมูลไม่หายแม้ container จะถูก restart หรือลบ

### Environment Variables
ส่งค่า Database config จาก `docker-compose.yml` เข้าสู่ Flask ผ่าน Environment Variables เพื่อให้สามารถเปลี่ยนค่าได้โดยไม่ต้องแก้ไข source code

### depends_on + Retry Logic
Flask และ Adminer ตั้งค่า `depends_on: db` เพื่อรอให้ MySQL container start ก่อน และในโค้ด Flask มี retry loop 10 ครั้ง เพื่อรอให้ MySQL พร้อมรับ connection จริงๆ

---

## วิธีติดตั้งและใช้งาน

### Requirements
- Docker
- Docker Compose

### 1. Clone Repository
```bash
git clone https://https://github.com/jibcnc/Docker-Compose-Flask-MySQL-Adminer.git
cd my-new-webapp
```

### 2. Start ทุก Containers
```bash
docker compose up -d
```

### 3. ตรวจสอบสถานะ
```bash
docker compose ps
```

ผลลัพธ์ที่ควรเห็น:
```
NAME                STATUS    PORTS
adminer-ui          Up        0.0.0.0:8080->8080/tcp
flask-guestbook     Up        0.0.0.0:5000->5000/tcp
mysql-db            Up        3306/tcp
```

### 4. เปิดใช้งาน

| URL | การใช้งาน |
|-----|---------|
| http://localhost:5000 | Guestbook Web Application |
| http://localhost:8080 | Adminer — Database Manager |

### 5. Login Adminer (ดู Database)

| Field | Value |
|-------|-------|
| System | MySQL / MariaDB |
| Server | `db` |
| Username | `root` |
| Password | `secret` |
| Database | `guestbook` |

---

## การทำงาน (Flow)

```
1. User กรอกชื่อและข้อความ → กด Submit
2. Browser ส่ง HTTP POST → Flask (Port 5000)
3. Flask เชื่อมต่อ MySQL ผ่าน hostname "db"
4. MySQL บันทึกข้อมูลลงตาราง messages
5. Flask ดึงข้อมูลทั้งหมดจาก MySQL
6. แสดงผลบนหน้าเว็บ
```

---

## หยุดทำงานและลบข้อมูล

```bash
# หยุด containers (เก็บ data ไว้)
docker compose down

# หยุด + ลบ data ทั้งหมด
docker compose down -v
```

---
