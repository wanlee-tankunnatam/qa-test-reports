#!/usr/bin/env python3
"""สร้างรายงาน UI manual test case ของ TAKRA Hub จาก tools/build/hub_cases.py

harness (CSS + JS ปุ่ม ☁️ เซฟ/ตัวกรอง/Jira/owner) ลอกจากรายงาน takra-rerun MVP-2 เพื่อให้หน้าตา/พฤติกรรมเหมือนกัน
แล้วแพตช์เฉพาะ GH_PATH · ชื่อไฟล์ดาวน์โหลด · ตัวกรอง "ประเภท" (kind)

ใช้:  python3 tools/build/build_hub_report.py [mvp1|mvp2|mvp2rbac]   # เขียนไฟล์ (default mvp1)
      python3 tools/build/build_hub_report.py mvp2 --check            # แค่ตรวจ/นับ ไม่เขียน
ข้อมูลเคส: mvp1 = hub_cases.py · mvp2 = hub_mvp2_cases.py · mvp2rbac = hub_mvp2_rbac_cases.py (Epic 1 RBAC/ABAC + Aff Account)
      clipbo = clip_bo_cases.py (TAKRA Clip · Back Office EP-02) · clipcut = clip_cut_cases.py (Takra Clip Cut 1.0.0 · แอปเดสก์ท็อป E2E)
      farm = farm_cases.py (TAKRA Post · takra-farm)
      insighte46 = insight_mvp2_e46_cases.py (TAKRA Insight · MVP-2 Epic 4 เครดิต AI + Epic 6 AI Insights)
      insightbyok = insight_mvp2_byok_cases.py (TAKRA Insight · MVP-2 Epic 4 Metered LLM Proxy → AI Provider BYOK)
      insightdash / insightrpt / insightmem = insight_mvp2_{dashboard,reports,membership}_cases.py (TAKRA Insight · MVP-2 Epic 5 / 7 / 9)
      insightai = insight_mvp2_ai_insights_cases.py (TAKRA Insight · MVP-2 Epic 6 AI Insights · rework PR #595)
      lrready = insight_live_readiness_cases.py (TAKRA Insight · Live Readiness คุณภาพบนไลฟ์จริง)
      insightm3 = insight_m3_features_cases.py (TAKRA Insight · ฟีเจอร์ใหม่ พ.ย. — Shopee · คลิป · Telegram · เสียงหาย · จับคำ)
      insightalertpres = insight_alerts_presenters_cases.py (TAKRA Insight · คนไลฟ์ + ตารางเวร · ประวัติการแจ้งเตือน + เรื่องที่เกิดซ้ำ · TI-840 · TI-841)
      insightuiclip / insightuipast / insightuialert = insight_ui_nov_cases.py (TAKRA Insight · UI ใหม่ พ.ย. แบบ journey — แยกชีต A คลิป · B ย้อนดู + แท็ก · C ไลฟ์มีปัญหา + ตั้งค่า)
      rerunquality = rerun_quality_cases.py (TAKRA Rerun · คุณภาพ/ประสิทธิภาพการไลฟ์รีรัน)
      rerunbanner = rerun_banner_cases.py (TAKRA Rerun · แบนเนอร์โปรโมชันจาก Hub · TAK-836)
      rerunanomaly = rerun_anomaly_stop_cases.py (TAKRA Rerun · ภาพค้าง/เสียงหาย/ตะกร้าเข้าไม่ได้ แล้วลงไลฟ์เอง · Epic 46 · TAK-1029)
      aigpu = ai_gpu_rental_cases.py (TAKRA AI · โหมดเช่าเครื่อง GPU · Epic TAKRA-2052)
      rerunfb = rerun_facebook_cases.py (TAKRA Rerun · เชื่อมเพจ Facebook · Epic 42 · TAK-902)
      radarci = radar_ci_cases.py (TAKRA Radar · ความเสถียรเทสต์ api ใน CI · TKRD-520 · ไม่มีหน้าจอ)
      radarslip = radar_slip_verify_cases.py (TAKRA Radar · ตรวจสลิปอัตโนมัติด้วย GoSaaS · TKRD-532)
      radarreceipt = radar_receipt_form_cases.py (TAKRA Radar · ฟอร์มขอใบเสร็จ / ใบกำกับภาษี · TKRD-579)
      radarext = radar_ext_cases.py (TAKRA Radar · ส่วนขยาย Chrome ค่าคอมสด · TKRD-563)
      radarlive = radar_live_check_cases.py (TAKRA Radar · เช็คค่าคอมสด + เช็คจอสด จากตาราง · TKRD-612)
      radarlivedeep = radar_live_check_deep_cases.py (TAKRA Radar · TKRD-612 ชุดละเอียด + เคสหาบั๊กนอกเอกสาร)
      radarbasket = radar_basket_flash_cases.py (TAKRA Radar · ส่องตะกร้า + หมายเหตุรหัสโปรฯ + Flash Sale · TKRD-635–641 · happy path)
      radarbasketdeep = radar_basket_flash_deep_cases.py (TAKRA Radar · TKRD-635–641 · เคสหาบั๊ก เทสคู่กับ radarbasket)
      radarbeam = radar_beam_payment_cases.py (TAKRA Radar · จ่ายค่าแพ็กเกจผ่าน Beam QR พร้อมเพย์ · TKRD-986)
      radarpromotrial = radar_promo_trial_cases.py (TAKRA Radar · โปรโมชั่นหลังบ้าน + ชุดรหัส + รหัสทดลองแพ็กเกจ · TKRD-675 · 679)
      radarshopgenix = radar_shopgenix_cases.py (TAKRA Radar · ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์สาย mcode · TKRD-931)
      radarshopgenixapi = radar_shopgenix_api_cases.py (TAKRA Radar · Shopgenix ลิงก์สาย · ชีต API คู่กับ radarshopgenix · TKRD-931)
      radarshopgenixdeep = radar_shopgenix_deep_cases.py (TAKRA Radar · Shopgenix ลิงก์สาย · เคสละเอียด + หาบั๊ก · TKRD-931)
      hubrenderer = hub_renderer_cases.py (TAKRA Hub · เครื่องเรนเดอร์ GPU ของร้าน · TKH-352 · TKH-353)
      hubjourneydec = hub_journey_dec_cases.py (TAKRA Hub · UI ใหม่ ธ.ค. แบบ user journey · TKH-446 · 447 · 352/353 · 342–346)
      srsbeam = srs_beam_payment_cases.py (ระบบลงทะเบียนสัมมนา AffTech · ชำระเงินออนไลน์ผ่าน Beam · SRS-278/279/280)
      srsonline = srs_online_room_cases.py (ระบบลงทะเบียนสัมมนา AffTech · งานออนไลน์ · Epic SRS-255 · SRS-256–260)
      aibanner = ai_banner_cases.py (TAKRA AI · แบนเนอร์โปรโมชันจาก Hub บนแดชบอร์ด · TAKRA-1492)
      lipsyncp0 = lipsync_p0_cases.py (TAKRA Lip-Sync · เคส P0 ตามแอปปัจจุบัน uat 0.2.38)
      aifeatnov = ai_features_nov_cases.py (TAKRA AI · ฟีเจอร์ใหม่ พ.ย. แบบ user journey · TAKRA-1513–1516 · 1655 · 1717–1723 · 1731)
      aiquality = ai_quality_cases.py (TAKRA AI · คุณภาพไลฟ์รีรัน ท่อส่ง+เนื้อหา)
      ai1223 … ai1230 = ai_tickets_1223_cases.py (TAKRA AI · 1 ไฟล์ต่อ 1 ใบงาน TAKRA-1223–1230)
      aiautoreply = ai_autoreply_cases.py (TAKRA AI · Tool-calling auto-reply · Epic 13)
      aiprod = ai_prod_smoke_cases.py (TAKRA AI · Production smoke · 9 โฟลว์หลัก คัดจาก regaimenu)
      lipsync = lipsync_cases.py (TAKRA Lib-Sync · แอปเดสก์ท็อป takra-lib-sync)
      (แต่ละไฟล์มี META บอก path/ชื่อ/uid เริ่ม)
สถานะผลเทสเดิมในไฟล์ปลายทาง (<script id="store-data">) จะถูกคงไว้ถ้ามีอยู่แล้ว
"""
import html
import importlib
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
MODULES = {'mvp1': 'hub_cases', 'mvp2': 'hub_mvp2_cases', 'mvp2rbac': 'hub_mvp2_rbac_cases',
           'aitickets': 'ai_tickets_cases', 'ai1223': 'ai_tickets_1223_cases:t1223', 'ai1224': 'ai_tickets_1223_cases:t1224', 'ai1225': 'ai_tickets_1223_cases:t1225', 'ai1226': 'ai_tickets_1223_cases:t1226', 'ai1227': 'ai_tickets_1223_cases:t1227', 'ai1228': 'ai_tickets_1223_cases:t1228', 'ai1229': 'ai_tickets_1223_cases:t1229', 'ai1230': 'ai_tickets_1223_cases:t1230', 'aiautoreply': 'ai_autoreply_cases', 'aicommenta': 'ai_comment_results_cases:a', 'aicommentb': 'ai_comment_results_cases:b', 'aicommentaprod': 'ai_comment_results_cases:aprod', 'clipbo': 'clip_bo_cases', 'clipcut': 'clip_cut_cases', 'farm': 'farm_cases',
           'insighte46': 'insight_mvp2_e46_cases',
           'insightbyok': 'insight_mvp2_byok_cases',
           'insightdash': 'insight_mvp2_dashboard_cases',
           'insightrpt': 'insight_mvp2_reports_cases',
           'insightmem': 'insight_mvp2_membership_cases',
           'insightai': 'insight_mvp2_ai_insights_cases',
           'lrready': 'insight_live_readiness_cases',
           'insightalertpres': 'insight_alerts_presenters_cases',
           'insightm3': 'insight_m3_features_cases', 'insightuiclip': 'insight_ui_nov_cases:clip', 'insightuipast': 'insight_ui_nov_cases:past', 'insightuialert': 'insight_ui_nov_cases:alert',
           'rerunquality': 'rerun_quality_cases',
           'rerunbanner': 'rerun_banner_cases', 'rerunfb': 'rerun_facebook_cases', 'rerunanomaly': 'rerun_anomaly_stop_cases', 'aibanner': 'ai_banner_cases', 'aifeatnov': 'ai_features_nov_cases', 'aigpu': 'ai_gpu_rental_cases', 'hubrenderer': 'hub_renderer_cases', 'radarci': 'radar_ci_cases', 'radarslip': 'radar_slip_verify_cases', 'radarreceipt': 'radar_receipt_form_cases', 'radarext': 'radar_ext_cases', 'radarlive': 'radar_live_check_cases', 'radarlivedeep': 'radar_live_check_deep_cases', 'radarbasket': 'radar_basket_flash_cases', 'radarbasketdeep': 'radar_basket_flash_deep_cases', 'radarpromotrial': 'radar_promo_trial_cases', 'radarbeam': 'radar_beam_payment_cases', 'radarshopgenix': 'radar_shopgenix_cases', 'radarshopgenixapi': 'radar_shopgenix_api_cases', 'radarshopgenixdeep': 'radar_shopgenix_deep_cases', 'hubjourneydec': 'hub_journey_dec_cases', 'hubbeam': 'hub_beam_payment_cases', 'srsonline': 'srs_online_room_cases', 'srsbeam': 'srs_beam_payment_cases',
           'aiquality': 'ai_quality_cases',
           'lipsync': 'lipsync_cases', 'lipsyncp0': 'lipsync_p0_cases',
           'radar': 'radar_cases', 'radar404': 'radar_tkrd404_cases', 'radar403': 'radar_tkrd403_cases',
           'regradar': 'reg_radar_oct_cases', 'regfarm': 'reg_farm_oct_cases', 'farmtf155': 'farm_tf155_cases',
           'regai1': 'reg_ai_happy_oct_cases', 'regai2': 'reg_ai_failfeat_oct_cases', 'regaimenu': 'reg_ai_bymenu_oct_cases', 'aiprod': 'ai_prod_smoke_cases', 'aidesktop': 'ai_desktop_cases', 'aimenu': 'ai_bymenu_ui_cases',
           'regrerun': 'reg_rerun_oct_cases', 'reginsight': 'reg_insight_oct_cases'}
