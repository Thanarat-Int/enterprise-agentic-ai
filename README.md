## 📸 Demo Screenshot

![Enterprise AI Helpdesk Agent UI](screenshot-ui.png)

Enterprise AI Helpdesk Agent (Agentic AI PoC)

🔹 Overview
EN:
Enterprise AI Helpdesk Agent is a proof-of-concept (PoC) demonstrating an Agentic AI system designed for enterprise environments.
The agent intelligently decides whether to retrieve internal knowledge (RAG) or invoke operational tools (incident handling), while enforcing governance and hallucination control.

TH:
โปรเจกต์นี้เป็น PoC ที่แสดงแนวคิด Agentic AI สำหรับองค์กร
Agent สามารถตัดสินใจเองว่าจะค้นข้อมูลจากเอกสารภายใน (RAG) หรือเรียกใช้เครื่องมือระบบ (เช่น incident) โดยเน้น ความปลอดภัยและไม่เดาข้อมูล

🔹 Key Features
EN:
Agentic routing (Tool vs Knowledge Base)
Retrieval-Augmented Generation (RAG) from internal documents
Deterministic behavior (no hallucination)
Governance & PDPA-aware responses
Simple production-like UI for demonstration

TH:
Agent ตัดสินใจเลือกเส้นทางคำตอบ (Tool หรือ Knowledge Base)
ใช้ RAG จากเอกสารภายในองค์กร
ไม่ hallucinate (ไม่เดาเมื่อไม่มีข้อมูล)
คำนึงถึง PDPA และ governance
มี UI สำหรับ demo ให้เห็นพฤติกรรม Agent ชัดเจน

🔹 Architecture (High-level)
EN:
User submits a question via UI
Agent analyzes intent
If system/incident-related → invoke tools
If policy/knowledge-related → retrieve from internal docs (RAG)
If information not found → return “Not found in internal knowledge base”

TH:
ผู้ใช้ถามผ่านหน้าเว็บ
Agent วิเคราะห์ intent
ถ้าเป็นเรื่องระบบ → เรียก tool
ถ้าเป็นเรื่องนโยบาย → ค้นจากเอกสาร (RAG)
ถ้าไม่มีข้อมูล → ตอบว่าไม่พบในระบบ

🔹 Knowledge Base
EN:
All answers are strictly based on documents in the docs/ directory.
If information is not present, the agent will explicitly refuse to answer to prevent hallucination.

TH:
คำตอบทั้งหมดอ้างอิงจากไฟล์ในโฟลเดอร์ docs/ เท่านั้น
ถ้าไม่มีข้อมูล Agent จะปฏิเสธการตอบเพื่อป้องกันการเดาข้อมูล

🔹 Tools (Mocked for PoC)
EN:
get_branch_status(branch_id) – check branch availability
create_incident(branch_id, severity) – create incident ticket

TH:
ตรวจสอบสถานะสาขา
สร้าง incident ticket (จำลอง)

🔹 Example Questions
EN:
What does PDPA say about logging?
Branch BKK-001 is down. What should I do?
What is the company policy about crypto trading?

TH:
PDPA ระบุเรื่องการเก็บ log อย่างไร
สาขา BKK-001 ระบบล่ม ต้องทำอย่างไร
นโยบายบริษัทเกี่ยวกับคริปโตคืออะไร

🔹 Why This Project
EN:
This project focuses on enterprise AI design principles rather than raw model performance:
Safety over creativity
Deterministic over stochastic behavior
Governance over free-form generation

TH:
โปรเจกต์นี้เน้นแนวคิด AI สำหรับองค์กรจริง
มากกว่าการโชว์ความฉลาดของโมเดลเพียงอย่างเดียว

🔹 Disclaimer
EN:
This is a proof-of-concept project intended for learning and portfolio demonstration.
Cloud deployment, fine-tuning (LoRA), and MCP integration are intentionally out of scope.

TH:
โปรเจกต์นี้เป็น PoC สำหรับการเรียนรู้และใช้เป็น portfolio
ไม่ได้ครอบคลุมการ deploy บน cloud หรือ fine-tuning จริง

🔹 Tech Stack
EN:
FastAPI
Python
Simple LLM abstraction
HTML / CSS (Static UI)

TH:
FastAPI
Python
LLM abstraction แบบง่าย
HTML / CSS

🔹 Demo
EN:
Run locally and open http://127.0.0.1:8000
Use the example questions to observe agent behavior.

TH:
รันโปรเจกต์และเปิด http://127.0.0.1:8000
ทดลองถามคำถามเพื่อดูการทำงานของ Agent
