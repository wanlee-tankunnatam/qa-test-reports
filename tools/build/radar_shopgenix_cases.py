# -*- coding: utf-8 -*-
"""TAKRA Radar — ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (mcode) · ชีต UI · Epic TKRD-931 (Story 932 · 933 · 934)

สั่ง 2026-12-14: "สร้าง test case จาก TKRD-931" → 18 เคส (A–C) · บ่ายวันเดียวกันสั่ง "แยกเป็น 2 ชีต ui กับ api"
- ชีตนี้ = UI: ทำและดูผลบนเว็บ Radar อย่างเดียว ไม่ต้องมีสิทธิ์ Shopgenix / Realfactory
  · A ลิงก์สาย/ผูกสายตอนสมัคร (A.1–A.6 เดิม) · B หน้าตรวจสลิปของแอดมิน (ส่วนบนจอของ B.9 / C.3 เดิม)
- ชีตคู่ = API (radar_shopgenix_api_cases.py · radarshopgenixapi): การเรียก /api/v1/aff/clicks + ข้อมูลที่ส่งไป
  Shopgenix / รับจาก Realfactory (B.1–B.9 · C.1–C.3 เดิม ย้ายไปเป็น TC-SGAPI-*)
- ตอนแยกยังไม่มีผลเทสในชีต → ย้ายเคสได้ไม่เสียผล · uid ของ A คงเดิม
- ชีตหาบั๊ก radarshopgenixdeep (TC-SGX-*) เป็นของอีกชุด ไม่แตะ
- โค้ดที่เทียบ: takra-radar origin/uat @ 5e613cd4 (PR #747 → develop 49121e81 · PR #748 → uat)
- คำบนจอลอกจาก packages/shared/src/messages/th-auth.ts (partnerLink · register) · th-payment.ts · th-shell.ts (slipReview) ·
  th-admin-partner-delivery.ts · th-admin-users.ts (สรุปการชวนเพื่อน)
- id = TC-SG-<กลุ่ม>.<n> · uid ตรึงด้วย takra-radar-shopgenix-sources/uid_map.json (24301–)
build: python3 tools/build/build_hub_report.py radarshopgenix
"""
import json
from pathlib import Path

SRC = Path(__file__).resolve().parent / 'takra-radar-shopgenix-sources'

