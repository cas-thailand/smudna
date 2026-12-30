#!/usr/bin/env python3
"""สร้าง field.html (หน้าบันทึกภาคสนาม) จาก index.html

ต้องรันทุกครั้งหลังแก้ index.html แล้วก่อน commit:
    python3 tools/build_field.py

หลักการ
- ใช้เครื่องจดงานเดียวกับแอปเกษตรกร แต่ย้ายคีย์เก็บข้อมูลทั้งหมดจาก "smudna.*" เป็น "smudna.fd.*"
  ข้อมูลภาคสนามจึงไม่ปนกับสมุดของเกษตรกรที่ใช้แอปเองบนเครื่องเดียวกัน
- ข้ามหน้าเปิดแอปและคู่มือเริ่มใช้ของเกษตรกร
- แทรกโมดูลภาคสนาม (tools/field_module.js) ไว้ท้ายสคริปต์หลัก เพื่อใช้ฟังก์ชันของแอปได้
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
src = (ROOT / "index.html").read_text(encoding="utf-8")
mod = (ROOT / "tools" / "field_module.js").read_text(encoding="utf-8")
css = (ROOT / "tools" / "field.css").read_text(encoding="utf-8")


def sub1(s, a, b, count=1):
    n = s.count(a)
    if n < count:
        sys.exit(f"build_field: ไม่พบข้อความที่ต้องแทนที่ ({n}/{count}): {a[:80]}")
    return s.replace(a, b)


s = src
# 1) คีย์เก็บข้อมูลแยกจากแอปเกษตรกร
before = len(re.findall(r'"smudna\.', s))
s = re.sub(r'"smudna\.', '"smudna.fd.', s)
if before < 10 or 'xt="smudna.fd.v1"' not in s:
    sys.exit("build_field: แทนคีย์ smudna.* ไม่ครบ")

# 2) หัวหน้าเว็บ
s = sub1(s, '<meta name="apple-mobile-web-app-title" content="สมุดนาข้าว">',
         '<meta name="apple-mobile-web-app-title" content="นาข้าวภาคสนาม">')
s = sub1(s, '<link rel="manifest" href="manifest.webmanifest"><meta name="theme-color" content="#0E3F22">',
         '<link rel="manifest" href="field.webmanifest"><meta name="theme-color" content="#4A2F78">')
s = re.sub(r"<title>[^<]*</title>", "<title>สมุดนาข้าว · ภาคสนาม</title>", s, count=1)
# ข้ามหน้าเปิดแอปและคู่มือเกษตรกร + ใส่สไตล์ภาคสนาม
boot = ('<script>document.documentElement.classList.add("czsp-no","fd");'
        'try{["smudna.fd.ob","smudna.fd.co","smudna.fd.sp1","smudna.fd.tip.add"].forEach(function(k){localStorage.getItem(k)||localStorage.setItem(k,"1")})}catch(e){}</script>')
s = sub1(s, "</head>", f"<style id=\"fd-css\">{css}</style>\n{boot}\n</head>")

# 3) แทรกโมดูลภาคสนามท้ายสคริปต์หลัก (ก่อน } ปิดบล็อกของสคริปต์ที่มี xt)
i = s.find('xt="smudna.fd.v1"')
end = s.find("</script>", i)
if i < 0 or end < 0 or s[end - 1] != "}":
    sys.exit("build_field: หาท้ายสคริปต์หลักไม่เจอ")
s = s[: end - 1] + ";\n" + mod + "\n}" + s[end:]

(ROOT / "field.html").write_text(s, encoding="utf-8")
print(f"field.html {len(s.encode('utf-8')):,} bytes")