_which = next((a for a in sys.argv[1:] if a in MODULES), 'mvp1')
# 'module:key' = โมดูลเดียวสร้างได้หลายไฟล์ — เรียก select(key) ก่อนอ่าน EPICS/META
_modname, _, _sel = MODULES[_which].partition(':')
_mod = importlib.import_module(_modname)
if _sel:
    _mod.select(_sel)
EPICS, KINDS, META = _mod.EPICS, _mod.KINDS, _mod.META
# uid คงที่ต่อเคส (optional): module ประกาศ UID_MAP = {case_id: int} — จัดกลุ่ม/เรียงใหม่แล้วผลเทสเดิมไม่หลุดจากเคส
UID_MAP = getattr(_mod, 'UID_MAP', None) or {}

TEMPLATE = ROOT / 'projects/takra-rerun/2026/07/reports/takra-rerun-mvp2-ui-test-cases-table.html'
OUT_REL = META['out_rel']
OUT = ROOT / OUT_REL
UID_START = META['uid_start']
TITLE = META['title']
# ปุ่ม "รายงานทั้งหมด" — ตั้งต่อรายงานได้ผ่าน META['back'] (ค่าเริ่มต้น = hub)
BACK = META.get('back', 'https://wanlee-tankunnatam.github.io/qa-test-reports/?project=hub')
# ชื่อ/คำอธิบายปุ่ม — ตั้งต่อรายงานได้ผ่าน META['back_label'] / META['back_title'] (เช่นปุ่มไปหน้าแผน regression)
BACK_LABEL = META.get('back_label', '🏠 รายงานทั้งหมด')
BACK_TITLE = META.get('back_title', 'กลับไปหน้ารวมรายงาน (Hub)')
# ข้อความเตือนใต้เคสที่ยังไม่มีหน้าจอ — ตั้งต่อรายงานได้ผ่าน META['noui_note']
# ป้ายของเคส ui=False — ตั้งต่อรายงานได้ผ่าน META['noui_badge'] (ค่าเริ่มต้น = ไม่พบใน UI)
NOUI_BADGE = META.get('noui_badge', '⛔ ไม่พบใน UI')
# epic ที่มี key 'jira' (เช่น RA-4077) → ป้าย epic ลิงก์ Jira บนแถว epic + หัวการ์ดเคส (ไม่ใส่ในแถวรายการเคส · epic ไม่มี key = หน้าตาเดิม)
JIRA_BROWSE = META.get('jira_browse', 'https://kitdi.atlassian.net/browse/')
EPIC_TAG_CSS = """
/* ป้าย epic (Jira) */
.epic-tag{display:inline-block;margin-left:6px;padding:0 6px;border-radius:4px;font-size:9.5px;font-weight:700;vertical-align:middle;white-space:nowrap;color:#1e3a8a;background:#eef2ff;border:1px solid #c7d2fe;text-decoration:none}
.epic-tag:hover{background:#e0e7ff;text-decoration:underline}
.epicrow .epic-tag{font-size:11px;margin-left:8px}
"""
NOUI_NOTE = META.get('noui_note', '⛔ <b>ไม่พบใน UI</b> ณ origin/develop 2026-08-19 (commit 27da4c0) — เคสเขียนตาม AC ในสเปกไว้ล่วงหน้า ชื่อปุ่ม/ข้อความอ้างจากเอกสาร อาจต่างจากของจริงเมื่อ build · ถ้ายังไม่มีหน้าจอให้บันทึกเป็น <b>BLOCKED</b> แล้วกลับมาปรับคำเมื่อ dev ส่งมอบ')

