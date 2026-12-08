# สมุดนาข้าว — หมายเหตุสำหรับผู้แก้โค้ด

- `index.html` คือแอปของเกษตรกร
- `field.html` คือหน้าบันทึกภาคสนามของเจ้าหน้าที่ **สร้างอัตโนมัติจาก index.html ห้ามแก้ไฟล์นี้ตรง ๆ**
  - ส่วนของภาคสนามเองอยู่ที่ `tools/field_module.js` และ `tools/field.css`
  - **ทุกครั้งที่แก้ index.html หรือไฟล์ใน tools/ ให้รัน `python3 tools/build_field.py` ก่อน commit** และ commit field.html ไปด้วย
  - field.html ใช้คีย์เก็บข้อมูล `smudna.fd.*` แยกจากแอปเกษตรกร (`smudna.*`) และเก็บสมุดรายคนใน IndexedDB `smudna-field`
  - รหัสกลุ่ม/เกษตรกร/แปลง/รอบนา ตามเอกสารออกแบบเฟส 2 (DES-CAS-APP-001 หมวด 4)
- ออกรุ่นใหม่ทุกครั้ง: แก้ `czVer` ใน index.html เป็นเวลาไทยจริง (`TZ=Asia/Bangkok date +%H:%M`) และเพิ่มเลข `CACHE` ใน sw.js
