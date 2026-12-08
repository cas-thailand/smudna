# smudna
สมุดนาข้าว - Climate Advisory Services

## การนับผู้ใช้ (GoatCounter)
แอปส่งข้อมูลการเปิดใช้ไปที่ https://smudna.goatcounter.com (โค้ดอยู่ใน `<head>` ของ index.html) เพื่อนับจำนวนผู้ใช้และจำนวนครั้งที่เข้า
- ไม่ใช้คุกกี้ ไม่ส่งชื่อ เบอร์โทร หรือข้อมูลนาที่บันทึก
- นับเฉพาะเมื่อเปิดจาก cas-thailand.github.io และไม่นับในหน้า LINE ก่อนเด้งไปเบราว์เซอร์
- รายการที่ส่ง: `/app-icon` (เปิดจากไอคอน), `/app-line` (มาจากลิงก์ LINE), `/app-web` (เบราว์เซอร์), event `app-ev-new-device` (ครั้งแรกของเครื่อง, คีย์ `smudna.gcdev`), `app-ev-pick-start|demo|restore` (ทางเลือกหน้าแรก)
- หน้าภาคสนาม (field.html) ใช้ชื่อเดียวกันแต่ขึ้นต้นด้วย `field-`