OWNER_SEL = ('<span class="epic-owner-wrap">👤 <select class="feat-owner" data-featkey="{fk}">'
             '<option value="">— ผู้รับผิดชอบ —</option><option>Wanlee T (Ice)</option><option>Kachain B (Moss)</option></select></span>')
PRIO_CLS = {'P0': 'p0', 'P1': 'p1', 'P2': 'p2'}
KIND_CLS = {'happy': 'kd-happy', 'negative': 'kd-neg', 'boundary': 'kd-bnd', 'validation': 'kd-val',
            'exception': 'kd-exc', 'permission': 'kd-perm', 'data': 'kd-data', 'regression': 'kd-reg'}

EXTRA_CSS = """
/* ประเภทเคส (kind) */
.kd{display:inline-block;margin-left:6px;padding:0 6px;border-radius:4px;font-size:9.5px;font-weight:700;vertical-align:middle;border:1px solid;white-space:nowrap}
.kd-happy{color:#15803d;background:#f0fdf4;border-color:#bbf7d0}
.kd-neg{color:#b91c1c;background:#fef2f2;border-color:#fecaca}
.kd-bnd{color:#b45309;background:#fffbeb;border-color:#fde68a}
.kd-val{color:#6d28d9;background:#f5f3ff;border-color:#ddd6fe}
.kd-exc{color:#be123c;background:#fff1f2;border-color:#fecdd3}
.kd-perm{color:#0f766e;background:#f0fdfa;border-color:#99f6e4}
.kd-data{color:#1d4ed8;background:#eff6ff;border-color:#bfdbfe}
.kd-reg{color:#475569;background:#f8fafc;border-color:#cbd5e1}
.chk{margin-top:4px;padding:6px 8px;border-left:3px solid #16a34a;background:rgba(22,163,74,.07)}
.livetag{display:inline-block;margin-left:6px;padding:0 6px;border-radius:4px;font-size:9.5px;font-weight:700;vertical-align:middle;color:#9f1239;background:#ffe4e6;border:1px solid #fda4af;white-space:nowrap}
.noui{display:inline-block;margin-left:6px;padding:0 6px;border-radius:4px;font-size:9.5px;font-weight:700;vertical-align:middle;color:#991b1b;background:#fee2e2;border:1px solid #fca5a5;white-space:nowrap}
"""

def esc(s: str) -> str:
    return html.escape(s, quote=False)

def ul(items):
    return '<ul>' + ''.join(f'<li>{esc(x)}</li>' for x in items) + '</ul>'

def ol(items, start=None):
    a = f' start="{start}"' if start and start > 1 else ''
    return f'<ol{a}>' + ''.join(f'<li>{esc(x)}</li>' for x in items) + '</ol>'

def kind_tag(kind):
    return f'<span class="kd {KIND_CLS[kind]}">{KINDS[kind][0]}</span>'

def status_block(uid):
    return f'''  <div class="sec"><h4>Status</h4><div class="statusrow">
    <span class="opt pass" data-uid="{uid}" data-st="pass">PASS</span>
    <span class="opt fail" data-uid="{uid}" data-st="fail">FAIL</span>
    <span class="opt hold" data-uid="{uid}" data-st="hold">HOLD</span>
    <span class="opt block" data-uid="{uid}" data-st="block">BLOCKED</span>
    <span class="opt skip" data-uid="{uid}" data-st="skip">SKIP</span>
  </div></div>
  <div class="sec jira-sec"><h4>🐞 Jira / Bug (ใส่ได้หลายลิงก์)</h4>
    <div class="jira-list" data-uid="{uid}"></div>
    <div class="jira-add"><input type="text" class="jira-input" data-uid="{uid}" placeholder="วางลิงก์ Jira หรือพิมพ์ TKH-123 แล้ว Enter"><button class="btn jira-btn" data-uid="{uid}">+ เพิ่มลิงก์</button></div>
  </div>
'''

def epic_tag(jira):
    return (f'<a class="epic-tag" href="{JIRA_BROWSE}{jira}" target="_blank" rel="noopener" '
            f'onclick="event.stopPropagation()" title="Epic {jira} ใน Jira">🧩 Epic {jira}</a>') if jira else ''