META = dict(
    out_rel='projects/takra-radar/2026/12/reports/takra-radar-shopgenix-mcode-ui-test-cases-table.html',
    title='TAKRA Radar — ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (TKRD-931) · UI',
    emoji='🤝', uid_start=24301,
    download='takra-radar-shopgenix-mcode-test-cases.html',
    back='https://wanlee-tankunnatam.github.io/qa-test-reports/?project=radar',
    sub=('เทส UI ด้วยมือ · Chrome บนคอมพิวเตอร์ · ดูผลบนเว็บ Takra Radar UAT อย่างเดียว · '
         '<a href="https://kitdi.atlassian.net/browse/TKRD-931" target="_blank">TKRD-931</a> '
         '(<a href="https://kitdi.atlassian.net/browse/TKRD-932" target="_blank">932</a> · '
         '<a href="https://kitdi.atlassian.net/browse/TKRD-933" target="_blank">933</a> · '
         '<a href="https://kitdi.atlassian.net/browse/TKRD-934" target="_blank">934</a>) · P0 + P1'),
    groups_label='',
    note=('🖥️ <b>ที่เทส:</b> Google Chrome บนคอมพิวเตอร์ · เว็บ Takra Radar UAT <b>https://uat-radar.takra.ai</b> '
          '(ล็อกอิน Cloudflare Access ก่อน ทั้งหน้าต่างปกติและหน้าต่างไม่ระบุตัวตน) · '
          'เว็บรุ่นวันที่ 13 ธ.ค. (ขึ้น UAT ผ่าน PR #748 · โค้ดที่เทียบ 5e613cd4) · '
          '🚫 <b>ห้ามเปิดหรือแจกลิงก์ /aff/… บนเว็บจริง (PROD)</b><br>'
          '🧩 <b>ชีตนี้ดูเฉพาะสิ่งที่ขึ้นบนเว็บ Radar</b> — ไม่ต้องมีสิทธิ์เข้า Shopgenix หรือ Realfactory · '
          'ส่วนที่ต้องดูว่า Radar ส่งอะไรไป Shopgenix / ได้อะไรจาก Realfactory อยู่ใน<b>ชีต API</b> '
          '(<a href="takra-radar-shopgenix-mcode-api-test-cases-table.html">เปิดชีต API</a>) · ลูกค้า C1 · C3 ใช้ร่วมกันได้ทั้ง 2 ชีต<br>'
          '👥 <b>ตัวละคร:</b> <b>SG</b> = บัญชีของ Shopgenix บน Radar UAT (รหัสชวนเพื่อน <b>K1D86PWQ</b>) · '
          '<b>C1 · C3</b> = ลูกค้าใหม่ที่สมัครผ่านลิงก์สาย (ตั้งชื่อใหม่ทุกครั้ง เช่น qa.sg.1214.c1 แล้วจดไว้) · '
          '<b>O</b> = ลูกค้าที่มีบัญชี Radar อยู่แล้ว · <b>F</b> = ลูกค้าธรรมดาที่มีลิงก์ชวนเพื่อนของตัวเอง · '
          '<b>แอดมิน</b> = qa01 (ต้องไม่ใช่เจ้าของสลิปที่ตรวจ ไม่งั้นปุ่มอนุมัติ/ยกเลิกไม่ขึ้น)<br>'
          '🔢 <b>เลขสายที่ใช้ได้บน dev:</b> 1144847 · 6747406 · 4577331 · 5768639 · 4566264 · 5927028 · 1956850 · 4258039 · 4819382 · 4291745<br>'
          '📖 <b>คำในชีต:</b> <b>สาย</b> = ทีมขายย่อยของ Shopgenix แต่ละสายมีเลข 7 หลักของตัวเอง · '
          '<b>ลิงก์สาย</b> = https://uat-radar.takra.ai/aff/&lt;เลขสาย&gt; · '
          '<b>ผูกสาย</b> = ลูกค้าที่สมัครผ่านลิงก์สาย ถูกจำไว้ถาวรว่ามาจากสายนั้น · '
          '<b>สลิปทดสอบ</b> = ไฟล์สลิปที่ทีมใช้เทส ไม่ต้องโอนเงินจริง<br>'
          '⏱️ <b>ลำดับ:</b> A ทำได้เลย · B.1 ต้องซื้อแพ็กเกจราคาถูกสุด 8 ครั้งด้วยลูกค้าคนเดียว · '
          'B.2 ต้องมีสลิปที่ค่าคอมจ่ายให้ Shopgenix แล้ว (รอ 7 วันหลังอนุมัติ · ทำในชีต API)<br>'
          '⚠️ <b>รู้ไว้ก่อน:</b> หน้าเว็บ Radar <b>ไม่บอก</b>ว่าลูกค้าผูกสายไหน และไม่บอกว่าส่งอะไรไป Shopgenix — ดูได้ในชีต API · '
          'ลูกค้าที่<b>พิมพ์รหัส K1D86PWQ เอง</b>โดยไม่กดลิงก์สาย จะไม่ผูกสาย (ตั้งใจ)<br>'
          '🚫 <b>ไม่อยู่ในชีตนี้:</b> ยอดคลิกของแต่ละสาย (ยังไม่มีหน้าให้ดู) · เว็บจริง (PROD)<br>'
          '📎 <b>ที่มา:</b> คำบนจอลอกจากโค้ด takra-radar (<code>packages/shared/src/messages</code>) · '
          'Expected ยึด AC ใน TKRD-932 / 933 / 934 และคอมเมนต์ส่งต่องานของ dev ใน TKRD-931 (13 ธ.ค.)'),
    footer='UI only (manual) · Takra Radar (takra-radar) UAT · TKRD-931 · คู่กับชีต API',
)

