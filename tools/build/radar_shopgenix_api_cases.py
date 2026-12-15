# -*- coding: utf-8 -*-
"""TAKRA Radar — ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (mcode) · ชีต API · Epic TKRD-931 (Story 932 · 933 · 934)

สั่ง 2026-12-14 บ่าย: "แยกเป็น 2 ชีต ui กับ api" (ไฟล์ takra-radar-shopgenix-mcode-ui-test-cases-table.html)
- ชีตนี้ = API: สิ่งที่เว็บ Radar ไม่ได้แสดงบนจอ
  · A คำขอ POST /api/v1/aff/clicks + คุกกี้ mcode (ดูด้วย DevTools ของ Chrome / ยิงเองด้วย curl) — เคสใหม่จากโค้ด
  · B ข้อมูลที่ Radar ส่งไป Shopgenix (pending · rejected · cancelled · เพดาน 7 ออเดอร์) = B.1–B.9 เดิมของชีต UI
  · C ค่าคอมจาก Realfactory ที่ Radar ส่งต่อไป Shopgenix (approved · paid) = C.1–C.3 เดิมของชีต UI
  ข้อความบนจอแอดมินของ B.9 / C.3 เดิมย้ายไปอยู่ชีต UI (TC-SG-B.1 · B.2)
- ชีตคู่ = UI (radar_shopgenix_cases.py · radarshopgenix) · ชีตหาบั๊ก radarshopgenixdeep (TC-SGX-*) ไม่แตะ
- โค้ดที่เทียบ: takra-radar origin/uat @ 5e613cd4 · คำขอ/คุกกี้จาก packages/shared/src/partner/partner-link.ts ·
  apps/api/src/modules/partner-link/* · referral.controller.ts (redeem ล้างคุกกี้) · json-body.guard.ts ·
  ข้อมูลที่ส่ง Shopgenix จาก docs/RUNBOOK-shopgenix.md
- Expected ยึด AC ใน TKRD-932/933/934 + คอมเมนต์ส่งต่องานของ dev ใน TKRD-931 (13 ธ.ค.) · รายละเอียดคำขอ (รหัส 200/400 · คุกกี้) ยึดโค้ด
- ไม่ทำ: ยิงตรงไป Shopgenix / Realfactory (ต้องใช้คีย์ลับ) · webhook ของ Realfactory ที่ลายเซ็นผิด (ของเดิม TKRD-418) ·
  แถวที่ Shopgenix ปฏิเสธ (409/400) · Shopgenix ล่ม · ดูฐานข้อมูล · prod
- 2026-12-15 ผู้ใช้สั่ง "แก้ชีตแล้วเริ่มทำฝั่ง Radar กลุ่ม B": QA ไม่มีสิทธิ์เข้าหลังบ้าน Shopgenix (dev) (dev.shopgenix.com พาไปเว็บหน้าบ้าน)
  และ Berm ตรวจจากตาราง shopgenix_conversion ใน DB ของ Radar UAT + คำตอบของ Shopgenix (คอมเมนต์ TKRD-931 13 ธ.ค.)
  → ขั้นดูผลของ B · C เปลี่ยนเป็น "ส่งรหัสสลิปให้ dev ตรวจ" (sg() ของโมดูลนี้ ไม่ใช้ของชีต UI)
- id = TC-SGAPI-<กลุ่ม>.<n> · uid ตรึงด้วย takra-radar-shopgenix-api-sources/uid_map.json (24501–)
build: python3 tools/build/build_hub_report.py radarshopgenixapi
"""
import json
from pathlib import Path

from radar_shopgenix_cases import APPROVE, C, REJECT, SIGNUP, admin_slip, buy, link, web

SRC = Path(__file__).resolve().parent / 'takra-radar-shopgenix-api-sources'