def case_html(c, uid, epic_key, epic_title_short, epic_jira=None):
    u = f'tc-{uid}'
    lvl = c.get('level', 'ui')
    lv_html = ('<span class="lv lvl-e2e">E2E</span>' if lvl == 'e2e' else
               '<span class="lv lvl-ui">API</span>' if lvl == 'api' else '<span class="lv lvl-ui">UI</span>')
    kind = c['kind']
    in_ui = c.get('ui', True)
    noui = '' if in_ui else f' <span class="noui">{NOUI_BADGE}</span>'
    # เคสที่ต้องเปิดไลฟ์จริง (manual) — ตั้ง live=True ในเคส · รายงานที่ไม่ใส่ = ไม่มีป้าย
    live = ' <span class="livetag" title="ต้องเปิดไลฟ์จริง · ทดสอบด้วยมือเท่านั้น">🔴 ไลฟ์จริง</span>' if c.get('live') else ''
    head = f'''<tr class="trow" data-feat="{epic_key}" data-level="{lvl}" data-prio="{c['prio']}" data-kind="{kind}" data-ui="{'yes' if in_ui else 'no'}"{' data-live="yes"' if c.get('live') else ''} onclick="tg(this)">
  <td><span class="tog">▸</span></td><td class="cid">{esc(c['id'])}</td>
  <td class="ctitle">{esc(c['title'])} {kind_tag(kind)}{live}{noui}</td>
  <td class="lvl">{lv_html}</td>
  <td><span class="prio {PRIO_CLS[c['prio']]}">{c['prio']}</span></td>
  <td class="status" data-uid="{u}"><span class="stb pending">รอเทส</span></td>
  <td class="jira-cell" data-uid="{u}"></td>
</tr>
'''
    hprio = ((f'{epic_tag(epic_jira)} · ' if epic_jira else '') + f'Priority: <b>{c["prio"]}</b> · {"E2E" if lvl == "e2e" else "API" if lvl == "api" else "UI"} · ประเภท: <b>{KINDS[kind][0]}</b> '
             f'<span class="hint">({esc(KINDS[kind][1])})</span> · {esc(epic_title_short)}')
    body = [f'<tr class="detail"><td colspan="7"><div class="card">',
            f'  <div class="h-title">{esc(c["title"])}</div>',
            f'  <div class="h-prio">{hprio}</div>']
    e2e = c.get('e2e')
    if e2e:
        body.append(f'  <div class="sec"><h4>📄 อ้างอิงเอกสาร</h4><div class="hint" style="font-size:12px">{esc(e2e["summary"])}</div></div>')
        body.append(f'  <div class="sec"><h4>⏱ Run sheet</h4><div class="hint" style="font-size:12px">{esc(e2e["runsheet"])}</div></div>')
    if not in_ui:
        body.append(f'  <div class="sec"><div class="hint" style="padding:6px 8px;border-left:3px solid #dc2626;background:rgba(220,38,38,.06)">{NOUI_NOTE}</div></div>')
    # หมายเหตุต่อเคส (c['note']) — ก่อนหน้านี้โมดูลส่งมาแต่ไม่ถูกแสดง
    if c.get('note'):
        body.append(f'  <div class="sec"><div class="hint" style="padding:6px 8px;border-left:3px solid #d97706;background:rgba(217,119,6,.07)">📌 <b>หมายเหตุ:</b> {esc(c["note"])}</div></div>')
    if c['pre']:
        body.append(f'  <div class="sec"><h4>Precondition</h4>{ul(c["pre"])}</div>')
    if c['data']:
        body.append(f'  <div class="sec"><h4>Test Data</h4>{ul(c["data"])}</div>')
    if e2e:
        for ph in e2e['phases']:
            body.append(f'  <div class="sec"><h4>Test Steps — {esc(ph["title"])}</h4>{ol(ph["steps"], ph.get("start"))}'
                        f'<div class="hint chk">✅ <b>เช็คพอยต์:</b> {esc(ph["check"])}</div></div>')
        body.append('  <div class="sec"><h4>🧭 กติกาเมื่อพังกลางทาง</h4><ul>'
                    '<li>เฟสไหนไม่ผ่านเช็คพอยต์ ให้บันทึกใน Actual ว่า <b>FAIL@เฟสนั้น</b> พร้อม TC รายขั้นที่เกี่ยว แล้วเปิดบั๊กที่เคสรายขั้น ไม่ใช่ที่เคสนี้</li>'
                    '<li>ถ้าเฟสถัดไปยังเดินต่อได้ ให้เดินให้จบลูปแล้วบันทึกทุกจุดที่พัง — อย่าหยุดกลางทางถ้าไม่จำเป็น</li>'
                    '<li>ถ้าถูกบล็อกจนไปต่อไม่ได้ ให้จบเคสเป็น FAIL และระบุเฟสที่ค้างไว้ใน Actual</li></ul></div>')
    else:
        body.append(f'  <div class="sec"><h4>Test Steps</h4>{ol(c["steps"])}</div>')
    exp = ul(c['expected']) + f'<div class="hint" style="margin-top:6px">{esc(c["src"])}</div>'
    body.append('  <div class="grid">')
    body.append(f'    <div class="sec"><h4>Expected Result</h4>{exp}</div>')
    body.append('    <div class="sec"><h4>Actual Result</h4><textarea class="actualbox" rows="4" placeholder="— บันทึกผลตอนทดสอบ —"></textarea></div>')
    body.append('  </div>')
    body.append(status_block(u))
    body.append('</div></td></tr>\n')
    return head + '\n'.join(body)

# ── คอลัมน์ "Script" (สถานะ automation script ต่อเคส) — เปิดต่อรายงานด้วย META['script_col'] = True ──
# เก็บใน store-data เป็น store[uid].script (ไปกับ auto-save/ดึงล่าสุดเหมือนฟิลด์อื่น) · ค่าว่าง = ยังไม่ระบุ
SCRIPT_OPTS = [('', '—'), ('todo', 'ยังไม่มี script'), ('wip', 'กำลังเขียน'), ('pass', 'script ผ่าน'),
               ('fail', 'script ไม่ผ่าน'), ('na', 'ไม่ทำ script')]
SCRIPT_CSS = """
td.script-cell{white-space:nowrap}
.script-sel{font:inherit;font-size:10px;font-weight:700;padding:2px 4px;border-radius:5px;border:1px solid var(--line);background:#fff;color:var(--muted);cursor:pointer;max-width:112px}
.script-sel.s-todo{color:#475569;background:#f1f5f9}
.script-sel.s-wip{color:#1d4ed8;background:#dbeafe;border-color:#93c5fd}
.script-sel.s-pass{color:#fff;background:var(--pass);border-color:var(--pass)}
.script-sel.s-fail{color:#fff;background:var(--fail);border-color:var(--fail)}
.script-sel.s-na{color:#6b7280;background:#f3f4f6;text-decoration:line-through}
"""
SCRIPT_JS = """
<script>
/* คอลัมน์ Script: store[uid].script */
function scriptPaint(sel){sel.className='script-sel'+(sel.value?' s-'+sel.value:'');}
function syncScript(){document.querySelectorAll('.script-sel').forEach(function(sel){var u=sel.dataset.uid;sel.value=(store[u]&&store[u].script)||'';scriptPaint(sel);});}
document.querySelectorAll('.script-sel').forEach(function(sel){
  sel.addEventListener('click',function(e){e.stopPropagation();});
  sel.addEventListener('change',function(e){e.stopPropagation();var u=sel.dataset.uid;store[u]=store[u]||{};
    if(sel.value){store[u].script=sel.value;}else{delete store[u].script;if(!Object.keys(store[u]).length)delete store[u];}
    scriptPaint(sel);save();markDirty();});
});
syncScript();
(function(){var _a=applyAllStatuses;applyAllStatuses=function(){_a.apply(this,arguments);syncScript();};})();
</script>
"""

