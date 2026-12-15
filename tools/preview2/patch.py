#!/usr/bin/env python3
"""ใส่ฟีเจอร์ 3 ข้อ (ขอบแปลง GPS / ประทับเวลา+พิกัด / แจ้งปัญหา) ลงไฟล์แอป
ใช้: patch.py <ไฟล์ต้นทาง index.html> <ไฟล์ปลายทาง> [--preview]"""
import sys, re

src, dst = sys.argv[1], sys.argv[2]
preview = '--preview' in sys.argv
s = open(src, encoding='utf-8').read()
here = __file__.rsplit('/', 1)[0]

def rep(old, new, count=1):
    global s
    n = s.count(old)
    if n != count:
        sys.exit(f'พบ {n} ครั้ง (ต้องการ {count}): {old[:90]!r}')
    s = s.replace(old, new)

# ---------- 1) ขอบแปลง: เดินรอบแปลงด้วย GPS + ไร่-งาน-วา + ปุ่มใช้ค่านี้ ----------
a = s.index('/* ---------- หน้าปักหมุด ---------- */')
b = s.index('/* ---------- เลือกดูภาพดาวเทียม ---------- */')
s = s[:a] + open(here + '/picker.js', encoding='utf-8').read() + s[b:]
# สรุปในฟอร์มแปลง: แสดงพื้นที่เป็น ไร่-งาน-วา
rep('${r?` · ขอบแปลงราว ${f1(r)} ไร่`:""}', '${r?` · ขอบแปลงราว ${rnwTxt(r)}`:""}')
rep('.czdot{width:18px;', '''.czme{width:20px;height:20px;border-radius:50%;background:#2F80ED;border:3px solid #fff;box-shadow:0 0 0 6px rgba(47,128,237,.25),0 1px 4px rgba(0,0,0,.5);margin:-10px 0 0 -10px}
.czmapw .sheet .czwalkb{width:100%;min-height:50px;margin-top:8px}
.czwalk{display:flex;flex-direction:column;gap:2px;font-size:15px;margin:-4px 0 10px;color:var(--ink)}
.czwalk .ok{color:var(--green);font-weight:700}.czwalk .wait{color:#B45309;font-weight:700}.czwalk b{color:var(--green)}
.czuse{display:block;width:100%;margin-top:8px;min-height:46px;border:2px solid var(--green);background:var(--soft);color:var(--green);border-radius:12px;font:inherit;font-weight:700;font-size:15px;cursor:pointer}
.czdot{width:18px;''')

# ---------- 2) ประทับเวลาและพิกัดบนภาพที่ถ่ายสด ----------
helpers = r'''function czGeoOnce(){return new Promise(res=>{if(!navigator.geolocation)return res(null);navigator.geolocation.getCurrentPosition(p=>res({la:+p.coords.latitude.toFixed(5),ln:+p.coords.longitude.toFixed(5),acc:Math.round(p.coords.accuracy||0)}),()=>res(null),{enableHighAccuracy:!0,timeout:1e4,maximumAge:6e4})})}
function czHM(){const n=new Date;return String(n.getHours()).padStart(2,"0")+":"+String(n.getMinutes()).padStart(2,"0")}
function czStampLive(sn,d,g){const L=p(sn,d);return[L[0],`ถ่าย ${ve(be())} ${czHM()} น. · ${g?`พิกัด ${g.la}, ${g.ln}`:"ไม่ได้พิกัด"} · สมุดนาข้าว CAS`]}
'''
rep('function p(t,e){const s=Ce(t),a=s&&e?ke(s,e):null;', helpers + 'function p(t,e){const s=Ce(t),a=s&&e?ke(s,e):null;')
# ปุ่ม "ถ่ายรูป" (input มี capture) → ประทับเวลา+พิกัด ; "เลือกจากคลังภาพ" คงเดิม
rep('return async function(t){if(!t||!t.length)return;z();const s=xe(),a=ae.e;',
    'return async function(t,cap){if(!t||!t.length)return;z();const s=xe(),a=ae.e;')
rep('try{await document.fonts.ready}catch(t){}for(const n of t)try{const t=await new Promise((t,e)=>{const s=new FileReader;',
    'try{await document.fonts.ready}catch(t){}const czG=cap&&ee.settings.stamp?await czGeoOnce():null,czT=cap?czHM():"";for(const n of t)try{const t=await new Promise((t,e)=>{const s=new FileReader;')