META = dict(
    out_rel='projects/takra-radar/2026/12/reports/takra-radar-shopgenix-mcode-api-test-cases-table.html',
    title='TAKRA Radar — ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (TKRD-931) · API',
    emoji='🔌', uid_start=24501,
    download='takra-radar-shopgenix-mcode-api-test-cases.html',
    back='https://wanlee-tankunnatam.github.io/qa-test-reports/?project=radar',
    sub=('เทส API ด้วยมือ · DevTools ของ Chrome + curl · เว็บ Takra Radar UAT ต่อกับระบบ Shopgenix (dev) และ Realfactory UAT · '
         '<a href="https://kitdi.atlassian.net/browse/TKRD-931" target="_blank">TKRD-931</a> '
         '(<a href="https://kitdi.atlassian.net/browse/TKRD-932" target="_blank">932</a> · '
         '<a href="https://kitdi.atlassian.net/browse/TKRD-933" target="_blank">933</a> · '
         '<a href="https://kitdi.atlassian.net/browse/TKRD-934" target="_blank">934</a>) · P0 + P1'),
    groups_label='',
    note=('🖥️ <b>ที่เทส:</b> Google Chrome บนคอมพิวเตอร์ + Terminal (curl) · เว็บ Takra Radar UAT <b>https://uat-radar.takra.ai</b> '
          '(ล็อกอิน Cloudflare Access ก่อน) · เว็บรุ่นวันที่ 13 ธ.ค. (ขึ้น UAT ผ่าน PR #748 · โค้ดที่เทียบ 5e613cd4) · '
          '🚫 <b>ห้ามเปิดหรือแจกลิงก์ /aff/… บนเว็บจริง (PROD)</b><br>'
          '🧩 <b>ชีตนี้ดูสิ่งที่เว็บ Radar ไม่แสดงบนจอ</b> — คำขอที่หน้าเว็บส่งไปเซิร์ฟเวอร์ และข้อมูลที่ Radar ส่งไป Shopgenix / ได้จาก Realfactory · '
          'สิ่งที่ขึ้นบนเว็บ Radar อยู่ใน<b>ชีต UI</b> (<a href="takra-radar-shopgenix-mcode-ui-test-cases-table.html">เปิดชีต UI</a>) · '
          'ลูกค้า C1 · C3 ใช้ร่วมกันได้ทั้ง 2 ชีต<br>'
          '🔍 <b>ดูคำขอด้วย DevTools:</b> กด F12 (Mac: ⌥⌘I) → แท็บ <b>Network</b> → ติ๊ก <b>Preserve log</b> (หน้าเปลี่ยนแล้วรายการไม่หาย) · '
          'คลิกรายการ <b>clicks</b> แล้วดูแท็บ <b>Payload</b> (สิ่งที่ส่ง) · <b>Response</b> (สิ่งที่ตอบ) · <b>Headers</b> (รหัสตอบกลับ และ set-cookie) · '
          'ดูคุกกี้ที่แท็บ <b>Application</b> → Cookies → https://uat-radar.takra.ai<br>'
          '⌨️ <b>ยิงเองด้วย curl:</b> คัดลอกค่าคุกกี้ <b>CF_Authorization</b> จากแท็บ Application แล้วใช้คำสั่งนี้ (เปลี่ยนแค่ข้อความหลัง -d ตามเคส):<br>'
          '<code>curl -i -X POST https://uat-radar.takra.ai/api/v1/aff/clicks -H "Content-Type: application/json" '
          '-H "Cookie: CF_Authorization=&lt;ค่าที่คัดลอก&gt;" -d \'{"mcode":"1144847"}\'</code> · '
          'บรรทัดแรกของผลคือรหัสตอบกลับ (เช่น HTTP/2 200) · ห้ามแปะค่า CF_Authorization ลงชีตหรือ Jira<br>'
          '🌐 <b>ดูผลฝั่ง Shopgenix ผ่าน dev:</b> <b>Shopgenix (dev)</b> = ระบบทดสอบของบริษัท Shopgenix ที่รับออเดอร์จาก Radar UAT — '
          'QA ไม่มีสิทธิ์เข้าหลังบ้านของเขา (dev.shopgenix.com พาไปเว็บหน้าบ้าน) · '
          '<b>ในกลุ่ม B · C ให้ทำฝั่ง Radar ให้ครบ จดรหัสสลิป แล้วส่งรหัสสลิปให้ dev (Berm) ตรวจ</b> dev ดูบันทึกการส่งของ Radar แล้วบอกกลับว่า '
          'ส่งไปหรือไม่ · เลขออเดอร์ PV… · สาย · สถานะ · ราคา · ค่าคอม · และ Shopgenix ตอบรับหรือไม่ — ข้อ Expected ที่ขึ้นต้น "ฝั่ง Shopgenix" ตัดสินจากคำตอบนี้ '
          '(รวมหลายเคสส่งทีเดียวได้) · '
          '<b>Realfactory UAT</b> = ระบบค่าคอม โปรเจกต์ takra-radar (สมาชิกของ Shopgenix คือ shopgenix-uat รหัส TKR-NSJDAEQTYS)<br>'
          '👥 <b>ตัวละคร:</b> <b>SG</b> = บัญชีของ Shopgenix บน Radar UAT (รหัสชวนเพื่อน <b>K1D86PWQ</b>) · '
          '<b>C1 · C2 · C3</b> = ลูกค้าใหม่ที่สมัครผ่านลิงก์สาย (ตั้งชื่อใหม่ทุกครั้ง แล้วจดไว้) · '
          '<b>O · C4 · C5</b> = ลูกค้าที่ไม่ได้ผูกสาย (มาจากชีต UI TC-SG-A.4 · A.5 · A.6) · '
          '<b>แอดมิน</b> = qa01 (ต้องไม่ใช่เจ้าของสลิปที่ตรวจ ไม่งั้นปุ่มอนุมัติ/ยกเลิกไม่ขึ้น)<br>'
          '🔢 <b>เลขสายที่ใช้ได้บน dev:</b> 1144847 · 6747406 · 4577331 · 5768639 · 4566264 · 5927028 · 1956850 · 4258039 · 4819382 · 4291745 '
          '(ใช้เลขอื่นนอกจากนี้ ฝั่ง Shopgenix จะหาเจ้าของสายไม่เจอ)<br>'
          '📖 <b>คำในชีต:</b> <b>สาย</b> = ทีมขายย่อยของ Shopgenix แต่ละสายมีเลข 7 หลักของตัวเอง · '
          '<b>ลิงก์สาย</b> = https://uat-radar.takra.ai/aff/&lt;เลขสาย&gt; · '
          '<b>ผูกสาย</b> = ลูกค้าที่สมัครผ่านลิงก์สาย ถูกจำไว้ถาวรว่ามาจากสายนั้น ออเดอร์ของเขาจะถูกแจ้งไป Shopgenix · '
          '<b>คุกกี้ mcode</b> = ตัวจำเลขสายที่เว็บเก็บไว้ในเบราว์เซอร์ตั้งแต่กดลิงก์จนสมัครเสร็จ · '
          '<b>ออเดอร์ฝั่ง Shopgenix</b> = รายการที่ Radar แจ้งไป มีเลขขึ้นต้น PV… · เลขอ้างอิงของออเดอร์ลงท้ายด้วย <b>รหัสสลิป</b> ที่แอดมินเห็นในหน้าตรวจสลิป (ใช้จับคู่) · '
          '<b>สถานะฝั่ง Shopgenix</b> = pending (ส่งสลิปแล้ว รอตรวจ) · approved (อนุมัติ มีค่าคอม) · rejected (สลิปไม่ผ่าน) · cancelled (ยกเลิกหลังอนุมัติ) · paid (โอนค่าคอมแล้ว) · '
          '<b>สลิปทดสอบ</b> = ไฟล์สลิปที่ทีมใช้เทส ไม่ต้องโอนเงินจริง<br>'
          '⏱️ <b>ลำดับ:</b> A ทำได้เลย · B → C ใช้ C1 ต่อกัน · '
          'C.2 (paid) ต้องรอค่าคอมปลดล็อก 7 วันหลังอนุมัติ แล้วให้แอดมิน Realfactory ยืนยันโอน — เริ่ม C.1 ให้เร็วที่สุด · '
          'B.8–B.9 ต้องซื้อแพ็กเกจราคาถูกสุด 8–9 ครั้งด้วยลูกค้าคนเดียว (ใช้ C3 ชุดเดียวกับชีต UI TC-SG-B.1)<br>'
          '⚠️ <b>รู้ไว้ก่อน:</b> ชื่อหน้าและป้ายสถานะฝั่ง Realfactory ยังไม่ได้เทียบกับจอจริง ถ้าไม่ตรง ให้จดคำที่เห็นจริงในช่อง Actual · '
          'ถ้า approved ไม่ขึ้นภายใน 10 นาที ให้ดูอีกครั้งหลัง 04:30 ของวันถัดไป (ระบบเช็คค่าคอมเองวันละครั้ง)<br>'
          '🚫 <b>ไม่อยู่ในชีตนี้:</b> ยิงคำขอตรงไป Shopgenix หรือ Realfactory (ต้องใช้คีย์ลับของระบบ) · ยอดคลิกของแต่ละสาย (ยังไม่มีที่ให้ดู) · '
          'กรณี Shopgenix ปฏิเสธออเดอร์หรือระบบ Shopgenix ล่ม · ค่าคอมถูกแก้หลังแจ้ง approved ไปแล้ว · เว็บจริง (PROD)<br>'
          '📎 <b>ที่มา:</b> Expected ยึด AC ใน TKRD-932 / 933 / 934 และคอมเมนต์ส่งต่องานของ dev ใน TKRD-931 (13 ธ.ค.) · '
          'รหัสตอบกลับและรายละเอียดคุกกี้ยึดโค้ด takra-radar'),
    footer='API (manual) · Takra Radar (takra-radar) UAT · Shopgenix (dev) · Realfactory UAT · TKRD-931 · คู่กับชีต UI',
)