def add_script_col(out):
    opts = ''.join(f'<option value="{v}">{l}</option>' for v, l in SCRIPT_OPTS)
    out = out.replace('colspan="7"', 'colspan="8"')
    out = out.replace('<th style="width:80px">Status</th>', '<th style="width:80px">Status</th><th style="width:118px">Script</th>', 1)
    out = re.sub(r'(  <td class="jira-cell" data-uid="(tc-\d+)"></td>)',
                 lambda m: f'  <td class="script-cell"><select class="script-sel" data-uid="{m.group(2)}" title="สถานะ automation script">{opts}</select></td>\n' + m.group(1), out)
    out = out.replace('</style>', SCRIPT_CSS + '</style>', 1)
    i = out.rfind('</body>')
    return out[:i] + SCRIPT_JS + out[i:] if i != -1 else out + SCRIPT_JS

# ── คอลัมน์ Status แยก Mac / Windows — เปิดต่อรายงานด้วย META['os_cols'] = True ──
# Mac = store[uid].st (ฟิลด์เดิม ผลเก่าจึงกลายเป็นของ Mac) · Windows = store[uid].stw (ฟิลด์ใหม่)
# % ทดสอบแล้ว นับเคสว่าเสร็จเมื่อ "ครบทั้ง 2 ระบบ" · ตัวกรองสถานะจับระบบใดระบบหนึ่งตรงก็พอ
OS_CSS = """
td.status-win{white-space:nowrap}
.osline{display:flex;align-items:center;gap:8px;margin-top:5px;flex-wrap:wrap}
.oslbl{font-size:11px;font-weight:800;color:var(--muted);min-width:84px}
.optw{font-size:11px;font-weight:700;padding:4px 11px;border-radius:6px;border:1px solid var(--line);background:#fff;color:var(--muted);cursor:pointer}
.optw:hover{opacity:.8}
.optw.pass{border-color:var(--pass)}.optw.fail{border-color:var(--fail)}
.optw.hold{border-color:var(--hold)}.optw.block{border-color:var(--block)}.optw.skip{border-color:var(--skip)}
.optw.sel.pass{background:var(--pass);color:#fff}
.optw.sel.fail{background:var(--fail);color:#fff}
.optw.sel.hold{background:var(--hold);color:#fff}
.optw.sel.block{background:var(--block);color:#fff}
.optw.sel.skip{background:var(--skip);color:#fff}
.actual-os-lbl{font-size:10px;font-weight:800;color:#475569;margin:9px 0 3px}
.actual-os-lbl.first{margin-top:2px}
"""
OS_JS = """
<script>
/* Status แยก Mac (store[uid].st) / Windows (store[uid].stw) */
(function(){
  var SW = { pass:['pass','PASS'], fail:['fail','FAIL'], hold:['hold','HOLD'], block:['block','BLOCKED'], skip:['skip','SKIP'] };
  var DONE = { pass:1, fail:1, hold:1, block:1 };
  function paintWin(uid){
    var st = (store[uid] || {}).stw;
    var cell = document.querySelector('td.status-win[data-uid="' + uid + '"] .stb');
    if (cell) {
      if (st && SW[st]) { cell.className = 'stb ' + SW[st][0]; cell.textContent = SW[st][1]; }
      else { cell.className = 'stb pending'; cell.textContent = 'รอเทส'; }
    }
    document.querySelectorAll('.optw[data-uid="' + uid + '"]').forEach(function(x){ x.classList.toggle('sel', !!st && x.dataset.stw === st); });
  }
  function paintAllWin(){ document.querySelectorAll('td.status-win[data-uid]').forEach(function(c){ paintWin(c.dataset.uid); }); }
  document.querySelectorAll('.optw').forEach(function(o){
    o.addEventListener('click', function(e){
      e.stopPropagation();
      var uid = o.dataset.uid, st = o.dataset.stw;
      store[uid] = store[uid] || {};
      if (store[uid].stw === st) { delete store[uid].stw; } else { store[uid].stw = st; }
      if (!Object.keys(store[uid]).length) delete store[uid];
      save(); markDirty(); paintWin(uid); applyFilters();
    });
  });
  function stOf(row, sel){ var b = row.querySelector(sel + ' .stb'); return b ? b.className.replace('stb','').trim().split(' ')[0] : 'pending'; }
  /* ตัวกรองสถานะ: ระบบใดระบบหนึ่งตรงก็พอ */
  var _af = applyFilters;
  applyFilters = function(){
    _af.apply(this, arguments);
    if (filters.status.size) {
      document.querySelectorAll('tr.trow').forEach(function(row){
        if (!row.classList.contains('hide')) return;
        var ok = true;
        if (filters.feat.size  && !filters.feat.has(row.dataset.feat))   ok = false;
        if (filters.level.size && !filters.level.has(row.dataset.level)) ok = false;
        if (filters.prio.size  && !filters.prio.has(row.dataset.prio))   ok = false;
        if (ok && !filters.status.has(stOf(row, 'td.status-win'))) ok = false;
        if (!ok) return;
        row.classList.remove('hide');
        var d = row.nextElementSibling;
        if (d && d.classList.contains('detail')) d.classList.remove('hide');
      });
      ['tr.featrow', 'tr.epicrow'].forEach(function(sel){
        document.querySelectorAll(sel).forEach(function(hr){
          var n = hr.nextElementSibling, any = false, stop = sel === 'tr.epicrow' ? ['epicrow'] : ['featrow','epicrow'];
          while (n && !stop.some(function(c){ return n.classList.contains(c); })) {
            if (n.classList.contains('trow') && !n.classList.contains('hide')) { any = true; break; }
            n = n.nextElementSibling;
          }
          hr.classList.toggle('hide', !any);
        });
      });
    }
    osRecount();
  };
  /* สรุปผล: PASS/FAIL/… นับรวมผลของทั้ง 2 ระบบ (1 เคส = 2 ผล) พร้อมแยก 🍎/🪟 ·
     % ทดสอบแล้ว: เคสนับว่าเสร็จเมื่อครบทั้ง Mac และ Windows */
  function osRecount(){
    var done = 0, testable = 0, skip = 0;
    var cm = { pass:0, fail:0, hold:0, block:0, skip:0, pending:0 }, cw = { pass:0, fail:0, hold:0, block:0, skip:0, pending:0 };
    document.querySelectorAll('tr.trow').forEach(function(row){
      var mac = stOf(row, 'td.status'), win = stOf(row, 'td.status-win');
      cm[cm.hasOwnProperty(mac) ? mac : 'pending']++;
      cw[cw.hasOwnProperty(win) ? win : 'pending']++;
      if (mac === 'skip' || win === 'skip') { skip++; return; }
      testable++;
      if (DONE[mac] && DONE[win]) done++;
    });
    ['pass','fail','hold','block','skip','pending'].forEach(function(k){
      var e = document.getElementById('sum-' + k);
      if (e) {
        e.textContent = cm[k] + cw[k];
        var sm = document.getElementById('sum-os-' + k);
        if (!sm) { sm = document.createElement('small'); sm.id = 'sum-os-' + k; sm.style.cssText = 'font-weight:600;opacity:.75;margin-left:4px'; e.parentNode.appendChild(sm); }
        sm.textContent = '🍎' + cm[k] + ' · 🪟' + cw[k];
      }
      var h = document.getElementById('hdr-' + k); if (h) h.textContent = cm[k] + cw[k];
    });
    var pct = testable ? Math.round(done / testable * 100) : 0;
    var bar = document.getElementById('sumbar'); if (bar) bar.style.width = pct + '%';
    var pctEl = document.getElementById('sumpct');
    if (pctEl) pctEl.textContent = pct + '% ทดสอบแล้ว ครบ 2 ระบบ (' + done + '/' + testable + ')' + (skip ? ' · ข้าม ' + skip : '');
  }
  var _rc = recount;
  recount = function(){ _rc.apply(this, arguments); osRecount(); };
  var _aas = applyAllStatuses;
  applyAllStatuses = function(){ _aas.apply(this, arguments); paintAllWin(); applyFilters(); };
  paintAllWin();
  applyFilters();
})();
</script>
"""

