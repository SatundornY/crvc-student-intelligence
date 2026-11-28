from dataclasses import dataclass
from typing import Any

@dataclass
class Agent:
    key: str
    name: str
    description: str
    keywords: tuple[str, ...]

AGENTS = [
    Agent("student_support", "Student Support Agent", "ตอบคำถามทั่วไปและแนะนำบริการนักศึกษา", ("นักศึกษา","นักเรียน","บริการ","ติดต่อ","กิจกรรม")),
    Agent("academic", "Academic Agent", "ช่วยค้นแนวทางด้านการเรียน ตารางเรียน และหลักสูตร", ("เรียน","วิชา","หลักสูตร","ตารางเรียน","คะแนน")),
    Agent("attendance", "Attendance Agent", "ช่วยวิเคราะห์แนวทางติดตามการเข้าเรียน", ("เข้าเรียน","ขาดเรียน","ลา","มาสาย","เช็กชื่อ")),
    Agent("guidance", "Guidance Agent", "แนะแนวการศึกษาและอาชีพ", ("แนะแนว","อาชีพ","ฝึกงาน","สถานประกอบการ","สมัครงาน")),
    Agent("document", "Document Agent", "ช่วยจัดทำร่างเอกสารและแบบฟอร์ม", ("เอกสาร","หนังสือ","คำร้อง","แบบฟอร์ม","รายงาน")),
    Agent("analytics", "Analytics Agent", "ช่วยวางกรอบวิเคราะห์ข้อมูลและรายงาน", ("วิเคราะห์","สถิติ","รายงาน","สรุป","dashboard")),
]

def route_message(message: str) -> Agent:
    text = message.lower()
    ranked = [(sum(1 for kw in a.keywords if kw.lower() in text), a) for a in AGENTS]
    score, agent = max(ranked, key=lambda x: x[0])
    return agent if score else AGENTS[0]

def respond(message: str, role: str = "student") -> dict[str, Any]:
    agent = route_message(message)
    # Safe MVP: no access to student records and no write actions without approval.
    answer = (
        f"ผมคือ {agent.name}\n\n"
        f"ขอบเขตงาน: {agent.description}\n\n"
        f"ได้รับคำขอ: “{message[:500]}”\n\n"
        "ขณะนี้เป็นโหมดต้นแบบ จึงยังไม่เชื่อมฐานข้อมูลนักศึกษาจริงหรือดำเนินการเปลี่ยนแปลงข้อมูล "
        "โปรดระบุข้อมูล/เอกสารที่ต้องการให้ช่วย หรือให้ผู้ดูแลเชื่อมแหล่งข้อมูลที่ได้รับอนุญาตก่อน"
    )
    return {"agent": agent.key, "agent_name": agent.name, "answer": answer, "requires_approval": True}