KINDS = {
    'happy':    ('Happy Path', 'flow ปกติ'),
    'negative': ('Negative', 'ระบบต้องไม่ผูกสาย / ไม่แจ้ง Shopgenix / ปฏิเสธคำขอ'),
    'boundary': ('Boundary', 'ก่อนขอบ · ตรงขอบ · เกินขอบ'),
}

def sg(which='ที่จดไว้'):
    return f'ส่งรหัสสลิป{which.rstrip()} ให้ dev (Berm) ตรวจว่า Radar ส่งอะไรไป Shopgenix แล้วรอคำตอบ'


DEVTOOLS = 'เปิดหน้าต่างไม่ระบุตัวตนของ Chrome (Incognito) กด F12 ไปแท็บ Network ติ๊ก Preserve log'
CURL = 'ใช้คำสั่ง curl ที่หัวชีต'


def A_(id, title, prio, steps, expected, source, **kw):
    return C(id, title, prio, steps, expected, source, level='api', **kw)


# ── A · คำขอตอนกดลิงก์สาย (POST /api/v1/aff/clicks) และคุกกี้ mcode (TKRD-932) ──
A = [
    A_('TC-SGAPI-A.1', 'กดลิงก์สาย → เว็บส่งเลขสายไปเซิร์ฟเวอร์ 1 ครั้ง ได้ทางไปหน้าสมัครพร้อมรหัส K1D86PWQ และคุกกี้ mcode 30 วัน', 'P0',
       [DEVTOOLS + ' แล้วเข้าลิงก์สาย uat-radar.takra.ai/aff/1144847',
        'รอจนถึงหน้า "สมัครสมาชิก" แล้วพิมพ์ clicks ในช่องค้นหาของแท็บ Network',
        'คลิกรายการ clicks แล้วดูแท็บ Payload · Response · Headers'],
       ['มีรายการ clicks แค่ 1 รายการ วิธีส่งเป็น POST ไปที่ /api/v1/aff/clicks',
        'Payload เป็น {"mcode":"1144847"}',
        'รหัสตอบกลับเป็น 200 และ Response เป็น {"path":"/register?ref=K1D86PWQ"}',
        'ใน Headers ส่วนที่ตอบกลับมี set-cookie ชื่อ mcode ค่า 1144847 พร้อม Max-Age=2592000 (30 วัน) · Path=/api/v1/referral/redeem · HttpOnly · Secure · SameSite=Lax'],
       'ที่มา: TKRD-932 AC ข้อ 1 (นับคลิก · จำสายไว้ 30 วัน)',
       note='ถ้ามีรายการ clicks 2 รายการขึ้นไป (นับคลิกซ้ำ) หรือไม่มี set-cookie = FAIL'),
    A_('TC-SGAPI-A.2', 'เลขสายไม่ใช่ตัวเลข 7 หลัก → หน้าเว็บไม่ส่งคำขอ และยิงเองก็ได้ทางไปหน้าสมัครธรรมดา ไม่มีคุกกี้', 'P1',
       [DEVTOOLS + ' แล้วเข้า uat-radar.takra.ai/aff/123 แล้วดูรายการในแท็บ Network (พิมพ์ clicks ในช่องค้นหา)',
        'ทำซ้ำกับ /aff/12345678 และ /aff/abcdefg',
        CURL + ' 4 ครั้ง โดยเปลี่ยนข้อความหลัง -d เป็น {"mcode":"123"} · {"mcode":"12345678"} · {"mcode":"abcdefg"} · {"mcode":""}'],
       ['ทั้ง 3 ลิงก์ไม่มีรายการ clicks ใน Network และไปถึงหน้า "สมัครสมาชิก" ที่ไม่มีรหัสติดมา',
        'curl ทั้ง 4 ครั้งตอบ 200 และเนื้อหาเป็น {"path":"/register"} (ไม่มี ?ref=)',
        'ผล curl ทั้ง 4 ครั้งไม่มีบรรทัด set-cookie: mcode'],
       'ที่มา: TKRD-932 Exceptional ข้อ 1 · คอมเมนต์ dev 13 ธ.ค. เคส 8', kind='negative'),
    A_('TC-SGAPI-A.3', 'ส่งคำขอผิดรูปแบบ → เซิร์ฟเวอร์ปฏิเสธด้วยรหัส 400 และไม่ตั้งคุกกี้', 'P1',
       [CURL + ' โดยข้อความหลัง -d เป็นเลข 1 ซ้ำกัน 65 ตัว เช่น {"mcode":"111…1"} (65 ตัว)',
        CURL + ' อีก 2 ครั้ง ด้วย {"mcode":"1144847","x":1} (มีช่องเกินมา) และ {} (ไม่มี mcode)',
        CURL + ' อีกครั้งด้วย {"mcode":"1144847"} แต่เปลี่ยน Content-Type: application/json เป็น Content-Type: text/plain'],
       ['ทั้ง 4 ครั้งตอบ 400',
        'ไม่มีครั้งไหนมีบรรทัด set-cookie: mcode'],
       'ที่มา: คำขอรับได้เฉพาะ JSON ที่มีช่อง mcode ไม่เกิน 64 ตัว (โค้ด partner-link.ts · json-body.guard.ts)', kind='negative',
       note='เลขสายที่ยาวไม่เกิน 64 ตัวแต่ไม่ใช่ 7 หลัก ต้องตอบ 200 แบบ A.2 ไม่ใช่ 400 — ถ้าสลับกัน = FAIL'),
    A_('TC-SGAPI-A.4', 'ล็อกอินอยู่แล้วกดลิงก์สาย → เซิร์ฟเวอร์ตอบเหมือนเดิม แต่ไม่ตั้งคุกกี้ mcode', 'P1',
       [web('O') + ' กด F12 ไปแท็บ Network ติ๊ก Preserve log',
        'ในแท็บเดียวกันเข้าลิงก์สาย uat-radar.takra.ai/aff/1144847',
        'คลิกรายการ clicks ดูแท็บ Response · Headers แล้วไปแท็บ Application › Cookies ดูว่ามีคุกกี้ mcode ไหม'],
       ['รายการ clicks ตอบ 200 และ Response เป็น {"path":"/register?ref=K1D86PWQ"} (เหมือนตอนยังไม่ล็อกอิน)',
        'Headers ส่วนที่ตอบกลับไม่มี set-cookie ชื่อ mcode',
        'แท็บ Application ไม่มีคุกกี้ mcode',
        'จอพากลับไปหน้าแรกของบัญชี O ไม่ค้างที่หน้าสมัคร'],
       'ที่มา: TKRD-932 Exceptional ข้อ 2 (ลูกค้าเดิมไม่ถูกย้ายสาย)', kind='negative',
       pre=['บัญชี O ไม่ได้สมัครผ่าน SG มาก่อน']),
    A_('TC-SGAPI-A.5', 'สมัครจากลิงก์สาย → คุกกี้ mcode ไปกับคำขอใช้รหัสชวนเพื่อนเท่านั้น และถูกลบหลังสมัครเสร็จ', 'P1',
       [DEVTOOLS + ' แล้วเข้าลิงก์สาย uat-radar.takra.ai/aff/6747406 จนถึงหน้า "สมัครสมาชิก"',
        SIGNUP + ' ในชื่อ C2',
        'ในแท็บ Network คลิกรายการ redeem (ส่งไปที่ /api/v1/referral/redeem) ดู Headers ทั้งส่วนที่ส่งและส่วนที่ตอบ แล้วคลิกรายการอื่นที่เกิดตอนสมัครดู Headers ส่วนที่ส่ง',
        'ไปแท็บ Application › Cookies ดูว่ายังมีคุกกี้ mcode ไหม'],
       ['คำขอ redeem ส่งคุกกี้ mcode=6747406 ไปด้วย',
        'คำขออื่นที่ไม่ใช่ redeem ไม่มี mcode ในคุกกี้ที่ส่ง',
        'คำตอบของ redeem มี set-cookie ที่ลบ mcode (ค่าว่าง และวันหมดอายุเป็นวันในอดีต)',
        'แท็บ Application ไม่มีคุกกี้ mcode แล้ว'],
       'ที่มา: TKRD-932 AC ข้อ 2 (ผูกสายครั้งเดียวตอนสมัคร)',
       note='C2 ใช้ต่อใน B.6 · ผลการผูกสายดูที่ Shopgenix ใน B.6 (ออเดอร์ต้องเป็นของสาย 6747406)'),
]

