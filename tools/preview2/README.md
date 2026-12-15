# หน้าทดลอง 2 (preview2.html)

ฟีเจอร์ที่ทดลอง (15 ธ.ค. 2569) จากการเทียบกับแอป SRP ของอีกราย
1. ขอบแปลง: เดินรอบแปลงให้ GPS จับจุด · แสดงพื้นที่เป็น ไร่-งาน-ตร.ว. · ปุ่ม "ใช้ค่านี้" เติมช่องพื้นที่
2. ภาพที่กด "ถ่ายรูป" และ "เทียบมุมเดิม" ประทับเวลาและพิกัดบนภาพ (ภาพจากคลังคงเดิม)
3. ปุ่ม "แจ้งปัญหา" เลือกเรื่อง + เล่าสั้นๆ ส่งเข้า LINE OA พร้อมรุ่นแอป ชนิดมือถือ และข้อผิดพลาดล่าสุด

สร้างใหม่จาก index.html ล่าสุด:
    python3 tools/preview2/patch.py index.html preview2.html --preview

เมื่อจะย้ายเข้าแอปจริง (ไม่ใส่ --preview):
    python3 tools/preview2/patch.py index.html index.html
แล้วแก้ czVer + เพิ่มเลข CACHE ใน sw.js + รัน tools/build_field.py ตาม CLAUDE.md

preview2.html เก็บข้อมูลแยกจากแอปจริง (smudna.pv2 / IndexedDB smudna-pv2) และแยกจาก preview.html (โหมดสมุดหลายเล่ม)
