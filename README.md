# CRVC Student Intelligence — MVP Starter

ระบบต้นแบบ Agentic AI สำหรับงานบริการนักศึกษาและข้อมูลนักเรียนของวิทยาลัยอาชีวศึกษาเชียงราย

## สิ่งที่มีในชุดนี้
- Web dashboard ภาษาไทย โทนสีเลือดหมู/ทอง
- FastAPI backend พร้อม API สำหรับสถานะระบบ, dashboard, สนทนากับ Agent และ audit log
- Agent Orchestrator พร้อม Agent 6 บทบาท (Student Support, Academic, Attendance, Guidance, Document, Analytics)
- RBAC เบื้องต้น: admin, teacher, student
- SQLite สำหรับเริ่มทดลอง และรองรับ PostgreSQL ผ่าน `DATABASE_URL`
- Google OAuth เป็นโครงเชื่อมต่อแบบ environment configuration (ต้องสร้าง OAuth Client ใน Google Cloud Console ก่อนใช้งานจริง)
- Audit log และการจำกัดคำสั่งเสี่ยง: รุ่น MVP ยังไม่สั่งแก้ไขข้อมูลจริงโดยอัตโนมัติ

## เริ่มใช้งาน (Windows)
1. ติดตั้ง Python 3.11+
2. เปิด Command Prompt ในโฟลเดอร์ `backend`
3. รัน `python -m venv .venv`
4. รัน `.venv\\Scripts\\activate`
5. รัน `pip install -r requirements.txt`
6. คัดลอก `.env.example` เป็น `.env` แล้วแก้ค่า `SECRET_KEY`
7. รัน `uvicorn app.main:app --reload`
8. เปิด http://127.0.0.1:8000

หน้าเว็บและ API docs อยู่ที่ `/` และ `/docs`

## PostgreSQL
ตั้ง `DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:5432/crvc_student_intelligence`
หากไม่กำหนด จะใช้ SQLite ในเครื่อง

## Google OAuth
ตั้งค่า `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REDIRECT_URI` ใน `.env`
จากนั้นสร้าง OAuth 2.0 Client ใน Google Cloud Console และกำหนด Authorized redirect URI ให้ตรงกับ `GOOGLE_REDIRECT_URI`
**ยังไม่สามารถล็อกอิน Google จริงได้จนกว่าจะใส่ credentials และตั้งค่า consent screen / authorized domain `cvc.ac.th`**

## ก่อนนำขึ้นใช้งานจริง
- เปลี่ยน `SECRET_KEY`, ตั้ง HTTPS และ secure cookies
- ตั้ง Google Workspace OAuth และตรวจสอบโดเมนฝั่ง server
- ใช้ PostgreSQL managed พร้อม backup/restore
- กำหนดนโยบาย PDPA, retention, consent และสิทธิ์เข้าถึงข้อมูลนักศึกษา
- ต่อ Google Sheets/Drive ด้วย service account หรือ OAuth scopes แบบ least privilege
- ต่อ LLM provider โดยเก็บ API key ฝั่ง server เท่านั้น
- ทดสอบ penetration/security, load และ permission matrix
- ข้อมูลตัวอย่างในระบบไม่ใช่ข้อมูลจริงของนักศึกษา

## โครงสร้าง
- `backend/app/main.py` — API
- `backend/app/agents.py` — orchestration และ agents
- `backend/app/db.py` — database + audit
- `frontend/index.html` — dashboard
- `docs/ARCHITECTURE.md` — สถาปัตยกรรม