# ── B · ข้อมูลที่ Radar ส่งไป Shopgenix เมื่อลูกค้าของสายส่งสลิป / ไม่อนุมัติ / ยกเลิกการอนุมัติ (TKRD-933) ──
B = [
    C('TC-SGAPI-B.1', 'ลูกค้าของสายกดสั่งซื้อแต่ยังไม่แนบสลิป → Shopgenix ยังไม่มีออเดอร์', 'P1',
      [web('C1', 'แพ็กเกจ') + ' เลือกแพ็กเกจราคาต่ำสุด แล้วกด "แนบสลิปภายหลัง"',
       'ดู "ประวัติการชำระเงิน" แล้วจดรหัสสลิปของรายการนี้',
       'รอ 5 นาที แล้ว' + sg()],
      ['ขึ้น "บันทึกคำสั่งซื้อแล้ว แนบสลิปได้ทุกเมื่อจากหน้าแพ็กเกจของฉัน" และรายการขึ้นสถานะ "รอแนบสลิป"',
       'ฝั่ง Shopgenix ยังไม่มีออเดอร์ของรหัสสลิปนี้ (ยังไม่ได้ส่งสลิปจึงยังไม่แจ้ง)'],
      'ที่มา: TKRD-933 AC ข้อ 1 · Out of scope "ออเดอร์ที่กดสั่งซื้อแล้วไม่ส่งสลิป"', kind='negative', level='e2e',
      pre=['C1 สมัครผ่านลิงก์สาย 1144847 แล้ว (ชีต UI TC-SG-A.2)']),
    C('TC-SGAPI-B.2', 'ลูกค้าของสายส่งสลิป → Shopgenix ได้ออเดอร์ pending ของสายนั้น ราคาตรงกับสลิป ไม่มีข้อมูลส่วนตัวลูกค้า', 'P0',
      [web('C1', 'แพ็กเกจ') + ' ที่รายการ "รอแนบสลิป" จาก B.1 กด "แนบสลิป" แล้วส่งสลิปทดสอบ',
       'รอ 2–5 นาที แล้ว' + sg() + ' (ขอให้บอกเลขสาย สถานะ ราคา และรายละเอียดของออเดอร์)'],
      ['เว็บ Radar ขึ้น "ได้รับสลิปของคุณแล้ว ทีมงานจะตรวจสอบและเปิดใช้งานบัญชีให้"',
       'ฝั่ง Shopgenix มีออเดอร์ใหม่ 1 รายการ เลขขึ้นต้น PV…',
       'ออเดอร์เป็นของสาย 1144847 และสถานะ pending',
       'ราคาเท่ากับยอดในสลิป (ไม่บวก VAT) เป็นบาทมีทศนิยม 2 ตำแหน่ง เช่น 1490.00',
       'รายละเอียดออเดอร์มีชื่อแพ็กเกจ ไม่มีชื่อ อีเมล หรือเบอร์ของลูกค้า'],
      'ที่มา: TKRD-933 AC ข้อ 2 · BA เคาะ 11 ธ.ค. (ส่ง pending ตอนส่งสลิป)', level='e2e',
      pre=['มีรายการ "รอแนบสลิป" ของ C1 จาก B.1'],
      note='จดเลข PV… ไว้ใช้ใน B.3'),
    C('TC-SGAPI-B.3', 'แอดมินไม่อนุมัติสลิปของลูกค้าสาย → ออเดอร์ที่ Shopgenix เปลี่ยนเป็น rejected', 'P0',
      [admin_slip('C1') + ' (สลิปจาก B.2)',
       REJECT,
       'รอ 2–5 นาที แล้ว' + sg(' (ของ B.2)')],
      ['เว็บ Radar ขึ้น "บันทึกการไม่อนุมัติแล้ว"',
       'ออเดอร์เดิมที่ Shopgenix เปลี่ยนเป็น rejected (เลข PV… เดิม ไม่มีออเดอร์ใหม่เพิ่ม)'],
      'ที่มา: TKRD-933 AC ข้อ 3 · คอมเมนต์ dev 13 ธ.ค. เคส 4', level='e2e',
      pre=['สลิปของ C1 จาก B.2 ยังรอตรวจ']),
    C('TC-SGAPI-B.4', 'ลูกค้าที่ถูกไม่อนุมัติสั่งใหม่พร้อมโค้ดส่วนลด → Shopgenix ได้ออเดอร์ใหม่ ราคาหลังหักส่วนลด', 'P1',
      [buy('C1', ' ใส่โค้ดส่วนลดในช่อง "โค้ดส่วนลด" กด "ใช้โค้ด" จดยอดหลังหักส่วนลด แล้ว'),
       'รอ 2–5 นาที แล้ว' + sg()],
      ['ฝั่ง Shopgenix มีออเดอร์ใหม่อีก 1 รายการ เลข PV… ไม่ซ้ำกับของ B.2 สถานะ pending',
       'ราคาของออเดอร์ใหม่เท่ากับยอดหลังหักส่วนลด ไม่ใช่ราคาเต็ม',
       'ออเดอร์ของ B.2 ยังเป็น rejected เหมือนเดิม'],
      'ที่มา: TKRD-933 Exceptional "ถูกปฏิเสธแล้วลูกค้าสั่งใหม่" · Included "price = ยอดหลังหักส่วนลด"', level='e2e',
      pre=['ทำ B.3 แล้ว', 'มีโค้ดส่วนลดที่ใช้ได้ 1 โค้ด (สร้างที่ "ผู้ดูแลระบบ" › "โปรโมชั่น" แท็บ "คูปอง")'],
      note='ใช้สลิปนี้ต่อใน C.1 (อนุมัติ → approved) — ยังไม่ต้องอนุมัติตอนนี้'),
    C('TC-SGAPI-B.5', 'อนุมัติแล้วกด "ยกเลิกการอนุมัติ" → ออเดอร์ที่ Shopgenix เปลี่ยนเป็น cancelled', 'P0',
      [buy('C1', ' แล้ว'),
       admin_slip('C1') + ' ' + APPROVE,
       'เปิดสลิปเดิมอีกครั้ง กด "ยกเลิกการอนุมัติ" ใส่ "เหตุผลที่ยกเลิก" แล้วกด "ยกเลิกการอนุมัติ"',
       'รอ 2–5 นาที แล้ว' + sg()],
      ['เว็บ Radar ขึ้น "ยกเลิกการอนุมัติและเรียกคืนสิทธิ์เรียบร้อยแล้ว"',
       'ออเดอร์ของสลิปนี้ที่ Shopgenix เป็น cancelled',
       'ไม่มีออเดอร์ใหม่ของรหัสสลิปนี้เพิ่ม (ยังเป็นเลข PV… เดียวกับตอน pending)'],
      'ที่มา: TKRD-933 AC ข้อ 3 · คอมเมนต์ dev 13 ธ.ค. เคส 5', level='e2e',
      note='ปุ่ม "ยกเลิกการอนุมัติ" อยู่ในหน้าต่างของสลิปที่อนุมัติแล้ว และไม่ขึ้นถ้าแอดมินเป็นเจ้าของสลิปเอง'),
    C('TC-SGAPI-B.6', 'ลูกค้าสองสายส่งสลิป → แต่ละออเดอร์ที่ Shopgenix อยู่ถูกสายของตัวเอง', 'P1',
      [buy('C2', ' แล้ว'),
       'รอ 2–5 นาที แล้ว' + sg()],
      ['ออเดอร์ของ C2 เป็นของสาย 6747406 ไม่ใช่ 1144847',
       'สถานะ pending และราคาเท่ากับยอดในสลิป'],
      'ที่มา: Epic TKRD-931 AC "พร้อม mcode ที่ถูกต้อง"', level='e2e',
      pre=['C2 สมัครผ่านลิงก์สาย 6747406 แล้ว (A.5)']),
    C('TC-SGAPI-B.7', 'ลูกค้าที่ไม่ได้ผูกสาย ส่งสลิปและถูกอนุมัติ → Shopgenix ไม่มีออเดอร์', 'P1',
      [buy('O', ' แล้ว') + ' แล้วทำแบบเดียวกันด้วยบัญชี C4 และ C5',
       admin_slip('O, C4 และ C5 (ทีละคน)') + ' ' + APPROVE,
       'รอ 5 นาที แล้ว' + sg('ของ O, C4 และ C5 ')],
      ['ฝั่ง Shopgenix ไม่มีออเดอร์ของทั้ง 3 รหัสสลิป',
       'เว็บ Radar อนุมัติได้ตามปกติ ขึ้น "อนุมัติสำเร็จ" ทุกใบ'],
      'ที่มา: TKRD-933 AC ข้อ 6 "ลูกค้าที่ไม่มี mcode → ไม่ส่ง" · TKRD-932 Exceptional ข้อ 2–3', kind='negative', level='e2e',
      pre=['O · C4 · C5 จากชีต UI TC-SG-A.4 · A.5 · A.6']),
    C('TC-SGAPI-B.8', 'ลูกค้าคนเดิมซื้อครบ 7 ใบ (ไม่นับใบที่ไม่อนุมัติ) → ใบที่ 7 ยังแจ้ง Shopgenix', 'P1',
      [link('4577331') + ' แล้ว' + SIGNUP + ' ในชื่อ C3',
       buy('C3', ' แล้ว') + ' แล้วให้แอดมินไม่อนุมัติใบแรกนี้',
       'ให้ C3 ซื้อแพ็กเกจราคาต่ำสุดอีก 7 ใบ แอดมินอนุมัติทีละใบ จดรหัสสลิปใบที่ 7',
       sg('ทั้ง 8 ใบของ C3 ') + ' (ขอให้บอกออเดอร์ทั้งหมดของสาย 4577331)'],
      ['ฝั่ง Shopgenix สาย 4577331 มี 8 ออเดอร์: ใบแรกเป็น rejected และอีก 7 ใบที่อนุมัติ',
       'มีออเดอร์ของรหัสสลิปใบที่ 7'],
      'ที่มา: TKRD-933 AC ข้อ 4 · Included "เพดานเครดิต ออเดอร์แรก + ต่ออายุ 6 รอบ · ไม่นับที่ถูกปฏิเสธ"',
      kind='boundary', level='e2e',
      note='ถ้าใบที่ไม่อนุมัติถูกนับ ใบที่อนุมัติใบที่ 7 จะไม่ไปถึง Shopgenix = FAIL · ใช้ C3 ร่วมกับชีต UI TC-SG-B.1'),
    C('TC-SGAPI-B.9', 'ลูกค้าคนเดิมซื้อใบที่ 8 → ไม่แจ้ง Shopgenix และยอดขายไประบบค่าคอมแบบไม่มีผู้ชวน', 'P1',
      [buy('C3', ' แล้ว') + ' (ใบที่ 8 ที่ไม่ถูกปฏิเสธ)',
       admin_slip('C3') + ' ' + APPROVE,
       'รอ 5 นาที แล้ว' + sg('ใบที่ 8 ของ C3 ') + ' (ขอให้บอกออเดอร์ทั้งหมดของสาย 4577331)',
       'เปิดระบบ Realfactory UAT (บัญชีแอดมิน) โปรเจกต์ takra-radar ไปหน้า "Orders" ค้นรหัสสลิปใบนี้'],
      ['ฝั่ง Shopgenix สาย 4577331 ยังมี 8 ออเดอร์เท่าเดิม ไม่มีออเดอร์ของใบที่ 8',
       'Realfactory มี order ของใบนี้ แต่ไม่มีผู้ชวน (ไม่ใช่ shopgenix-uat)'],
      'ที่มา: TKRD-933 AC ข้อ 5 · คอมเมนต์ dev 13 ธ.ค. เคส 10', kind='boundary', level='e2e',
      pre=['ทำ B.8 แล้ว (C3 มี 7 ใบที่อนุมัติ)'],
      note='ข้อความ "เกินสิทธิ์ค่าคอมของสาย Shopgenix" ในหน้าตรวจสลิปดูในชีต UI TC-SG-B.1'),
]