KINDS = {
    'happy':    ('Happy Path', 'flow ปกติ'),
    'negative': ('Negative', 'ระบบต้องไม่ผูกสาย / ไม่ทำตามปกติ'),
    'boundary': ('Boundary', 'ก่อนขอบ · ตรงขอบ · เกินขอบ'),
}


# ── ถ้อยคำที่ใช้ซ้ำทั้งชีต ──
def web(who, menu=None):
    return f'เปิดเว็บ Takra Radar (UAT) ใน Chrome แล้วเข้าสู่ระบบด้วยบัญชี{who}' + (f' ไปที่เมนู "{menu}"' if menu else '')


def link(mcode):
    return (f'เปิดหน้าต่างไม่ระบุตัวตนของ Chrome (Incognito) แล้วเข้าลิงก์สาย uat-radar.takra.ai/aff/{mcode}')


SIGNUP = 'กรอก "ชื่อผู้ใช้" (ชื่อใหม่) "อีเมล" "รหัสผ่าน" "ยืนยันรหัสผ่าน" ให้ครบ แล้วกด "สมัครสมาชิก"'


def buy(who, extra=''):
    return (web(who, 'แพ็กเกจ') + ' เลือกแพ็กเกจราคาต่ำสุด' + extra +
            ' แนบสลิปทดสอบที่ "2. แนบสลิปการโอน" แล้วส่งสลิป · จดรหัสสลิปจาก "ประวัติการชำระเงิน"')


def admin_slip(who):
    return (web('แอดมิน') + f' ไปที่ "ผู้ดูแลระบบ" › "แจ้งชำระเงิน" พิมพ์ชื่อผู้ใช้ของ {who} ในช่องค้นหา '
            'แล้วกด "ตรวจสลิป" ที่สลิปล่าสุด')


APPROVE = 'กด "อนุมัติ · เปิดสิทธิ์ … วัน" แล้วกด "ยืนยันอนุมัติ"'
REJECT = 'กด "ไม่อนุมัติ" เลือกเหตุผล แล้วกด "ไม่อนุมัติสลิปนี้" › "ยืนยันไม่อนุมัติ"'


def sg(what='หาออเดอร์ที่เลขอ้างอิงลงท้ายด้วยรหัสสลิปที่จดไว้'):
    return f'เปิดระบบ Shopgenix (dev) ไปหน้ารายการออเดอร์ที่ Takra ส่งมา {what}'


def referrers():
    return (web('แอดมิน') + ' ไปที่ "ผู้ดูแลระบบ" › "ชวนเพื่อน" พิมพ์ K1D86PWQ ในช่อง "ค้นหาชื่อ อีเมล หรือรหัสแนะนำ" '
            'แล้วกดแถวของ SG เพื่อเปิดรายชื่อ "เพื่อนที่ถูกแนะนำโดย"')


def C(id, title, prio, steps, expected, source, kind='happy', pre=(), data=(), note=None, level='ui'):
    return dict(id=id, title=title, prio=prio, kind=kind, level=level, ui=True, pre=list(pre), steps=list(steps),
                data=list(data), expected=list(expected), src=source, note=note)