rep('i=await c(t,ee.settings.stamp?p(s,e):null),o="p"+_t();await r(o,i.full,i.t)&&(a.photos.push(o),ee.pmeta[o]={d:e})',
    'i=await c(t,ee.settings.stamp?(cap?czStampLive(s,e,czG):p(s,e)):null),o="p"+_t();await r(o,i.full,i.t)&&(a.photos.push(o),ee.pmeta[o]=Object.assign({d:e},cap?{tm:czT}:{},czG?{g:czG.la+", "+czG.ln,acc:czG.acc}:{}))')
rep('}([...a.files]),void(a.value="")', '}([...a.files],a.hasAttribute("capture")),void(a.value="")')
# กล้อง "เทียบมุมเดิม"
rep('const d2=String(a2.date||a2.dt||be()).slice(0,10),im=await c(du,ee.settings.stamp?p(sn,d2):null),id="p"+_t();await r(id,im.full,im.t)&&(a2.photos.push(id),ee.pmeta[id]={d:d2})',
    'const d2=String(a2.date||a2.dt||be()).slice(0,10),g2=ee.settings.stamp?await czGeoOnce():null,t2=czHM(),im=await c(du,ee.settings.stamp?czStampLive(sn,d2,g2):null),id="p"+_t();await r(id,im.full,im.t)&&(a2.photos.push(id),ee.pmeta[id]=Object.assign({d:d2,tm:t2},g2?{g:g2.la+", "+g2.ln,acc:g2.acc}:{}))')
rep('"ภาพจะประทับชื่อแปลง วันที่ และวันหลังปลูกไว้ที่ขอบล่าง"',
    '"ภาพจะประทับชื่อแปลง วันที่ และวันหลังปลูกไว้ที่ขอบล่าง ภาพที่กด ถ่ายรูป จะประทับเวลาและพิกัดด้วย ใช้เป็นหลักฐานได้"')

# ---------- 3) แจ้งปัญหาเร็ว ส่งเข้า LINE OA ----------
rep('<div class="czhelpgrid"><button type="button" class="btn ghost" data-czfbopen>ส่งความเห็น</button>',
    '<button type="button" class="btn alt block" data-czbug style="margin-bottom:8px">🛠 แจ้งปัญหา (แอปค้าง ปุ่มกดไม่ได้ ข้อมูลผิด)</button><div class="czhelpgrid"><button type="button" class="btn ghost" data-czfbopen>ส่งความเห็น</button>')
rep('<span class="czver">แอปรุ่น ${window.czVerShow||""}${czNcTag()}</span></p>',
    '<span class="czver">แอปรุ่น ${window.czVerShow||""}${czNcTag()}</span><br><button type="button" class="czbuglink" data-czbug>มีปัญหา? แจ้งเรา</button></p>')