# ── C · ค่าคอมจาก Realfactory → Radar ส่งต่อไป Shopgenix เป็น approved / paid (TKRD-934) ──
C_ = [
    C('TC-SGAPI-C.1', 'อนุมัติสลิปของลูกค้าสาย → ออเดอร์ที่ Shopgenix เป็น approved พร้อมค่าคอมเท่าที่ Realfactory คิดให้ Shopgenix', 'P0',
      [admin_slip('C1') + ' (สลิปจาก B.4) แล้ว' + APPROVE,
       'เปิดระบบ Realfactory UAT ด้วยบัญชีสมาชิก shopgenix-uat ไปดูค่าคอมของ order นี้ (ค้นด้วยรหัสสลิป) จดยอด',
       'รอ 10 นาที แล้ว' + sg(' (ของ B.4)')],
      ['ออเดอร์เดิมที่ Shopgenix เปลี่ยนเป็น approved',
       'ค่าคอมที่ Shopgenix เท่ากับค่าคอมของ shopgenix-uat ใน Realfactory (ไม่รวมค่าคอมของคนอื่น เช่น อัปไลน์)',
       'ราคาของออเดอร์ยังเป็นยอดหลังหักส่วนลดเท่าเดิม'],
      'ที่มา: TKRD-934 AC ข้อ 1 · คอมเมนต์ dev 13 ธ.ค. เคส 2–3', level='e2e',
      pre=['สลิปของ C1 จาก B.4 ยังรอตรวจ'],
      note='ถ้าไม่ขึ้นภายใน 10 นาที ให้ดูอีกครั้งหลัง 04:30 ของวันถัดไป (ถ้ายังไม่ขึ้น = FAIL) · จดวันอนุมัติไว้สำหรับ C.2'),
    C('TC-SGAPI-C.2', 'Realfactory ยืนยันโอนค่าคอมให้ Shopgenix → ออเดอร์ที่ Shopgenix เป็น paid พร้อมวันที่จ่าย', 'P1',
      ['หลังค่าคอมของ C.1 ปลดล็อก (7 วันหลังอนุมัติ) เปิดระบบ Realfactory UAT ด้วยบัญชีสมาชิก shopgenix-uat แล้วขอถอนเงินให้ครอบยอดทั้งหมด',
       'ให้แอดมิน Realfactory ยืนยันการโอนของรายการถอนนี้',
       'รอ 10 นาที แล้ว' + sg(' (ของ C.1)')],
      ['ออเดอร์เปลี่ยนเป็น paid',
       'มีวันที่จ่ายเป็นวันที่แอดมิน Realfactory ยืนยันโอน',
       'ค่าคอมที่ paid เท่ากับยอดที่โอนจริง'],
      'ที่มา: TKRD-934 AC ข้อ 2 · คอมเมนต์ dev 13 ธ.ค. เคส 6', level='e2e',
      pre=['ทำ C.1 แล้วอย่างน้อย 7 วัน', 'มีคนช่วยยืนยันโอนที่ Realfactory (แอดมิน)'],
      note='ถอนเงินต้องครอบยอดทั้งหมดของ shopgenix-uat เพราะระบบตัดยอดก้อนเก่าสุดก่อน · ถ้ายังไม่มีคนช่วยยืนยันโอน ให้ข้ามไปก่อน'),
    C('TC-SGAPI-C.3', 'ยกเลิกการอนุมัติหลังจ่ายค่าคอมแล้ว → Radar ไม่แจ้งอะไรเพิ่ม ออเดอร์ที่ Shopgenix ยังเป็น paid', 'P1',
      [admin_slip('C1') + ' เปิดสลิปของ C.2 (ที่ Shopgenix เป็น paid แล้ว)',
       'กด "ยกเลิกการอนุมัติ" ใส่ "เหตุผลที่ยกเลิก" แล้วกด "ยกเลิกการอนุมัติ"',
       'รอ 10 นาที แล้ว' + sg('นี้')],
      ['ออเดอร์ที่ Shopgenix ยังเป็น paid ไม่เปลี่ยนเป็น cancelled',
       'ไม่มีออเดอร์ใหม่ของรหัสสลิปนี้เพิ่ม'],
      'ที่มา: TKRD-934 Exceptional "reversed / canceled" · คอมเมนต์ dev 13 ธ.ค. เคส 7', kind='negative', level='e2e',
      pre=['ทำ C.2 แล้ว (ออเดอร์เป็น paid)'],
      note='ทำพร้อมชีต UI TC-SG-B.2 (การ์ด "ค่าคอมต้องดูแล") ได้ในการกดครั้งเดียว · ถ้าออเดอร์เปลี่ยนเป็น cancelled = FAIL'),
]