# ── A · ลิงก์สาย และการผูกสายตอนสมัคร (TKRD-932) ──
A = [
    C('TC-SG-A.1', 'กดลิงก์สายตอนยังไม่มีบัญชี → ไปหน้าสมัครที่มีรหัสของ Shopgenix ติดมาให้', 'P0',
      [link('1144847'),
       'ดูข้อความที่ขึ้นก่อนเปลี่ยนหน้า แล้วดูหน้าที่ไปถึง',
       'ดูช่องรหัสชวนเพื่อนในฟอร์ม แล้วลองคลิกพิมพ์แก้ในช่องนั้น'],
      ['ระหว่างรอขึ้นข้อความ "กำลังพาไปหน้าสมัครสมาชิก…" แล้วเปลี่ยนไปหน้า "สมัครสมาชิก" เอง (ไม่ค้างที่ข้อความนี้)',
       'ในฟอร์มมีช่อง "รหัสชวนเพื่อนที่ติดมากับลิงก์" ใส่ K1D86PWQ ไว้แล้ว',
       'ใต้ช่องมีข้อความ "ระบบจะบันทึกให้อัตโนมัติหลังสมัครเสร็จ ไม่ต้องกรอกเอง" และพิมพ์แก้รหัสในช่องนั้นไม่ได้'],
      'ที่มา: TKRD-932 AC ข้อ 1 · คอมเมนต์ dev 13 ธ.ค. เคส 1',
      note='ถ้าไปหน้าสมัครแต่ไม่มีช่องรหัส K1D86PWQ = FAIL (ค่ารหัสของ Shopgenix บน UAT อาจยังไม่ได้ตั้ง)'),
    C('TC-SG-A.2', 'สมัครจากลิงก์สาย → ลูกค้าใหม่ไปอยู่ในรายชื่อเพื่อนของ SG', 'P0',
      [link('1144847') + ' แล้ว' + SIGNUP + ' ในชื่อ C1',
       referrers(),
       'ดูรายชื่อเพื่อนในหน้าต่างที่เปิดขึ้น'],
      ['สมัครสำเร็จ และเข้าใช้งานบัญชี C1 ได้',
       'รายชื่อ "เพื่อนที่ถูกแนะนำโดย" SG มี C1 อยู่บนสุด พร้อมวันที่สมัครวันนี้ และขึ้น "ยังไม่จ่าย"'],
      'ที่มา: TKRD-932 AC ข้อ 2 · Epic TKRD-931 "ผู้ชวนเป็นความสัมพันธ์ถาวรตอนสมัคร"',
      pre=['ทำ A.1 แล้วยังอยู่ในหน้าสมัครหน้าเดิม'],
      note='การผูกเลขสาย 1144847 ดูจากหน้าจอ Radar ไม่ได้ — ไปยืนยันในชีต API TC-SGAPI-B.2 (ออเดอร์ฝั่ง Shopgenix ต้องเป็นสาย 1144847) · จดชื่อ C1 ไว้ใช้ต่อในชีต API และ B.2'),
    C('TC-SG-A.3', 'ลิงก์ที่เลขสายไม่ใช่ตัวเลข 7 หลัก → ไปหน้าสมัครธรรมดา และสมัครแล้วไม่ถูกนับเป็นของ SG', 'P1',
      [link('123') + ' ดูหน้าที่ไปถึง',
       'ทำซ้ำกับ uat-radar.takra.ai/aff/12345678 และ uat-radar.takra.ai/aff/abcdefg',
       'จากลิงก์ /aff/123 ' + SIGNUP + ' ในชื่อใหม่ (X1)',
       referrers()],
      ['ทั้ง 3 ลิงก์ไปถึงหน้า "สมัครสมาชิก" ได้ ไม่ค้างหรือขึ้นหน้าผิดพลาด',
       'หน้าสมัครไม่มีช่อง "รหัสชวนเพื่อนที่ติดมากับลิงก์" (มีแค่ "มีรหัสแนะนำ?" ที่พับไว้)',
       'รายชื่อเพื่อนของ SG ไม่มี X1'],
      'ที่มา: TKRD-932 Exceptional ข้อ 1 · คอมเมนต์ dev 13 ธ.ค. เคส 8', kind='negative',
      note='AC เขียนว่า "ยัง redirect ตามปกติ" — โค้ดพาไปหน้าสมัครแบบไม่มีรหัส ถ้าบนจอมีรหัส K1D86PWQ ติดมา ให้จดไว้ใน Actual'),
    C('TC-SG-A.4', 'ลูกค้าที่ล็อกอินอยู่กดลิงก์สาย → ไม่ไปหน้าสมัคร และไม่ถูกย้ายไปเป็นของ SG', 'P1',
      [web('O') + ' แล้วในแท็บเดียวกันเข้าลิงก์สาย uat-radar.takra.ai/aff/1144847',
       'ดูหน้าที่ไปถึง',
       referrers()],
      ['ไม่เปิดหน้า "สมัครสมาชิก" — พากลับไปหน้าแรกของบัญชี O ที่ล็อกอินอยู่',
       'รายชื่อเพื่อนของ SG ไม่มี O'],
      'ที่มา: TKRD-932 Exceptional ข้อ 2 · คอมเมนต์ dev 13 ธ.ค. เคส 9', kind='negative',
      pre=['บัญชี O ไม่ได้สมัครผ่าน SG มาก่อน'],
      note='ใช้ O ต่อในชีต API TC-SGAPI-B.7 (ออเดอร์ของ O ต้องไม่ถูกแจ้งไป Shopgenix)'),
    C('TC-SG-A.5', 'กดลิงก์สายแล้วเปลี่ยนไปสมัครด้วยลิงก์ชวนของคนอื่น → ผู้ชวนเป็นคนนั้น ไม่ผูกสาย', 'P1',
      [web('F', 'ตั้งค่า') + ' หาหัวข้อ "แนะนำเพื่อน" แล้วคัดลอกลิงก์ชวนเพื่อนของ F',
       link('1144847') + ' ไปจนถึงหน้าสมัคร',
       'ในหน้าต่างเดิม วางลิงก์ชวนของ F แล้ว' + SIGNUP + ' ในชื่อใหม่ (C4)',
       referrers()],
      ['หน้าสมัครจากลิงก์ของ F มีช่อง "รหัสชวนเพื่อนที่ติดมากับลิงก์" เป็นรหัสของ F ไม่ใช่ K1D86PWQ',
       'รายชื่อเพื่อนของ SG ไม่มี C4'],
      'ที่มา: TKRD-932 Exceptional ข้อ 3 · คอมเมนต์ dev 13 ธ.ค. เคส 9', kind='negative',
      note='ใช้ C4 ต่อในชีต API TC-SGAPI-B.7 (ออเดอร์ของ C4 ต้องไม่ถูกแจ้งไป Shopgenix)'),
    C('TC-SG-A.6', 'สมัครโดยพิมพ์รหัส K1D86PWQ เองโดยไม่กดลิงก์สาย → เป็นเพื่อนของ SG แต่ไม่ผูกสาย', 'P1',
      ['เปิดหน้าต่างไม่ระบุตัวตนของ Chrome แล้วเข้า uat-radar.takra.ai/register ตรงๆ',
       'กด "มีรหัสแนะนำ?" แล้วพิมพ์ K1D86PWQ ในช่อง "รหัสแนะนำจากเพื่อน" แล้ว' + SIGNUP + ' ในชื่อใหม่ (C5)',
       referrers()],
      ['สมัครสำเร็จ',
       'รายชื่อเพื่อนของ SG มี C5 (ยอดขายของ C5 ยังเข้า Shopgenix ที่ระบบค่าคอม)'],
      'ที่มา: คอมเมนต์ dev 13 ธ.ค. "ที่ QA ควรรู้" ข้อ 3 · TKRD-932 Exceptional ข้อ 4', kind='negative',
      note='ใช้ C5 ต่อในชีต API TC-SGAPI-B.7 — ออเดอร์ของ C5 ต้องไม่ถูกแจ้งไป Shopgenix เพราะไม่รู้ว่ามาจากสายไหน'),
]

