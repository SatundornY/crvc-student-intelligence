# Deploy CRVC Student Intelligence ฟรี (Demo)

## Stack ที่เลือก
- Render Free: โฮสต์ FastAPI และหน้าเว็บ
- Supabase Free: PostgreSQL (แนะนำใช้สำหรับทดสอบ/ทดลองเท่านั้น)
- GitHub: เก็บ source code เพื่อเชื่อม Deploy อัตโนมัติ

## ข้อจำกัดสำคัญ
- Render Free จะพัก Web Service หลังไม่มีทราฟฟิกประมาณ 15 นาที และการเปิดครั้งแรกหลังพักอาจใช้เวลาประมาณ 1 นาที
- Supabase Free อาจ pause โครงการเมื่อไม่มีการใช้งาน 1 สัปดาห์ และมีพื้นที่ฐานข้อมูล 500 MB
- บริการฟรีไม่ใช่ SLA สำหรับระบบสถานศึกษาที่ใช้งานจริง
- โค้ด MVP ชุดนี้ยังไม่มี Google OAuth callback ที่สมบูรณ์, AI provider จริง หรือการยืนยันตัวตน/กำหนดสิทธิ์ที่ปลอดภัย ห้ามใส่ข้อมูลส่วนบุคคลหรือข้อมูลนักศึกษาจริง

## ขั้นตอน
1. แตก ZIP และสร้าง GitHub repository ใหม่แบบ Private
2. อัปโหลดไฟล์และโฟลเดอร์ทั้งหมดใน ZIP ไปยัง repository (อย่าอัปโหลดไฟล์ `.env` หรือ secret)
3. สร้างโครงการ Supabase Free และคัดลอก PostgreSQL connection string จากหน้า Connect
4. ใน Render เลือก **New > Blueprint**, เชื่อม GitHub repository นี้ และเลือกไฟล์ `render.yaml`
5. เมื่อ Render ขอค่า `DATABASE_URL` ให้วาง connection string จาก Supabase โดยใช้ URI ที่รองรับ psycopg (ถ้า Supabase ให้ `postgresql://...` ใช้ได้)
6. กำหนด `GOOGLE_CLIENT_ID`, `GOOGLE_CLIENT_SECRET`, `GOOGLE_REDIRECT_URI` ภายหลังเมื่อพัฒนาระบบ OAuth เสร็จแล้ว
7. Deploy และตรวจ `https://<ชื่อบริการ>.onrender.com/api/health`

## Redirect URI
หลัง Render สร้าง URL ให้ใช้:
`https://<ชื่อบริการ>.onrender.com/auth/google/callback`

หมายเหตุ: endpoint OAuth callback ยังไม่ได้พัฒนาใน MVP นี้ การตั้งค่า URI เพียงอย่างเดียวไม่ได้ทำให้ Google Login ใช้งานได้

## คำสั่งรันในเครื่อง
จากโฟลเดอร์โปรเจกต์:
```bash
pip install -r backend/requirements.txt
uvicorn backend.app.main:app --reload
```
เปิด `http://127.0.0.1:8000` และ `http://127.0.0.1:8000/docs`