EPICS = [dict(
    key='m-shopgenix-api', chip='🔌 Shopgenix API', emoji='🔌',
    title='ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (TKRD-931) · API',
    jira='https://kitdi.atlassian.net/browse/TKRD-931',
    feats=[
        dict(featkey='sgapi-click', title='A · คำขอตอนกดลิงก์สาย และคุกกี้ mcode (TKRD-932)', cases=A),
        dict(featkey='sgapi-status', title='B · ข้อมูลที่ส่งไป Shopgenix: pending / rejected / cancelled / เพดาน 7 ออเดอร์ (TKRD-933)', cases=B),
        dict(featkey='sgapi-commission', title='C · ค่าคอม approved / paid จาก Realfactory (TKRD-934)', cases=C_),
    ]),
]
META['groups_label'] = '3 กลุ่ม (A–C)'

_ALL = [c for e in EPICS for f in e['feats'] for c in f['cases']]
_ids = [c['id'] for c in _ALL]
assert len(_ids) == len(set(_ids)), f'duplicate ids: {sorted({i for i in _ids if _ids.count(i) > 1})}'
for _c in _ALL:
    assert _c['kind'] in KINDS and _c['prio'] in ('P0', 'P1'), (_c['id'], _c['kind'], _c['prio'])
    assert _c['steps'] and _c['expected'] and _c['src'], _c['id']

# uid ตรึง: id เดิมได้ uid เดิมเสมอ · id ใหม่ได้ uid ถัดจากตัวสูงสุด แล้วเขียน map กลับ
SRC.mkdir(exist_ok=True)
_map_p = SRC / 'uid_map.json'
UID_MAP = json.loads(_map_p.read_text(encoding='utf-8')) if _map_p.exists() else {}
_next = max(UID_MAP.values(), default=META['uid_start'] - 1) + 1
_new = [i for i in _ids if i not in UID_MAP]
for _i in _new:
    UID_MAP[_i] = _next
    _next += 1
if _new:
    _map_p.write_text(json.dumps(UID_MAP, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