def add_os_cols(out):
    # รายงานที่เปิดคอลัมน์ Script มาก่อนแล้วจะเป็น colspan 8 อยู่ → ขยับเป็น 9
    if 'colspan="8"' in out:
        out = out.replace('colspan="8"', 'colspan="9"')
    else:
        out = out.replace('colspan="7"', 'colspan="8"')
    out = out.replace('<th style="width:80px">Status</th>',
                      '<th style="width:74px">🍎 Mac</th><th style="width:88px">🪟 Windows</th>', 1)
    out = re.sub(r'(  <td class="status" data-uid="(tc-\d+)"><span class="stb pending">รอเทส</span></td>)',
                 lambda m: m.group(1) + f'\n  <td class="status-win" data-uid="{m.group(2)}"><span class="stb pending">รอเทส</span></td>', out)

    def two_rows(m):
        opts = m.group(1)
        win = opts.replace('class="opt ', 'class="optw ').replace('data-st="', 'data-stw="')
        return ('  <div class="sec"><h4>Status</h4>\n'
                f'  <div class="osline"><span class="oslbl">🍎 Mac</span><div class="statusrow">\n{opts}  </div></div>\n'
                f'  <div class="osline"><span class="oslbl">🪟 Windows</span><div class="statusrow">\n{win}  </div></div>\n'
                '  </div>')
    out = re.sub(r'  <div class="sec"><h4>Status</h4><div class="statusrow">\n((?:    <span class="opt [^\n]*\n)+)  </div></div>',
                 two_rows, out)
    # แยกช่อง Actual Result เป็น 🍎 Mac (store[uid].actual) / 🪟 Windows (store[uid].actualw)
    out = out.replace(
        '<div class="sec"><h4>Actual Result</h4><textarea class="actualbox" rows="4" placeholder="— บันทึกผลตอนทดสอบ —"></textarea></div>',
        '<div class="sec"><h4>Actual Result</h4>'
        '<div class="actual-os-lbl first">🍎 Mac</div>'
        '<textarea class="actualbox" data-os="mac" rows="4" placeholder="— ผลบน Mac —"></textarea>'
        '<div class="actual-os-lbl">🪟 Windows</div>'
        '<textarea class="actualbox" data-os="win" rows="4" placeholder="— ผลบน Windows —"></textarea></div>')
    out = out.replace('</style>', OS_CSS + '</style>', 1)
    i = out.rfind('</body>')
    return out[:i] + OS_JS + out[i:] if i != -1 else out + OS_JS