bug = r'''<script>/* แจ้งปัญหาเร็ว: เลือกเรื่อง + บอกสั้นๆ แอปแนบรุ่น ชนิดมือถือ หน้าที่เปิดอยู่ และข้อผิดพลาดล่าสุด แล้วส่งเข้า LINE OA */
window.czErrLast="";window.addEventListener("error",ev=>{try{window.czErrLast=String(ev.message||"").slice(0,140)+(ev.lineno?" @"+ev.lineno:"")}catch(x){}});
window.addEventListener("unhandledrejection",ev=>{try{window.czErrLast=String(ev.reason&&ev.reason.message||ev.reason||"").slice(0,140)}catch(x){}});
const czBugQ=["แอปค้าง / ช้ามาก","กดปุ่มแล้วไม่มีอะไรเกิดขึ้น","ถ่ายรูปหรือแนบรูปไม่ได้","ตัวเลขหรือการคำนวณผิด","ข้อมูลหาย","หาเมนูไม่เจอ","แผนที่หรือ GPS ใช้ไม่ได้","อื่นๆ"];
let czBug={cat:"",msg:"",at:""};const czEsc=x=>String(x??"").replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[c]);
function czBugWhere(){const v=document.querySelector("#view h1,#view h2,#view h3"),h=(location.hash||"#home").slice(1).split("?")[0];return(v?v.textContent.trim().slice(0,40)+" ":"")+"("+(h||"home")+")"}
function czBugText(){let sa=!1;try{sa=matchMedia("(display-mode: standalone)").matches||!!navigator.standalone}catch(x){}
 const L=["🛠 แจ้งปัญหาแอปสมุดนาข้าว",`เรื่อง: ${czBug.cat||"-"}`,`เกิดที่หน้า: ${czBug.at||"-"}`,`เล่าสั้นๆ: ${czBug.msg.trim()||"-"}`,"",`รหัสเครื่อง ${czAid()} · ${czDev()} · แอปรุ่น ${window.czVerShow||"-"}`,`เปิดจาก ${sa?"ไอคอนหน้าจอ":/\bLine\//i.test(navigator.userAgent)?"ในแอป LINE":/FBAN|FBAV/i.test(navigator.userAgent)?"ในแอป Facebook":"เบราว์เซอร์"} · จอ ${innerWidth}×${innerHeight}`];
 window.czErrLast&&L.push(`ข้อผิดพลาดล่าสุด: ${window.czErrLast}`);return L.join("\n")}
function czBugOpen(keep){keep||(czBug={cat:"",msg:"",at:czBugWhere()});s(`<div class="row between" style="margin-bottom:6px"><h2>แจ้งปัญหา</h2><button class="btn ghost sm" data-act="close">ปิด</button></div><p class="small" style="margin:0 0 10px">เลือกเรื่องที่เจอ แล้วกดส่งเข้า LINE ของ CAS ทีมจะรีบแก้ให้ แอปแนบรุ่นแอปและชนิดมือถือไปด้วย ไม่มีชื่อหรือข้อมูลนา</p><p class="f" style="margin:0 0 6px"><b>เจอปัญหาอะไร</b></p><div class="chips" role="group">${czBugQ.map(o=>`<button type="button" class="chip${czBug.cat==o?" on":""}" aria-pressed="${czBug.cat==o}" data-czbugc="${czEsc(o)}">${czEsc(o)}</button>`).join("")}</div><label class="f" for="czbugmsg" style="margin-top:12px"><b>เล่าสั้นๆ</b> <span class="small muted">(ไม่บังคับ)</span></label><textarea class="t" id="czbugmsg" placeholder="เช่น กดบันทึกงานใส่ปุ๋ยแล้วหน้าจอค้าง" style="min-height:80px">${czEsc(czBug.msg)}</textarea>${czShareBox("czbugtxt",czBugText(),'data-czcopy="czbugtxt" data-czmsg="คัดลอกแล้ว ขอบคุณที่แจ้งครับ"')}<p class="hint">ถ้าถ่ายภาพหน้าจอตอนเจอปัญหาไว้ ส่งตามไปในแชตเดียวกันได้เลย ช่วยให้แก้ได้เร็วขึ้น</p>`,!0)}
function czBugSync(){const t=document.getElementById("czbugtxt");if(!t)return;const v=czBugText();t.value=v;const a=t.parentElement.querySelector('a[href^="https://line.me"]');a&&(a.href=czOA+"/?"+encodeURIComponent(v))}
document.addEventListener("click",ev=>{const t=ev.target;if(!t.closest)return;if(t.closest("[data-czbug]")){czBugOpen();return}const c=t.closest("[data-czbugc]");if(c){const v=c.dataset.czbugc,m=document.getElementById("czbugmsg");m&&(czBug.msg=m.value);czBug.cat=czBug.cat==v?"":v;const y=(document.getElementById("modalbox")||{}).scrollTop||0;czBugOpen(1);const mb=document.getElementById("modalbox");mb&&(mb.scrollTop=y)}});
document.addEventListener("input",ev=>{if(ev.target&&ev.target.id=="czbugmsg"){czBug.msg=ev.target.value;czBugSync()}});
</script>
<style>.czbuglink{background:none;border:0;padding:6px 4px;margin-top:2px;color:var(--green);font:inherit;font-weight:700;text-decoration:underline;cursor:pointer;min-height:40px}</style>
'''
rep('</body>', bug + '</body>')