# ── B · หน้าตรวจสลิปของแอดมิน: ข้อความที่ขึ้นเพราะ Shopgenix (TKRD-933 · 934) ──
B = [
    C('TC-SG-B.1', 'ลูกค้าของสายซื้อใบที่ 8 → หน้าตรวจสลิปบอกว่าเกินสิทธิ์ค่าคอมของสาย Shopgenix', 'P1',
      [link('4577331') + ' แล้ว' + SIGNUP + ' ในชื่อ C3',
       buy('C3', ' แล้ว') + ' แล้วให้แอดมินอนุมัติ · ทำซ้ำจนมีสลิปที่อนุมัติแล้ว 7 ใบ',
       admin_slip('C3') + ' เปิดใบที่ 7 ดูส่วน "ค่าคอมชวนเพื่อน" ตรงบรรทัด "ยอดขาย"',
       buy('C3', ' แล้ว') + ' (ใบที่ 8) · ' + admin_slip('C3') + ' ' + APPROVE +
       ' รอ 1–2 นาที แล้วเปิดสลิปใบที่ 8 อีกครั้ง ดูส่วน "ค่าคอมชวนเพื่อน" ตรงบรรทัด "ยอดขาย"'],
      ['ใบที่ 7: "ยอดขาย" ขึ้น "ส่งแล้ว พร้อมรหัสผู้ชวน"',
       'ใบที่ 8: "ยอดขาย" ขึ้น "ส่งแล้ว ไม่มีผู้ชวน — เกินสิทธิ์ค่าคอมของสาย Shopgenix (7 คำสั่งซื้อ)"'],
      'ที่มา: TKRD-933 AC ข้อ 4–5 · Included "เพดานเครดิต ออเดอร์แรก + ต่ออายุ 6 รอบ"',
      kind='boundary',
      note='ลูกค้า C3 ชุดเดียวกับชีต API (TC-SGAPI-B.8–B.9) — ทำพร้อมกันได้ ไม่ต้องซื้อซ้ำ · ถ้าใบที่ 8 ขึ้น "ส่งแล้ว พร้อมรหัสผู้ชวน" = FAIL'),
    C('TC-SG-B.2', 'ยกเลิกการอนุมัติสลิปที่ Shopgenix จ่ายค่าคอมไปแล้ว → การ์ด "ค่าคอมต้องดูแล" เพิ่ม และมีป้ายบอกให้แจ้ง Shopgenix เอง', 'P1',
      [admin_slip('C1') + ' (สลิปที่ค่าคอมจ่ายไปแล้ว) แล้วดูตัวเลขบนการ์ด "ค่าคอมต้องดูแล" ด้านบนของหน้า จดไว้',
       'กด "ยกเลิกการอนุมัติ" ใส่ "เหตุผลที่ยกเลิก" แล้วกด "ยกเลิกการอนุมัติ"',
       'รอ 10 นาที แล้วรีเฟรชหน้า "แจ้งชำระเงิน" ดูการ์ด "ค่าคอมต้องดูแล" อีกครั้ง',
       'กดการ์ด "ค่าคอมต้องดูแล" แล้วเอาเมาส์ชี้ป้าย "ค่าคอมต้องดูแล" ในแถวของสลิปนี้'],
      ['ขึ้น "ยกเลิกการอนุมัติและเรียกคืนสิทธิ์เรียบร้อยแล้ว"',
       'ตัวเลขบนการ์ด "ค่าคอมต้องดูแล" เพิ่มขึ้น 1 จากที่จดไว้',
       'หลังกดการ์ด ตารางเหลือเฉพาะสลิปที่ต้องดูแล และมีสลิปนี้อยู่',
       'ชี้ป้ายแล้วขึ้น "Shopgenix: คืนเงินหลังส่ง paid แล้ว ต้องแจ้ง Shopgenix เอง — ดูวิธีแก้ใน RUNBOOK-shopgenix"'],
      'ที่มา: TKRD-934 Exceptional "reversed / canceled" · คอมเมนต์ dev 13 ธ.ค. เคส 7', kind='negative',
      pre=['มีสลิปของ C1 ที่ค่าคอมจ่ายให้ Shopgenix แล้ว (ทำในชีต API TC-SGAPI-C.2 · ต้องรอ 7 วันหลังอนุมัติ)'],
      note='ผลฝั่ง Shopgenix ของเคสนี้ (ออเดอร์ต้องยังเป็น paid) ดูในชีต API TC-SGAPI-C.3 — ทำพร้อมกันได้'),
]

EPICS = [dict(
    key='m-shopgenix', chip='🤝 Shopgenix ลิงก์สาย', emoji='🤝',
    title='ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (TKRD-931) · UI',
    jira='https://kitdi.atlassian.net/browse/TKRD-931',
    feats=[
        dict(featkey='sg-link', title='A · ลิงก์สาย และการผูกสายตอนสมัคร (TKRD-932)', cases=A),
        dict(featkey='sg-admin', title='B · หน้าตรวจสลิปของแอดมิน (TKRD-933 · 934)', cases=B),
    ]),
]
META['groups_label'] = '2 กลุ่ม (A–B)'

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