def build():
    src = TEMPLATE.read_text(encoding='utf-8')
    css_end = src.index('</style>\n</head>')
    css = src[:css_end]
    css = css.replace('<title>[MVP2] TAKRA Rerun — MVP-2 UI Manual Test Cases</title>', f'<title>{TITLE}</title>')
    js_start = src.index('<script>\n// ── Load store from embedded JSON ──')
    js = src[js_start:]
    js = js.replace("var GH_PATH   = 'projects/takra-rerun/2026/07/reports/takra-rerun-mvp2-ui-test-cases-table.html';",
                    f"var GH_PATH   = '{OUT_REL}';")
    js = js.replace("a.download = 'takra-ai-mvp2-ui-test-cases.html';", f"a.download = '{META['download']}';")
    # ตัวกรองประเภท (kind)
    js = js.replace("var filters = { feat: new Set(), level: new Set(), prio: new Set(), status: new Set() };",
                    "var filters = { feat: new Set(), level: new Set(), prio: new Set(), status: new Set(), kind: new Set(), ui: new Set() };")
    js = js.replace("    if (filters.prio.size  && !filters.prio.has(row.dataset.prio))   ok = false;",
                    "    if (filters.prio.size  && !filters.prio.has(row.dataset.prio))   ok = false;\n"
                    "    if (filters.kind.size  && !filters.kind.has(row.dataset.kind))   ok = false;\n"
                    "    if (filters.ui.size    && !filters.ui.has(row.dataset.ui))       ok = false;")
    # auto-save ไฟล์ใหญ่ > 1 MB: contents API ของ GitHub ส่ง content ว่าง (encoding "none") ⇒ เดิม buildFromRemote
    # ตกไป buildEncoded() (เขียน DOM ทั้งหน้าของแท็บนั้นทับ) และ mergeRemote อ่านผลของเพื่อนไม่ได้ —
    # แท็บค้าง/หน้าจาก Pages cache เคยเขียนรายงาน 423 เคสกลับเป็น 258 เคส (118ceca · 6 ต.ค. 2569)
    # แก้: ถ้า content ว่าง ดึงตัวไฟล์ raw อีกครั้งแล้วใส่เป็น base64 ให้โค้ดเดิมใช้ต่อ · ดึงไม่ได้ = ไม่บันทึก (ห้ามเขียน DOM ทับ)
    js = js.replace(
        "      throw new Error('ดึงไฟล์ไม่ได้ (HTTP ' + r.status + ') — ตรวจ token หรือ branch');\n"
        "    }\n"
        "    return r.json();\n",
        "      throw new Error('ดึงไฟล์ไม่ได้ (HTTP ' + r.status + ') — ตรวจ token หรือ branch');\n"
        "    }\n"
        "    var j = await r.json();\n"
        "    if (!j.content && j.sha) {\n"
        "      var rr = await fetch(\n"
        "        API + '?ref=' + GH_BRANCH + '&t=' + Date.now(),\n"
        "        { cache: 'no-store', headers: { Authorization: 'token ' + token, Accept: 'application/vnd.github.raw' } }\n"
        "      );\n"
        "      if (!rr.ok) throw new Error('ดึงไฟล์ไม่ได้ (HTTP ' + rr.status + ') — ลองบันทึกใหม่อีกครั้ง');\n"
        "      var raw = await rr.text();\n"
        "      if (!/<script id=\"store-data\"/.test(raw)) throw new Error('ไฟล์บน GitHub อ่านไม่ครบ — ยังไม่บันทึก ลองใหม่อีกครั้ง');\n"
        "      j.content = btoa(unescape(encodeURIComponent(raw)));\n"
        "    }\n"
        "    return j;\n")
    for needle in ("var GH_PATH   = '" + OUT_REL, META['download'], "kind: new Set()", "filters.kind.has", "filters.ui.has",
                   "Accept: 'application/vnd.github.raw'"):
        assert needle in js, f'patch failed: {needle}'

    # ── แยก Actual Result เป็น Mac (store[uid].actual) / Windows (store[uid].actualw) ──
    # textarea แต่ละใบมี data-os ("mac"/"win"); รายงานช่องเดียว (ไม่มี data-os) = Mac/actual เหมือนเดิม
    js = js.replace(
        "  if (store[uid].actual) {\n"
        "    var boxes = document.querySelectorAll('tr.detail');\n"
        "    boxes.forEach(function(d) {\n"
        "      var badge = d.querySelector('.opt[data-uid=\"' + uid + '\"]');\n"
        "      if (!badge) return;\n"
        "      var box = d.querySelector('.actualbox');\n"
        "      if (box) { box.value = store[uid].actual; box.classList.add('filled'); }\n"
        "    });\n"
        "  }\n",
        "  if (store[uid].actual || store[uid].actualw) {\n"
        "    var boxes = document.querySelectorAll('tr.detail');\n"
        "    boxes.forEach(function(d) {\n"
        "      var badge = d.querySelector('.opt[data-uid=\"' + uid + '\"]');\n"
        "      if (!badge) return;\n"
        "      d.querySelectorAll('.actualbox').forEach(function(box) {\n"
        "        var field = box.dataset.os === 'win' ? 'actualw' : 'actual';\n"
        "        if (store[uid][field]) { box.value = store[uid][field]; box.classList.add('filled'); }\n"
        "      });\n"
        "    });\n"
        "  }\n")
    js = js.replace(
        "    var uid = opts[0].dataset.uid;\n"
        "    var txt = box.value.trim();\n"
        "    var prev = (store[uid] && store[uid].actual) || '';\n"
        "    if (txt === prev) return;   // nothing typed → don't dirty the file\n"
        "    store[uid] = store[uid] || {};\n"
        "    if (txt) { store[uid].actual = txt; }\n"
        "    else { delete store[uid].actual; if (!Object.keys(store[uid]).length) delete store[uid]; }\n",
        "    var uid = opts[0].dataset.uid;\n"
        "    var field = box.dataset.os === 'win' ? 'actualw' : 'actual';\n"
        "    var txt = box.value.trim();\n"
        "    var prev = (store[uid] && store[uid][field]) || '';\n"
        "    if (txt === prev) return;   // nothing typed → don't dirty the file\n"
        "    store[uid] = store[uid] || {};\n"
        "    if (txt) { store[uid][field] = txt; }\n"
        "    else { delete store[uid][field]; if (!Object.keys(store[uid]).length) delete store[uid]; }\n")
    assert js.count("box.dataset.os === 'win' ? 'actualw' : 'actual'") == 2, 'actual-os JS patch failed'

    # เก็บ store-data เดิมถ้ามีไฟล์อยู่แล้ว
    store = '{}'
    if OUT.exists():
        m = re.search(r'<script id="store-data"[^>]*>([\s\S]*?)</script>', OUT.read_text(encoding='utf-8'))
        if m and m.group(1).strip():
            store = m.group(1).strip()
            json.loads(store)
    # ไฟล์ใหม่ที่ย้ายผลมาจากรายงานอื่น (uid เดิม): META['seed_store_from'] — ใช้ครั้งเดียวตอนไฟล์ปลายทางยังไม่มี
    elif META.get('seed_store_from') and (ROOT / META['seed_store_from']).exists():
        m = re.search(r'<script id="store-data"[^>]*>([\s\S]*?)</script>', (ROOT / META['seed_store_from']).read_text(encoding='utf-8'))
        if m and m.group(1).strip():
            store = m.group(1).strip()
            json.loads(store)
            print('seed store-data จาก', META['seed_store_from'], len(json.loads(store)), 'uid')

    # ── body ──
    uid = UID_START
    _used = set(UID_MAP.values())
    rows = []
    counts = {'P0': 0, 'P1': 0, 'P2': 0}
    kind_counts = {k: 0 for k in KINDS}
    chips = []
    total = 0
    e2e_n = 0
    noui_n = 0
    live_n = 0
    for e in EPICS:
        n = sum(len(f['cases']) for f in e['feats'])
        chips.append(f'<button class="fchip" data-f="feat" data-v="{e["key"]}">{e["chip"]} ({n})</button>')
        rows.append(f'\n<!-- {e["key"]} -->\n<tr class="epicrow" data-epic="{e["key"]}"><td colspan="7">{e["emoji"]} {esc(e["title"])} <span class="rp">({n} เคส)</span>{(' ' + epic_tag(e['jira'])) if e.get('jira') else ''}</td></tr>')
        short = e['title'].split(' · ')[0] + ' · ' + e['title'].split(' · ')[1] if ' · ' in e['title'] else e['title']
        for f in e['feats']:
            n_ui = sum(1 for c in f['cases'] if c.get('level', 'ui') != 'e2e')
            n_e2e = len(f['cases']) - n_ui
            lvs = (f'<span class="lv lvl-ui">🌐 {n_ui}</span>' if n_ui else '') + (f' <span class="lv lvl-e2e">🔄 {n_e2e}</span>' if n_e2e else '')
            rows.append(f'<tr class="featrow" data-featkey="{f["featkey"]}"><td colspan="7">📁 {esc(f["title"])} <span class="rp">{lvs}</span> {OWNER_SEL.format(fk=f["featkey"])}</td></tr>')
            for c in f['cases']:
                if UID_MAP:
                    _u = UID_MAP.get(c['id'])
                    if _u is None:
                        while uid in _used:
                            uid += 1
                        _u = uid
                        _used.add(_u)
                        print(f"new uid tc-{_u} -> {c['id']} (เพิ่มลง uid_map ของ module ด้วย)")
                    rows.append(case_html(c, _u, e['key'], short, e.get('jira')))
                else:
                    rows.append(case_html(c, uid, e['key'], short, e.get('jira')))
                    uid += 1
                total += 1
                counts[c['prio']] += 1
                kind_counts[c['kind']] += 1
                if not c.get('ui', True):
                    noui_n += 1
                if c.get('level') == 'e2e':
                    e2e_n += 1
                if c.get('live'):
                    live_n += 1
    ui_n = total - e2e_n
    # ชีตที่มีเคสระดับ API (level='api') เรียกส่วนที่ไม่ใช่ E2E ว่า API แทน UI
    lv_word = 'API' if any(c.get('level') == 'api' for e in EPICS for f in e['feats'] for c in f['cases']) else 'UI'
    kind_pill = ' · '.join(f'{k.capitalize()} {kind_counts[k]}' for k in KINDS)
    kind_chips = ''.join(f'<button class="fchip" data-f="kind" data-v="{k}" title="{esc(v[1])}">{v[0]} ({kind_counts[k]})</button>' for k, v in KINDS.items())

    ui_row = ''
    if noui_n:
        ui_row = (f'''    <div class="row"><label>สถานะ UI</label>
      <button class="fchip" data-f="ui" data-v="yes">✅ พร้อมเทส ({total - noui_n})</button>
      <button class="fchip" data-f="ui" data-v="no">{NOUI_BADGE} ({noui_n})</button>
      <button class="clearbtn" data-clear="ui">✕</button>
    </div>
''')
    noui_pill = f'<span class="pill">{NOUI_BADGE} {noui_n} · พร้อมเทส {total - noui_n}</span>' if noui_n else ''
    live_pill = f'<span class="pill">🔴 ไลฟ์จริง {live_n} · ไม่ต้องไลฟ์ {total - live_n}</span>' if live_n else ''
    # META['noui_ready'] = True: เคส ui=False เทสได้เลย (ไม่ใช่ "ยังไม่มีหน้าจอ") → ไม่โชว์ "พร้อมเทส N" / ตัวกรองสถานะ UI
    if META.get('noui_ready'):
        ui_row = ''
        noui_pill = f'<span class="pill">{NOUI_BADGE} {noui_n}</span>' if noui_n else ''
    header = f'''
<header class="top">
  <h1>{META['emoji']} {TITLE}</h1>
  <div class="sub">{META['sub']}</div>
  <div class="meta">
    <span class="pill">{ui_n} เคส + E2E {e2e_n} = {total}</span>
    <span class="pill">{META['groups_label']}</span>
    <span class="pill">{lv_word} + E2E · manual</span>{live_pill}{noui_pill}
    <span class="pill">P0 {counts['P0']} · P1 {counts['P1']} · P2 {counts['P2']}</span>
    <span class="pill">ประเภท: {kind_pill}</span>
  </div>
</header>

<div class="wrap">

  <div class="note-box">{META["note"]}</div>

  <div class="runsum">
    <h3>📊 สรุปผล Manual Test</h3>
    <div class="sumchips">
      <span class="cnt pass">PASS <b id="sum-pass">0</b></span>
      <span class="cnt fail">FAIL <b id="sum-fail">0</b></span>
      <span class="cnt hold">HOLD <b id="sum-hold">0</b></span>
      <span class="cnt block">BLOCKED <b id="sum-block">0</b></span>
      <span class="cnt skip">SKIP <b id="sum-skip">0</b></span>
      <span class="cnt pending">รอเทส <b id="sum-pending">{total}</b></span>
    </div>
    <div class="progress"><div id="sumbar" class="progressbar" style="width:0%"></div></div>
    <div class="hint" id="sumpct" style="margin-top:5px">0% ทดสอบแล้ว (0/{total})</div>
  </div>

  <div class="toolbar">
    <button class="btn" onclick="toggleAll(true)">▸ กางทั้งหมด</button>
    <button class="btn" onclick="toggleAll(false)">▾ ยุบทั้งหมด</button>
    <span class="hint">💡 คลิกแถว → ดู Steps / Expected (UI only)</span>
    <span style="margin-left:auto;display:flex;gap:8px;align-items:center;flex-wrap:wrap">
      <span id="save-status" class="hint" style="white-space: nowrap; color: var(--muted);">✓ ตรงกับ GitHub</span>
      <label class="hint" style="display:flex;gap:4px;align-items:center;white-space:nowrap;cursor:pointer" title="บันทึกขึ้น GitHub อัตโนมัติหลังหยุดแก้ ~5 วินาที"><input type="checkbox" id="chk-autosave" checked=""> auto-save</label>
      <button class="btn" id="btn-token" title="ใส่/เปลี่ยน GitHub token (ถ้าเซฟไม่ขึ้น/token เสีย กดอันนี้)">🔑 Token</button>
      <button class="btn" id="btn-refresh" title="ดึงผลล่าสุดจาก GitHub มา merge (ไม่ต้อง reload)">🔄 ดึงล่าสุด</button>
      <button class="btn primary" id="btn-publish" style="">☁️ บันทึกขึ้น GitHub</button>
      <button class="btn" id="btn-save-file" title="ดาวน์โหลด HTML ไว้ใช้ offline">💾 ดาวน์โหลด</button>
      <button class="btn" style="color:var(--fail)" id="btn-reset">🗑 ล้างผล</button>
    </span>
  </div>

  <div class="filters">
    <div class="row"><label>กลุ่ม</label>
      {''.join(chips)}
      <button class="clearbtn" data-clear="feat">✕</button>
    </div>
    <div class="row"><label>ประเภท</label>
      {kind_chips}
      <button class="clearbtn" data-clear="kind">✕</button>
    </div>
{ui_row}    <div class="row"><label>Priority</label>
      <button class="fchip" data-f="prio" data-v="P0">P0</button>
      <button class="fchip" data-f="prio" data-v="P1">P1</button>
      <button class="fchip" data-f="prio" data-v="P2">P2</button>
      <button class="clearbtn" data-clear="prio">✕</button>
    </div>
    <div class="row"><label>สถานะ</label>
      <button class="fchip" data-f="status" data-v="pass">✅ PASS</button>
      <button class="fchip" data-f="status" data-v="fail">❌ FAIL</button>
      <button class="fchip" data-f="status" data-v="hold">⏸ HOLD</button>
      <button class="fchip" data-f="status" data-v="block">🚫 BLOCKED</button>
      <button class="fchip" data-f="status" data-v="skip">⏭ SKIP</button>
      <button class="fchip" data-f="status" data-v="pending">⏳ รอเทส</button>
      <button class="clearbtn" data-clear="status">✕</button>
    </div>
  </div>

  <div class="tablewrap">
  <table class="tc" id="main-table">
    <thead><tr><th style="width:22px"></th><th style="width:130px">TC ID</th><th>Test Case</th><th style="width:74px">Level</th><th style="width:55px">Pri</th><th style="width:80px">Status</th><th style="width:120px">Jira</th></tr></thead>
    <tbody>
'''
    footer = f'''
</tbody>
  </table>
  </div>

</div>
<footer>{TITLE} · {ui_n} {lv_word} + {e2e_n} E2E = {total} TCs · {META['footer']}</footer>

'''
    extra_css = EXTRA_CSS + (EPIC_TAG_CSS if any(e.get('jira') for e in EPICS) else '')
    out = (css + extra_css + '</style>\n</head>\n<body>\n'
           f'<a id="hub-back-btn" href="{BACK}" title="{BACK_TITLE}" style="position:fixed;top:12px;right:14px;z-index:99999;display:inline-flex;align-items:center;gap:7px;padding:10px 18px;border-radius:999px;background:#ffffff;color:#1e3a8a;font-size:14px;font-weight:800;text-decoration:none;box-shadow:0 4px 16px rgba(0,0,0,.35);border:2px solid #1e3a8a;font-family:\'Segoe UI\',\'Sarabun\',system-ui,sans-serif">{BACK_LABEL}</a>\n\n\n'
           f'<script id="store-data" type="application/json">\n{store}\n</script>\n'
           + header + '\n'.join(rows) + footer + js)
    if META.get('script_col'):
        out = add_script_col(out)
    if META.get('os_cols'):
        out = add_os_cols(out)
    return out, dict(total=total, ui=ui_n, e2e=e2e_n, noui=noui_n, prio=counts, kind=kind_counts)

if __name__ == '__main__':
    html_out, stats = build()
    print(json.dumps(stats, ensure_ascii=False))
    if '--check' in sys.argv:
        sys.exit(0)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html_out, encoding='utf-8')
    print('wrote', OUT.relative_to(ROOT), len(html_out), 'bytes')