# ---------- หน้าทดลอง: แยกข้อมูลจากแอปจริง ----------
if preview:
    rep('xt="smudna.v1"', 'xt="smudna.pv2"')
    rep('localStorage.getItem("smudna.v1")', 'localStorage.getItem("smudna.pv2")', 4)
    rep('LS.get("smudna.v1")', 'LS.get("smudna.pv2")')
    rep('indexedDB.open("smudna",1)', 'indexedDB.open("smudna-pv2",1)')
    rep('localStorage.getItem("smudna.ob")', 'localStorage.getItem("smudna.pv2.ob")')
    rep('localStorage.setItem("smudna.ob","1")', 'localStorage.setItem("smudna.pv2.ob","1")')
    import datetime, zoneinfo
    now = datetime.datetime.now(zoneinfo.ZoneInfo('Asia/Bangkok'))
    th = ['ม.ค.','ก.พ.','มี.ค.','เม.ย.','พ.ค.','มิ.ย.','ก.ค.','ส.ค.','ก.ย.','ต.ค.','พ.ย.','ธ.ค.'][now.month-1]
    s = re.sub(r'const czVer="[^"]*"', f'const czVer="ทดลอง 2 · {now.day} {th} {str(now.year+543)[2:]} · {now:%H:%M} น."', s, count=1)
    rep('<title>สมุดนาข้าว (ทดลองใช้) · CAS', '<title>สมุดนาข้าว (หน้าทดลอง 2) · CAS')
    banner = r'''<body><div id="czpv" style="position:relative;z-index:5;background:#6B21A8;color:#fff;font:600 14px/1.4 Sarabun,sans-serif;padding:8px 12px;display:flex;gap:8px;align-items:center;flex-wrap:wrap"><span style="flex:1 1 100%">หน้าทดลอง 2: เดินรอบแปลง · ภาพประทับเวลา+พิกัด · แจ้งปัญหา · ข้อมูลแยกจากแอปจริง</span><button type="button" class="pvb" data-czbug>ลองแจ้งปัญหา</button><button type="button" class="pvb" id="czpvcopy" style="background:transparent;color:#fff;border:1px solid #fff">ใช้ข้อมูลจริง</button></div><style>.pvb{background:#fff;color:#6B21A8;border:0;border-radius:8px;padding:6px 9px;font:700 13px Sarabun,sans-serif;text-decoration:none}</style><script>try{localStorage.setItem("smudna.pv2.ob","1")}catch(e){}</script><script>document.getElementById("czpvcopy").onclick=async function(){if(!confirm("คัดลอกข้อมูลจากแอปจริงมาไว้ในหน้าทดลอง? ข้อมูลในหน้าทดลองเดิมจะถูกแทนที่ (แอปจริงไม่เปลี่ยน)"))return;try{var v=localStorage.getItem("smudna.v1");if(!v){alert("ยังไม่มีข้อมูลในแอปจริงบนเบราว์เซอร์นี้");return}localStorage.setItem("smudna.pv2",v);var t=localStorage.getItem("smudna.v1.t");t&&localStorage.setItem("smudna.pv2.t",t);var op=function(n){return new Promise(function(ok,no){var r=indexedDB.open(n,1);r.onupgradeneeded=function(){var d=r.result;d.objectStoreNames.contains("t")||d.createObjectStore("t");d.objectStoreNames.contains("f")||d.createObjectStore("f")};r.onsuccess=function(){ok(r.result)};r.onerror=function(){no(r.error)}})};var a=await op("smudna"),b=await op("smudna-pv2");for(var st of["t","f"]){var all=await new Promise(function(ok){var q=a.transaction(st).objectStore(st),ks=q.getAllKeys(),vs=q.getAll();vs.onsuccess=function(){ok({k:ks.result,v:vs.result})}});await new Promise(function(ok){var tx=b.transaction(st,"readwrite"),o=tx.objectStore(st);all.k.forEach(function(k,i){o.put(all.v[i],k)});tx.oncomplete=ok;tx.onerror=ok})}alert("คัดลอกแล้ว");location.reload()}catch(e){alert("คัดลอกไม่สำเร็จ: "+e)}}</script>'''
    rep('<body>', banner)

open(dst, 'w', encoding='utf-8').write(s)
print('ok', dst, len(s))
