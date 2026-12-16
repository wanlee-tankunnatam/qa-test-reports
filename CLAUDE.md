# qa-test-reports — คู่มือเขียน/แก้ Test Case (บังคับ)

repo นี้เก็บรายงาน manual test case (UI) ของทุกโปรเจกต์ไว้ใต้ `projects/<proj>/reports/`
(บางชุดของ takra-rerun อยู่ `projects/takra-rerun/2026/07/reports/`)

**ทุกครั้งที่สร้าง/แก้ Test Case** ให้ทำตาม 3 ชั้นนี้เสมอ:
ชั้น 1 กติกากลาง (ใช้ทุกโปรเจกต์) · ชั้น 2 ตารางต่อโปรเจกต์ (path ต่างกัน) · ชั้น 3 scope ราย task

---

## ชั้น 1 — กติกากลาง (ทุกโปรเจกต์ ทุกเคส)

### Test Steps = Steps to Reproduce (self-contained)
- ทุกเคสเริ่มจากต้นเสมอ: `เปิดแอป → เข้าสู่ระบบ(บัญชี UAT) → ไปที่เมนู/หน้า "…" → ลงมือทำ`
- ห้ามเริ่มกลางทาง (ห้ามขึ้นต้นด้วย action ลอยๆ เช่น "กดปุ่มเพิ่ม") — ห้ามฝากทางเข้าไว้ใน Precondition
- เป็นภาษาคน อ่านแล้วทำตามได้จริง ไม่ใช่ศัพท์เทคนิค
- **รวม step ย่อยสั้นๆ เป็นประโยคเดียวธรรมชาติ** (ทั้งเคส ~3–6 steps)
- ปิดท้ายด้วย step สังเกตผล ถ้า step สุดท้ายยังเป็น action (เช่น "สังเกตว่ารายการใหม่ขึ้นในตาราง")

### คำศัพท์ UI — ลอกจริง ห้ามคิดเอง
- ชื่อปุ่ม/เมนู/แท็บ/ข้อความ/ป้าย ต้องลอก **คำจริงจากแหล่งในชั้น 2** ใส่ในเครื่องหมายคำพูด "…"
- ห้ามแปลจาก en เอง ห้ามแต่งคำเอง
- หา UI จริง/คีย์ข้อความไม่เจอ → บอกว่า "ไม่พบใน UI" คงของเดิมไว้ อย่าเดา

### Expected Result — อ้างเอกสาร
- เขียนให้ตรงกับ Test Steps ล่าสุด และวัดผลได้ (สังเกตเห็นจริงบนจอ)
- ยึดพฤติกรรมตาม **เอกสารสเปก** ไม่ใช่เดาจากโค้ด
- ปิดท้ายด้วยที่มา เช่น `ที่มา: Epic X · Story Y.Z · FRnn`

### ขอบเขตเนื้อหา
- **UI เท่านั้น** — ไม่แตะ backend/API/ฐานข้อมูล/โครงสร้างภายใน
- ก่อนเขียน/แก้ ต้องเปิดโค้ด UI จริงดู flow ก่อนเสมอ

### เขียนให้อ่านง่าย (ผู้ใช้สั่ง 5 พ.ย. 2026 — ใช้กับทุกชีต)
ต้นแบบ: ชีต radar TKRD-520 (`tools/build/takra-radar-ci-sources/cases.json` · commit 12a3db32) — ผู้ใช้บอกว่าแบบเดิมที่ยาวและเต็มไปด้วยศัพท์ระบบ "อ่านเข้าใจยากมาก"
- **ของที่ซ้ำทุกเคสใส่หัวชีต (META note) ที่เดียว** — URL · วิธีล็อกอิน (เช่น Cloudflare Access) · รุ่น/commit ที่ต้อง deploy · บัญชีที่ห้ามใช้ · ข้อห้าม (PROD ฯลฯ) · คำเตือนที่ใช้ทั้งชีต (เช่น ชื่อหน้าระบบภายนอกยังไม่ได้เทียบจอจริง) → ห้ามแปะซ้ำใน Precondition / Steps / Note ของแต่ละเคส
- **ตั้งชื่อตัวละครครั้งเดียวที่หัวชีต** แล้วใช้ทั้งชีต เช่น `A = ผู้ชวน · B = เพื่อนที่ A ชวน · แอดมิน = …` — ไม่ต้องอธิบายบัญชียาวๆ ซ้ำทุกเคส
- **ขั้นแรกสั้น:** `เปิดเว็บ <แอป> (UAT) แล้วเข้าสู่ระบบด้วยบัญชี<ตัวละคร> ไปที่เมนู "…"` — ไม่ใส่ URL ซ้ำ · ข้อความยาวบนจอ (เช่นข้อความช่องติ๊กยอมรับ) ลอกแค่ต้นประโยคแล้วต่อ "…"
- **ชื่อเคสสั้น ~1 บรรทัด:** `<ทำอะไร> → <ผลหลัก>` · ไม่ขึ้นต้นด้วย "Full loop:" / "Negative:" (มีคอลัมน์ประเภทอยู่แล้ว) · ไม่ยัดรายการหน้าที่ตรวจไว้ในวงเล็บ
- **Expected เป็นภาษาคน ไม่ใช้ชื่อฟิลด์ระบบ** — เขียน "มี order ของสลิปนี้ 1 รายการ · ผู้ชวนเป็น A · ยอดเงินเท่าราคาในสลิป" ไม่ใช่ "external_order_id = … · gross_amount = …" · ไม่ใส่ชื่อคิว/ชื่อ event/ชื่อไฟล์โค้ด
- **ที่มา (src) สั้น:** `ที่มา: Epic X Story Y · เคสกลาง TC-…` — ไม่ต้องไล่ชื่อไฟล์ th-*.ts / ชื่อคิว / commit ในทุกเคส (บอกแหล่งคำ UI ครั้งเดียวที่หัวชีต)
- **Note เฉพาะของเคสนั้น** (เกณฑ์ FAIL · ใช้ต่อในเคสไหน · ล้างข้อมูลหลังเทส) — สั้น 1–2 ประโยค
- **หัวกลุ่ม (feat title) ขึ้นต้นด้วยตัวอักษรกลุ่ม** อ่านแล้วรู้ทันทีว่าทดสอบอะไร เช่น `E · ระบบ aff ล่ม`
- ทำ step ที่ใช้ซ้ำเป็นตัวแปร/ฟังก์ชันในตัวสร้างเคส (เช่น `web(who)` · `AFF` · `VERIFY`) ให้ถ้อยคำเหมือนกันทั้งชีต
- เป้าหมายความยาว: steps รวม ~250–600 ตัวอักษรต่อเคส (เดิมที่อ่านยาก ~1,000)
- **ภาษาง่าย** (ผู้ใช้สั่ง 1 ธ.ค. 2026 — ชีต TKRD-612 อ่านแล้ว "งง"): คำนอกเครื่องหมายคำพูดเป็นภาษาพูด ห้ามศัพท์ dev/Jira (ค่าสด · ดึง · รอบ · คิว · popup · คอลัมน์ · แถบแท็บ · เบื้องหลัง · throttle) · บอกตำแหน่งบนจอ · Expected 1 ข้อ = 1 สิ่งที่ตาเห็น · ข้อ "ไม่มีอะไรเกิดขึ้น" ต้องบอกว่าดูตรงไหน · คำที่ใช้บ่อยอธิบายครั้งเดียวในหัวชีต "📖 คำในชีต" — ตารางคำแทนอยู่ใน skill `qa-cases` · ต้นแบบ `tools/build/radar_live_check_cases.py`

---

## ชั้น 2 — ตารางต่อโปรเจกต์ (เลือกตามโปรเจกต์ของรายงานที่กำลังทำ)

| โปรเจกต์ | โค้ด (repo) | UI source | คำ UI จริงมาจาก | เอกสาร (`_bmad-output/planning-artifacts/`) |
|---|---|---|---|---|
| **takra-ai** | `/Users/ice/Documents/rf/takra-ai` | `apps/web/src` | **i18n** — `apps/web/src/i18n/locales/th/*.ts` (namespace: auth · live · liveRoom · products · settings · studio · schedule · scripts · pages · pagesLive · home · entitlement · voices · avatars …) | `epics.md` · `epics-mvp2.md` · `prd.md` |
| **takra-rerun** | `/Users/ice/Documents/rf/takra-rerun` | `web/src` | **ฝังไทยในโค้ด** — grep คำใน `web/src/features/**` (ไม่มี i18n) | `epics.md` · `epics-mvp2.md` · `prd.md` |
| **takra-insight** | `/Users/ice/Documents/rf/takra-insight` | `apps/web/src` | **ฝังไทยในโค้ด** — grep คำใน `apps/web/src/**` (ไม่มี i18n) | `epics.md` · `epics-th.md` · `prd.md` · `prd-th.md` (มีเวอร์ชันไทย) |
| **takra-hub** | `/Users/ice/Documents/rf/takra-hub` (local develop ตามหลัง origin มาก — อ่านจาก `origin/develop` ผ่าน worktree/`git show`) | `apps/web/src` | **ฝังไทยในโค้ด** — grep คำใน `apps/web/src/**` (ไม่มี i18n) | ⚠️ อยู่ที่ `docs/` ไม่ใช่ `_bmad-output/planning-artifacts/` — `docs/epics.md` (MVP-1 Epic 1–4) · `docs/epics-mvp2.md` · `docs/prd.md` · เคส UI เดิม `_bmad-output/test-artifacts/case/*/ui.md` · รายงาน generate จาก `tools/build/hub_cases.py` (ดู README) |
| **takra-clip** | `/Users/ice/Documents/rf/takra-clip-main` (repo ของกลาง — โค้ดจริงเป็น submodule ใต้ `apps/`: `takra-clip-service` Go+Postgres · `takra-clip-backoffice` Vue 3 · `takra-clip-extension` · ต้อง `git submodule update --init --recursive` ก่อน) | `apps/takra-clip-backoffice/src` | **i18n** — `apps/takra-clip-backoffice/src/i18n/messages.ts` (`export const th` · ห้ามใช้ข้อความเป็น key ใช้ path เช่น `nav.dashboard`) · แบบ UI ก่อนมีโค้ดอยู่ที่ `design/*.dc.html` (30 ไฟล์) | ⚠️ อยู่ที่ `docs/` — `docs/planning-artifacts/prd/full.md` · `docs/planning-artifacts/architecture/index.md` · `docs/planning-artifacts/flow-01..03` · `docs/epic/ep-01..05` · `docs/implementation-artifacts/` · `docs/test-artifacts/` · `docs/api/index.md` |
| **takra-farm** (TAKRA Post) | `/Users/ice/Documents/rf/takra-farm` (แอปเดสก์ท็อป Tauri 2 · Rust + Vue 3 · ต้องมี `adb` บน PATH) | `src` (Vue 3 + Naive UI) · `src-tauri` (Rust) | **i18n** — `src/i18n/locales/th-TH.yml` (คู่กับ `en.yml`) | ⚠️ อยู่ที่ `docs/` — `docs/prd.md` (Brownfield PRD) · `AUTO-SCHEDULE-SPEC.md` · `CONTENT-DISPATCH.md` · `CONTENT-STUDIO-PRD.md` · `TIKTOK-QUEUE-SYSTEM.md` · `LICENSING.md` |
| **takra-lipsync** (TAKRA Lib-Sync) | `/Users/ice/Documents/other/takra-lib-sync` (repo production `Real-Factory/takra-lib-sync` · branch `develop` → `uat` (QA/RC) → `prod` · **QA อ่านจาก `origin/uat`** · repo POC `poc-local` เลิกใช้แล้ว) | `app/` (Electron) · `web/console/src` (Svelte 5 + TS — หน้า Console) | **ฝังไทยในโค้ด** — grep `app/**` + `web/console/src/**` (ไม่มี i18n · ข้าม `*.test.*`) | ⚠️ อยู่ที่ `_bmad-output/planning-artifacts/` — `prd.md` · `epics.md` (Epic M1 + Jira TLS) · `backlog/epic-1..6` · root `DECISIONS.md` · `CUSTOMER_READY.md` · `INSTALL_GUIDE.md` · `TECH_STACK.md` · `docs/stories/ux-design-stories.md` |
| **takra-radar** (Trendora) | `/Users/ice/Documents/rf/takra-radar` (branch develop · เว็บ trend radar สำหรับนักทำ affiliate ไทย) | `apps/web/src` (React SPA) + ข้อความระบบใน `packages/shared/src/messages/th-*.ts` | **ฝังไทยในโค้ด** — grep `apps/web/src/**` + `packages/shared/src/messages/**` (ไม่มี i18n) | ⚠️ สเปก BMad ถูกถอดจาก tree (2026-08-18) — อ่านผ่าน `git show ac885d7:_bmad-output/planning-artifacts/epics.md` (Epic 1–8) · `prd.md` · story spec `_bmad-output/implementation-artifacts/` · เอกสารปัจจุบันใน `docs/` |

> ก่อนเริ่มทุกครั้ง: ยืนยันว่ากำลังทำ **โปรเจกต์ไหน** แล้วใช้ path จากแถวนั้น — อย่าเอา path ข้ามโปรเจกต์

### ทะเบียนกลาง — path + Jira ของทุกโปรเจกต์ (ไม่ต้องแปะซ้ำทุกครั้ง)

ค่าจริงเก็บเป็นไฟล์เดียวที่ [`tools/project-paths.json`](tools/project-paths.json) (แก้ที่นั่นที่เดียว · เครื่องมือ/สคริปต์อ่านไฟล์นี้ได้เลย)

| โปรเจกต์ | repo โค้ด | Jira key | Jira board timeline | รายงานใน repo นี้ | hub |
|---|---|---|---|---|---|
| **takra-ai** | `/Users/ice/Documents/rf/takra-ai` | `TAKRA` | https://kitdi.atlassian.net/jira/software/projects/TAKRA/boards/1593/timeline | `projects/takra-ai/` | `?project=ai` |
| **takra-rerun** | `/Users/ice/Documents/rf/takra-rerun` | `TAK` | https://kitdi.atlassian.net/jira/software/projects/TAK/boards/1661/timeline | `projects/takra-rerun/` | `?project=rerun` |
| **takra-insight** | `/Users/ice/Documents/rf/takra-insight` | `TI` | https://kitdi.atlassian.net/jira/software/projects/TI/boards/1660/timeline | `projects/takra-insight/` | `?project=insight` |
| **takra-hub** | `/Users/ice/Documents/rf/takra-hub` | `TKH` | https://kitdi.atlassian.net/jira/software/projects/TKH/boards/1733/timeline | `projects/takra-hub/` | `?project=hub` |
| **takra-clip** | `/Users/ice/Documents/rf/takra-clip-main` | `ACL` | https://kitdi.atlassian.net/jira/software/projects/ACL/list | `projects/takra-clip/` | `?project=clip` |
| **takra-farm** | `/Users/ice/Documents/rf/takra-farm` | *ยังไม่พบใน repo* | — | `projects/takra-farm/` | `?project=farm` |
| **takra-lipsync** | `/Users/ice/Documents/other/takra-lib-sync` | `TLS` (เคสชุดแรกจัดกลุ่มตาม epic `RA` ของ POC) | — | `projects/takra-lipsync/` | `?project=lipsync` |
| **takra-radar** | `/Users/ice/Documents/rf/takra-radar` | `TKRD` | https://kitdi.atlassian.net/jira/software/projects/TKRD/ | `projects/takra-radar/` | `?project=radar` |

> **takra-ai คุณภาพไลฟ์รีรัน** (9 ก.ย. 2026) — 15 เคส 3 รอบ อยู่ที่ `tools/build/ai_quality_cases.py` → `python3 tools/build/build_hub_report.py aiquality`
>
> **takra-ai Production smoke** (9 ต.ค. 2026) — 9 โฟลว์หลัก + 1 ครบลูป · 52 เคส P0 คัดจาก `reg_ai_bymenu_oct_cases.py` · prod = branch `production` · URL live.takra.ai / hub.takra.ai · แปลง URL/คำ UAT → production ตอน build · uid เดิม store แยก (`tools/build/ai_prod_smoke_cases.py` → `python3 tools/build/build_hub_report.py aiprod`) — แก้เนื้อเคสที่ชุดหลัก แก้ที่ไฟล์นี้แค่รายชื่อเคส/กติกา prod
>
> **takra-ai แอปเดสก์ท็อป Takra Live (Windows)** (26 ต.ค. 2026) — เอาออกเช้า 2 พ.ย. แล้ว**ใส่กลับ hub บ่ายวันเดียวกันตามที่ผู้ใช้สั่ง** · อัปเดตตาม UI ใหม่ develop @ 21effeba (= uat 3f791497 · แก้ทางเข้า/คำทุกเคส · เพิ่ม 27 · ลบ Q.30 · uid ใหม่ 15158–15184 ใน `_NEW_IDS`) — Electron ที่โหลดเว็บ UAT + ตัวเรนเดอร์อวาตาร์บน GPU ในเครื่อง · โค้ด `apps/desktop/src` (คำในหน้าต่าง/ข้อความ error ของแอปฝังไทยในโค้ด) + หน้าเว็บ `apps/web/src` (คำจาก i18n th) · สเปก = Jira Epic TAKRA-1453 + ใบย่อย (ไม่มีใน epics.md) · 160 เคส (ทดสอบในโปรแกรมเท่านั้น ไม่มีเคสผ่าน URL บนเบราว์เซอร์) A–L + M หลายฉาก/N เพลง/O เสียง/P ตะกร้า/R ตอบคอมเมนต์ + Q คุณภาพไลฟ์ + E2E (ตัด P2 26 ต.ค. · uid ตรึงใน `UID_MAP` · Q = 15087–15102 · M–R = 15103–15134 · Q.17–39 = 15135–15157) · กลุ่ม L/Q/R + เคสออกอากาศของ M–P + E2E ไลฟ์จริง = manual (`tools/build/ai_desktop_cases.py` → `python3 tools/build/build_hub_report.py aidesktop`)
>
> **takra-ai UI ใหม่ แบ่งตามเมนู** (30 ต.ค. 2026) — redesign TAKRA-1500/1586 · โค้ด origin/uat @ d20046bc → อัปเดต 2 พ.ย. ตาม develop @ 60d0d782 (= uat 353b32fa · +12 เคส) · 17 เมนูตามแถบซ้ายใหม่ + เมนู "🎯 คุณภาพไลฟ์" (45 เคสไลฟ์จริงตัดสินจากจอผู้ชม · QAV/QAC/QAR · เกณฑ์ตัวเลขเดียวกับกลุ่ม Q ของ aidesktop เดิม) · 452 เคส P0+P1 (ไม่มี P2) → 2 พ.ย. บ่าย เปลี่ยนให้ทดสอบในโปรแกรม Takra Live ทุกเคส ตัดเคสที่ต้องพิมพ์ URL/ใช้ DevTools บนเบราว์เซอร์ 25 เคส เหลือ 427 · ห้องคุมไลฟ์ระหว่างออกอากาศเปิดจากแอปบนเครื่อง B · ไฟล์ใหม่ (regaimenu เดิมคงไว้พร้อมผล) · เคสเก็บเป็น JSON ต่อกลุ่มที่ `tools/build/takra-ai-bymenu-sources/<CODE>.json` (เมนูเดียวกันแบ่งหลายไฟล์ได้ ตัวรวมต่อชุดให้) · uid ตรึงใน `uid_map.json` (21001–) id ใหม่ได้ uid ต่อท้ายเอง (`tools/build/ai_bymenu_ui_cases.py` → `python3 tools/build/build_hub_report.py aimenu`) — แก้เคสที่ JSON แล้ว build ใหม่ อย่าแก้ HTML ตรงๆ
>
> **takra-rerun แบนเนอร์โปรโมชันจาก Hub** (4 พ.ย. 2026) — TAK-836 · แถบบนหน้า "บัญชีไลฟ์" + หน้า "โปรโมชั่น / อะไรใหม่" · โค้ด develop @ 819183d0 · full loop เริ่มที่ Hub · happy path อย่างเดียว 6 เคส (สั่ง 4 พ.ย.) · os_cols · เคสที่ `tools/build/takra-rerun-banner-sources/cases.json` · uid 22501– (`tools/build/rerun_banner_cases.py` → `python3 tools/build/build_hub_report.py rerunbanner`) · ฝั่ง live เป็นชีตแยก ↓
>
> **takra-rerun เชื่อมเพจ Facebook (Epic 42)** (13 พ.ย. 2026) — TAK-902 · ใบลูก TAK-904–910 · 956–964 · โค้ด develop @ ba079ef5 (ยังไม่อยู่ใน uat-v0.1.73) · คัดจากเคสกลางในรีโป takra-rerun `_bmad-output/test-artifacts/case/facebook-page-connect/test-case.md` (102 TC ทุก level) เอาเฉพาะที่ทำบนจอได้ P0+P1 = 39 เคส · A flag/ไม่มีสวิตช์ · B ข้อควรรู้ 5 ข้อ · C ล็อกอิน+เลือกเพจ · D การ์ด+ผู้ติดตาม · E สิทธิ์ถูกถอน+เชื่อมเพจใหม่ · F TikTok ไม่กระทบ · G รายงานปัญหาไม่มีความลับ · ตัวละคร FB-A/B/C · P1/P2/P3 · WS1/WS2 อยู่หัวชีต · ไม่มีเคสไลฟ์บนเพจ (Epic 43) · os_cols · เคสเขียนเป็น Python ในโมดูล (ถ้อยคำซ้ำ `APP` · `login()`) · uid 23501– ตรึงใน `takra-rerun-facebook-sources/uid_map.json` (`tools/build/rerun_facebook_cases.py` → `python3 tools/build/build_hub_report.py rerunfb`)
>
> **takra-ai แบนเนอร์โปรโมชันจาก Hub บนแดชบอร์ด** (4 พ.ย. 2026) — TAKRA-1492/1596 · ชีตแยกตามที่ผู้ใช้สั่ง (ย้ายออกจาก aimenu TC-DASH-H — uid 21453– ในชุด aimenu เลิกใช้) · full loop เริ่มที่ Hub → แอป Takra Live (Windows) · happy path 4 เคส TC-BN-A.1–B.2 · เคสที่ `tools/build/takra-ai-banner-sources/cases.json` · uid 22601– (`tools/build/ai_banner_cases.py` → `python3 tools/build/build_hub_report.py aibanner`)
>
> **takra-ai ฟีเจอร์ใหม่ พ.ย. แบบ User Journey** (16 พ.ย. 2026) — ผู้ใช้วางรายการฟีเจอร์แล้วเลือก "User journey" · โค้ด uat @ 65cef7c5 · 8 กลุ่ม 18 เคส (P0 10 · P1 8) ทดสอบในโปรแกรม Takra Live · A สลับ/แทรกฉาก + พื้นหลัง (TAKRA-1514) · B ยอดขาย TikTok Shop (1515) · C Telegram (1516) · D หน้าการใช้งาน + เพดานแพ็กเกจจาก Hub + โคลนเสียงไม่จำกัด (1731 · 1732 · 598) · E ส่งข้อความให้อวาตาร์พูด + สถานะอ่าน (1720 · 1722 · 1723) · F อัปเดตแอปไม่รบกวนไลฟ์ (1655 · 1745 · ต้องนัด dev ปล่อยรุ่นบนช่อง UAT) · G ลากครอบคำเพิ่มคำอ่าน (1717 · 1718) · H ซ้อมถาม-ตอบ (1513) · ตัวละคร เจ้าของ/TT-A/TT-B/ผู้ชม/ร่าง R1 อยู่หัวชีต · Expected ยึด AC ใน Jira (จุดที่โค้ดไม่ตรง AC บอกใน note) · เคสเขียนเป็น Python ในโมดูล (`APP` · `golive()`) · uid 23601– ตรึงใน `takra-ai-features-nov-sources/uid_map.json` (`tools/build/ai_features_nov_cases.py` → `python3 tools/build/build_hub_report.py aifeatnov`)
>
> **takra-rerun คุณภาพ/ประสิทธิภาพการไลฟ์รีรัน** (9 ก.ย. 2026) — 14 เคส 3 รอบ อยู่ที่ `tools/build/rerun_quality_cases.py` → `python3 tools/build/build_hub_report.py rerunquality`
>
> **takra-insight Live Readiness** (9 ก.ย. 2026) — เคสคุณภาพข้าม epic 33 เคส 8 มิติ อยู่ที่ `tools/build/insight_live_readiness_cases.py` → `python3 tools/build/build_hub_report.py lrready`
>
> **takra-insight MVP-2 Epic 4 + Epic 6** (9 ก.ย. 2026) — เคสอยู่ที่ `tools/build/insight_mvp2_e46_cases.py` → `python3 tools/build/build_hub_report.py insighte46` (แก้ที่ไฟล์ cases แล้ว build ใหม่ อย่าแก้ HTML ตรง ๆ)
>
> **takra-insight ฟีเจอร์ใหม่ พ.ย.** (3 พ.ย. 2026) — 5 ฟีเจอร์: ไลฟ์ Shopee (TI-681) · วิเคราะห์คลิป (TI-668) · แจ้งเตือน Telegram (TI-701) · เสียงไลฟ์หาย > 20 วิ (TI-699 · owner ปรับกรณีไม่มีสัญญาณเป็น 25 วิ) · จับคำหยาบ/คำต้องห้าม/ชวนออกนอก TikTok (TI-704) · โค้ด develop @ 74e035fc · 139 เคส P0+P1 · os_cols · เคสเก็บเป็น JSON ต่อฟีเจอร์ที่ `tools/build/takra-insight-m3-sources/<CODE>.json` (SHP · CLP · TG · AUD · WRD) · uid ตรึงใน `uid_map.json` (22001–) (`tools/build/insight_m3_features_cases.py` → `python3 tools/build/build_hub_report.py insightm3`) — แก้เคสที่ JSON แล้ว build ใหม่ อย่าแก้ HTML ตรงๆ
>
> **takra-insight UI ใหม่ พ.ย.** (10 พ.ย. 2026) — re-design PR #834 (TI-700 วิเคราะห์ย้อนหลัง · TI-713 คลิป · TI-714 ตั้งค่ารวมหน้าเดียว/Telegram/ป้ายสถานะไลฟ์) + TI-717 แท็ก · TI-740 · TI-741 เสียงที่อัดไว้ · โค้ด uat @ 0d937314 · ชีตแยก (ชีตฟีเจอร์ใหม่ พ.ย. ไม่แก้) · **ผู้ใช้สั่ง "เอาที่เป็นจอร์นี่" → user journey 15 เคส แล้วสั่ง "แยกชีตตามกลุ่ม" → 3 ชีต** `takra-insight-ui-journey-{clip|past-tags|alerts-settings}-nov-…` (ไฟล์รวมเดิม `…-ui-redesign-nov-…` เหลือเป็นหน้าลิงก์ไป 3 ชีต) (`TC-JRN-A/B/C` · ไฟล์ `J-*.json`) · เคสย่อยรอบแรก 122 เคส (`PAST/TAG/CLIP/SET/ALRT.json`) เก็บไว้เป็นวัตถุดิบ — ขึ้นชีตเฉพาะตัวที่มีผลใน store แล้ว (กลุ่ม Z ในชีต B · เช็กทุก build) · os_cols · เคสที่ `tools/build/takra-insight-ui-nov-sources/` · uid ตรึงใน `uid_map.json` (23101–) (`tools/build/insight_ui_nov_cases.py` → `python3 tools/build/build_hub_report.py insightuiclip | insightuipast | insightuialert`) — แก้เคสที่ JSON แล้ว build ใหม่ อย่าแก้ HTML ตรงๆ
>
> **takra-lipsync** เข้าทะเบียน 14 ก.ย. 2026 · **ย้าย repo เป็น `takra-lib-sync` (production) วันเดียวกัน** — เคสชุดแรกเขียนจาก POC `poc-local` @ `fcfba85` ยังไม่ได้เทียบคำกับ repo ใหม่ · รายงานชุดแรก Desktop UI 69 เคส (37 เคสหน้า Console ติดป้าย "🔎 คำ UI รอยืนยัน") (`tools/build/lipsync_cases.py` → `python3 tools/build/build_hub_report.py lipsync`)
>
> **takra-lipsync P0 ตามแอปปัจจุบัน** (18 พ.ย. 2026) — ผู้ใช้สั่ง "ทำ test case takra-lipsync p0" · ชีตใหม่จากโค้ด takra-lib-sync origin/uat @ c9111736 (แอป 0.2.38) · ชีต ก.ย. (POC) คงไว้ ไม่แก้ · 37 เคส P0 → ผู้ใช้สั่ง "เพิ่ม p1" วันเดียวกัน +40 เคส P1 (ไฟล์ `*-P1.json` · id ต่อจาก P0 ในกลุ่ม · uid 23738–) รวม 77 · 10 กลุ่มตามหน้าในแถบซ้าย (A ติดตั้ง · B อัปเดต · C หน้าแรก/คีย์/ค่าใช้จ่าย · D หน้าของฉัน · E เสียงของฉัน · F บทพูด · G สินค้า+ข้อมูลร้าน · H คำอ่าน+คำห้ามพูด · I เตรียมไลฟ์/โหมดไลฟ์ · J คอมเมนต์ & TikTok) · ไลฟ์จริง 10 เคส ติดป้าย 🔴 · ผังหน้าอ้าง `_bmad-output/qa/feature-map.md` ในรีโป · Expected ยึด epics.md (Jira TLS) · เคส JSON ต่อชุดกลุ่มที่ `tools/build/takra-lipsync-p0-sources/*.json` (มีช่อง evidence = file:line ของคำ UI ไว้ตรวจ ไม่ขึ้นชีต) · uid 23701– ตรึงใน `uid_map.json` (`tools/build/lipsync_p0_cases.py` → `python3 tools/build/build_hub_report.py lipsyncp0`)
>
> **takra-farm** เข้าทะเบียน 7 ก.ย. 2026 · รายงานชุดแรก Desktop UI 59 เคส (ยังไม่รวม license — ยังไม่มีในรอบนี้) (`tools/build/farm_cases.py` → `python3 tools/build/build_hub_report.py farm`)
>
> **takra-clip** เข้าทะเบียน 7 ก.ย. 2026 · รายงานชุดแรกคือ Back Office UI 70 เคส (`tools/build/clip_bo_cases.py` → `python3 tools/build/build_hub_report.py clipbo`) — แก้เคสที่ไฟล์ cases แล้ว build ใหม่ อย่าแก้ HTML ตรง ๆ
>
> **takra-clip · Takra Clip Cut (แอปเดสก์ท็อป)** (9 ต.ค. 2026) — โค้ดอยู่คนละ repo กับ takra-clip-main: `Real-Factory/takra-clip-editor` (Electron + Vue · คำ UI ไทยรวมที่ `packages/i18n/src/catalog/th.ts` · รุ่น 1.0.0 = `855862b`) · รายงาน E2E 191 เคส 14 หมวด (A–N) แปลงจากเอกสาร "Takra Clip Cut 1.0.0 — E2E Test Cases" (8 ต.ค.) · ID คง `TC-<หมวด>-NN` · Priority เอกสาร P1/P2/P3 → hub P0/P1/P2 · 💰 = เสียเงินจริง · B01–B23 อยู่ในบรรทัดที่มา (`tools/build/clip_cut_cases.py` → `python3 tools/build/build_hub_report.py clipcut`) — แก้เคสที่ไฟล์ cases แล้ว build ใหม่ อย่าแก้ HTML ตรง ๆ
>
> **takra-radar (Trendora)** เข้าทะเบียน 15 ก.ย. 2026 · รายงานชุดแรก Web UI 120 เคส (เฉพาะ P0+P1) แยก 2 ระบบ ลูกค้า (กลุ่ม A–H) + แอดมิน (กลุ่ม ADM) · UAT = uat.trendora.watch · uid ตรึงด้วย `takra-radar-sources/uid_map.json` (จัดกลุ่มใหม่ได้โดยผลเทสไม่หลุด) (`tools/build/radar_cases.py` โหลดจาก `tools/build/takra-radar-sources/*.json` → `python3 tools/build/build_hub_report.py radar`) — แก้เคสที่ JSON แล้ว build ใหม่ อย่าแก้ HTML ตรงๆ · ✅ แคตตาล็อกย้ายไป ClickHouse แล้ว (ยืนยัน 18 ก.ย. 2026) — เงื่อนไข TKRD-161 ปิดแล้ว เหลือจับตาค่าคอม (TKRD-165 To Do)
>
> **takra-radar ค่าคอมชวนเพื่อน + ขอข้อมูลใหม่ หลังแก้ TKRD-520** (5 พ.ย. 2026) — เขียนใหม่ให้อ่านง่ายตามที่ผู้ใช้บอก (ตัวละคร A/B/E + ข้อมูลที่ซ้ำย้ายขึ้นหัวชีต · ไม่ใส่ชื่อฟิลด์ระบบใน Expected) — ผู้ใช้สั่ง: UI เท่านั้น · full loop ต้องไปถึงระบบ aff (Realfactory UAT) และเช็คฝั่ง aff ว่าส่งถูกต้อง + ระบุเมนูที่กระทบ (อยู่ใน note ของชีต) · 8 เคส: happy P0 TC-Q-A.1 ส่งยอดขาย · A.2 คืนเงิน · B.1 ขอข้อมูลใหม่ + negative P1 A.3–A.6 (ไม่ควรส่ง → ต้องไม่มี order บน aff) · B.2 ขอซ้ำถูกปฏิเสธ + หาบั๊ก UI C (หน้าต่างสลิป/ทดสอบการเชื่อมต่อ) · D (ดูค่าคอม/ขอข้อมูลใหม่ ออฟไลน์ รีโหลด 20 ครั้ง/วัน มือถือ) · E (aff ล่ม — ต้องนัด dev ปิด Realfactory UAT) · F อัปไลน์/ดาวน์ไลน์ตอนสมัครสมาชิก (TKRD-417 sponsor · 8 เคส) · รวม 27 เคส · ชื่อหน้าฝั่ง Realfactory (Orders · Audit Log) อ้างจากเคสกลาง radar `docs/test-artifacts/case/partner-delivery/fullloop-e2e.md` (ไม่มีโค้ด Realfactory ในเครื่อง) · เคสที่ `tools/build/takra-radar-ci-sources/cases.json` · uid 22701– (`tools/build/radar_ci_cases.py` → `python3 tools/build/build_hub_report.py radarci`)
>
> **takra-radar ตรวจสลิปอัตโนมัติด้วย GoSaaS** (10 พ.ย. 2026) — TKRD-532 · โค้ด uat @ 4674d2c0 (PR #425 ตรวจ+แสดงผล · #426 อนุมัติอัตโนมัติ+Telegram · #434 ป้ายในคิว) · สวิตช์ "ส่งสลิปไปตรวจ" / "อนุมัติอัตโนมัติ" ในเมนูแอดมิน "ตรวจสลิปอัตโนมัติ" · 16 เคส (P0 6 · P1 10) A สวิตช์ · B ตรวจอย่างเดียว · C อนุมัติอัตโนมัติ · D CSV · ผล "ผ่าน" ต้องใช้สลิปโอนเงินจริงใบใหม่ (5 ใบ · เสียเครดิต GoSaaS) · ป้าย ไม่พบรายการ/ตรวจไม่สำเร็จ ทำบนจอไม่ได้ · เคสที่ `tools/build/takra-radar-slipverify-sources/cases.json` · uid 23001– (`tools/build/radar_slip_verify_cases.py` → `python3 tools/build/build_hub_report.py radarslip`)
>
> **takra-radar ฟอร์มขอใบเสร็จ / ใบกำกับภาษี** (12 พ.ย. 2026) — TKRD-579 ช่องบังคับกรอก (ตั๋วยัง To Do ตอนออกแบบ · คำลอกจาก develop @ ff123368 · ตัวเครื่องหมายบังคับยังไม่มีในโค้ด) · 10 เคส (P0 4 · P1 6) A หน้าชำระเงิน · B หน้าต่างขอใบเสร็จจากประวัติ · ชีตตั้งชื่อตามฟีเจอร์ ใบที่เกี่ยวกัน (เช่น TKRD-576) เพิ่มเป็นกลุ่มใหม่ได้ · เคสที่ `tools/build/takra-radar-receiptform-sources/cases.json` · uid 23401– (`tools/build/radar_receipt_form_cases.py` → `python3 tools/build/build_hub_report.py radarreceipt`)
>
> **takra-radar ส่วนขยาย Chrome ค่าคอมสด (PoC)** (9 พ.ย. 2026) — Epic TKRD-563 · โค้ด origin/uat @ e93cb4ed · ส่วนขยาย 0.4.36 · แปลงจากเคสกลาง radar `docs/test-artifacts/case/chrome-extension/` (55 TC) เอาเฉพาะที่เทสบนจอได้ 36 เคส (ui 33 + fullloop EX.1-F01 · EX.3-F01 · EX.5-F01) · ไม่เอาขึ้น: api 14 + fullloop EX.6-F01–F05 (DevTools/ฐานข้อมูล/warehouse) · P0 14 · P1 18 · P2 4 · กลุ่ม A ติดตั้ง · B เชื่อมต่อ · C ค่าคอมบนหน้าสินค้า · D ข้อมูล Takra/เช็คจอ · E เช็คหลายสินค้า · F ดูไลฟ์บนเว็บ · id TC-EX-<กลุ่ม>.<n> อ้างเคสกลาง TC-EX.n-Unn ในบรรทัดที่มา · คำ UI จาก `apps/extension/*` + `packages/shared/src/messages/th-extension.ts` · เคสเขียนเป็น Python ในโมดูล (ถ้อยคำซ้ำเป็นฟังก์ชัน `web()` · `shop()` · `POPUP`) · uid 22801– ตรึงใน `takra-radar-ext-sources/uid_map.json` (`tools/build/radar_ext_cases.py` → `python3 tools/build/build_hub_report.py radarext`)
>
> **takra-radar เช็คค่าคอมสด + เช็คจอสด จากตารางสินค้า** (1 ธ.ค. 2026) — TKRD-612 (Story ใต้ Epic TKRD-563) · โค้ด origin/uat @ c1b858ff · ส่วนขยาย 0.4.39 · ขอบเขตตาม description ฉบับแก้หลังขึ้น UAT + comment 57211/57215 · 33 เคส (P0 13 · P1 20) · A ส่วนขยาย+เวลาพักต่อแท็บ · B ทีละแถว 4 หน้า (ค้นหา · สินค้าขายดีและมาแรง · สินค้าที่บันทึกไว้ · เช็คจอจากลิงก์สินค้า) · C หลายแถว (หน้าต่างยืนยัน · ความคืบหน้า · หยุด · ขอบ 30/31 ชิ้น) · D เช็คจอสด + "เช็คจอ + ค่าคอม" · E ป้ายเวลา/จำค่าสด 1 ชม./CSV · F ส่วนขยาย/บัญชียังไม่พร้อม · G มือถือ/เบราว์เซอร์อื่น + เลื่อนหน้า · ไม่เอาขึ้น: ค่าเข้า dw · ส่วนขยายปฏิเสธ origin อื่น · คำ UI จาก `th-live-commission.ts` · เคสเขียนเป็น Python ในโมดูล (`web()` · `SEARCH` · `ROW_LC`) · uid 23801– ตรึงใน `takra-radar-livecheck-sources/uid_map.json` (`tools/build/radar_live_check_cases.py` → `python3 tools/build/build_hub_report.py radarlive`)
>
> **takra-radar เช็คค่าคอมสด เคสเพิ่ม + หาบั๊ก** (2 ธ.ค. 2026) — ผู้ใช้สั่ง "ทำอีกไฟล์ เทสละเอียดกว่านี้ และเพิ่มเคสนอกเอกสารเพื่อหาบั๊ก" แล้วสั่ง "อันไหนที่มีในชีตเก่าเอาออก" → **เหลือแต่เคสที่ชีต radarlive ไม่มี 38 เคส + เพิ่มจุดตรวจที่ชีตเก่าไม่มี 3 เคส (D.3 · E.2 · F.2) = 41 เคส (P1 29 · P2 12) เทสคู่กัน · ห้ามแก้ชีตเก่า (ผู้ใช้สั่ง)** · ชีตแยก (ชีต 1 ธ.ค. ไม่แก้) · โค้ด origin/uat @ db0e2171 · ส่วนขยาย 0.4.42 (รวม TKRD-618 เวลาพักเปลี่ยนกลางทาง · TKRD-621 ราคาบน Shopee หลังเช็ค) · A–G = เรื่องในเอกสารที่ชีตเดิมไม่มี · H/I/J 🐞 = เคสนอกเอกสารที่ได้จากอ่านโค้ด (กดซ้อน · หยุดแล้วกดต่อ · กดปุ่มหลายแถวระหว่างเช็คข้ามหน้าต่างยืนยัน · zip+Store พร้อมกัน · เปลี่ยนหน้าผลค้นหา · 2 แท็บ · เน็ตหลุด · เขตเวลา) · uid 23901– ตรึงใน `takra-radar-livecheck-deep-sources/uid_map.json` (`tools/build/radar_live_check_deep_cases.py` → `python3 tools/build/build_hub_report.py radarlivedeep`)
>
> **takra-radar ส่องตะกร้า + หมายเหตุรหัสโปรฯ + Flash Sale (happy path)** (8 ธ.ค. 2026) — TKRD-635–641 · โค้ด origin/uat @ d71339cc · ส่วนขยาย 0.4.46 · 25 เคส (P0 10 · P1 15) · A อันดับของไลฟ์ · B ไลฟ์ของฉัน · C เทียบตะกร้า · D อันดับบนสินค้าที่บันทึกไว้ · E หมายเหตุรหัส · F ป้าย Flash Sale (640 ตรวจผ่านป้าย) · 635–638 ยัง To Do ใน Jira แต่ขึ้น UAT แล้ว · AC 638 "คลิกแถวเห็นคู่แข่ง ไฮไลต์ของเรา" ไม่พบใน UI · uid 24001– ตรึงใน `takra-radar-basketflash-sources/uid_map.json` (`tools/build/radar_basket_flash_cases.py` → `python3 tools/build/build_hub_report.py radarbasket`)
>
> **takra-radar ส่องตะกร้า + หมายเหตุรหัสโปรฯ + Flash Sale เคสหาบั๊ก** (8 ธ.ค. 2026) — ผู้ใช้สั่ง "ทำอีกไฟล์ นอกเหนือจากชีต happy path เพื่อหาบั๊ก" · TKRD-635–641 · ชีตแยก เทสคู่กับ radarbasket (ชีตเดิมไม่แก้ ไม่ซ้ำเคส) · โค้ด origin/uat @ d71339cc · ส่วนขยาย 0.4.46 · 48 เคส (P1 26 · P2 22) · A อันดับของไลฟ์ · B ไลฟ์ของฉัน · C เทียบตะกร้า · D อันดับบนสินค้าที่บันทึกไว้ · E หมายเหตุรหัส · F ป้าย Flash Sale · เคสนอกเอกสาร 21 เคสได้จากอ่านโค้ด · ไม่ทำเคสซ้ำบั๊ก TKRD-645–654 · uid 24101– ตรึงใน `takra-radar-basketflash-deep-sources/uid_map.json` (`tools/build/radar_basket_flash_deep_cases.py` → `python3 tools/build/build_hub_report.py radarbasketdeep`)
>
> **takra-radar โปรโมชั่นหลังบ้าน + ชุดรหัส + รหัสทดลองแพ็กเกจ** (10 ธ.ค. 2026) — ผู้ใช้สั่ง "ออกแบบ test case ให้หน่อย" หลังถามว่า TKRD-679 กับ TKRD-675 คืออะไร (ไม่ได้ระบุขอบเขต → ใช้ค่าตั้งต้น: UI เท่านั้น · P0+P1 · ทางปกติ + ทางปฏิเสธตาม AC · ไม่มีเคสหาบั๊กนอกเอกสาร) · TKRD-679 ตารางแบ่งหน้า · สวิตช์ในช่องสถานะ · แก้จำนวนครั้ง/ช่วงวันที่ + TKRD-675 ออกรหัสเป็นชุด · ผูกบัญชี · CSV · รหัสทดลองแพ็กเกจ · โค้ด origin/uat @ c752e010 · 38 เคส (P0 16 · P1 22) · A ตาราง · B สวิตช์ · C แก้เงื่อนไข · D ชุดรหัส · E ทดลองแพ็กเกจ · F ข้อความที่เปลี่ยนจากมติเดิม · ชีตเก่า radarbasket กลุ่ม E (TKRD-639) ไม่แก้ · ไม่ทำ: ประวัติการแก้ · CRM · แพ็กเกจที่จ่ายหมดอายุระหว่างทดลอง · ตัวละคร A/B/C/N ชื่อบัญชีจริงยังไม่ยืนยัน · uid 24201– ตรึงใน `takra-radar-promotrial-sources/uid_map.json` (`tools/build/radar_promo_trial_cases.py` → `python3 tools/build/build_hub_report.py radarpromotrial`)
>
> **takra-radar ขายผ่านพาร์ทเนอร์ Shopgenix ด้วยลิงก์ของแต่ละสาย (mcode)** (14 ธ.ค. 2026) — Epic TKRD-931 (Story 932 ลิงก์สาย/ผูกสาย · 933 แจ้งสถานะ pending/rejected/cancelled + เพดาน 7 ออเดอร์ · 934 ค่าคอม approved/paid) · ผู้ใช้สั่ง "สร้าง test case จาก TKRD-931" (18 เคส) แล้วบ่ายวันเดียวกันสั่ง **"แยกเป็น 2 ชีต ui กับ api"** (ก่อนมีผลเทส) · โค้ด origin/uat @ 5e613cd4 · **ชีต UI** 8 เคส (P0 2 · P1 6) ดูผลบนเว็บ Radar อย่างเดียว: A ลิงก์สาย/ผูกสายตอนสมัคร · B หน้าตรวจสลิปของแอดมิน (เกินสิทธิ์ 7 คำสั่งซื้อ · การ์ด "ค่าคอมต้องดูแล") · uid 24301– ตรึงใน `takra-radar-shopgenix-sources/uid_map.json` (`tools/build/radar_shopgenix_cases.py` → `python3 tools/build/build_hub_report.py radarshopgenix`) · **ชีต API** 17 เคส (P0 5 · P1 12) `TC-SGAPI-*`: A คำขอ `POST /api/v1/aff/clicks` + คุกกี้ mcode ดูด้วย DevTools / ยิง curl (คุกกี้ CF_Authorization · level `api` → ป้าย "API") · B ข้อมูลที่ส่ง Shopgenix (B/C เดิมของชีต UI) · C ค่าคอม approved/paid · ผลหลักดูที่ Shopgenix (dev) + Realfactory UAT (ชื่อหน้าฝั่งนั้นยังไม่เทียบจอจริง) · ไม่ยิงตรงไป Shopgenix/Realfactory (ต้องใช้คีย์ลับ) · uid 24501– ตรึงใน `takra-radar-shopgenix-api-sources/uid_map.json` (`tools/build/radar_shopgenix_api_cases.py` import ถ้อยคำจากโมดูล UI → `python3 tools/build/build_hub_report.py radarshopgenixapi`) · ตัวละคร SG (รหัส K1D86PWQ) · C1–C5 · O · F ใช้ร่วมกันทั้ง 2 ชีต · ไม่ทำ: ยอดคลิก · Shopgenix ปฏิเสธ/ล่ม · ค่าคอมเปลี่ยนหลัง approved
>
> **takra-radar Shopgenix ลิงก์สาย เคสละเอียด + หาบั๊ก** (14 ธ.ค. 2026) — ผู้ใช้สั่ง "ขอ test case ละเอียดหน่อย" แล้วเลือก "ชีตใหม่ เคสเพิ่ม+หาบั๊ก" · TKRD-931 · ชีตแยก เทสคู่กับ radarshopgenix (UI) + radarshopgenixapi (API) ที่แยกบ่ายวันเดียวกัน (ชีตหลักไม่แก้ ไม่ซ้ำเคส · คำอ้างชี้ TC-SGAPI-*) · โค้ด origin/uat @ 5e613cd4 · 20 เคส (P1 9 · P2 11) · A ลิงก์สาย (มีของต่อท้าย · ตัวเลขไทย/เต็มความกว้าง · ย้อนกลับ · สมัครไม่ผ่านแล้วลองใหม่ · กดสองสาย · เปลี่ยนเบราว์เซอร์ · สมัครบัญชีที่ 2 · ล็อกอินอยู่ตอนกด) · B สถานะ (อนุมัติ/ไม่อนุมัติทันที · ยกเลิกหลัง approved · ส่ง 8 ใบรวดเดียว · เพดานตัดสินตอนส่งสลิป · ชื่อแพ็กเกจ/ราคา · สายที่ Shopgenix ไม่มี · รหัสโปรโมชัน) · C ค่าคอม (ถอนบางส่วน · วันที่จ่ายตอนดึก · ใบเกินเพดาน · ป้ายค่าคอมต้องดูแล) · ตัวละคร D1–D8 · ใช้เลขสายคนละชุดกับชีตหลัก · uid 24401– ตรึงใน `takra-radar-shopgenix-deep-sources/uid_map.json` (`tools/build/radar_shopgenix_deep_cases.py` → `python3 tools/build/build_hub_report.py radarshopgenixdeep`)
>
> **takra-hub UI ใหม่ ธ.ค. แบบ User Journey** (16 ธ.ค. 2026) — ผู้ใช้ถามว่า hub UI เปลี่ยนเยอะไหม (ชีตมือเดิมอิงโค้ด 18 ส.ค.) แล้วสั่ง "ทำชีตใหม่ UI ธ.ค. แบบ user journey" · โค้ด takra-hub origin/uat @ 632cb0b9 (= develop 6f5ce02c ฝั่งเว็บ) · แปลงจากเคสกลางรีโป hub `case/user-journey/fullloop-e2e.md` (TC-UJ-E2E-*) เฉพาะที่ทำบนจอได้ + ของใหม่หลัง 11 ธ.ค. (แผงแพ็กเกจในแอป TKH-447 · หน้าราคาเริ่มรายเดือน TKH-446 · หน้า "คำสั่งซื้อ" · เครื่องเรนเดอร์ GPU TKH-352/353 · อีเมลแคมเปญ TKH-342/344/346) · 20 เคส (P0 10 · P1 10) A ผู้มาใหม่ · B ซื้อ/ต่ออายุ/เปลี่ยนแพ็กเกจ · C ทีม + Affiliate · D CS/การเงิน · E แอดมิน/พนักงาน · F แบนเนอร์ + อีเมลแคมเปญ · **ผู้ใช้สั่งเพิ่มเคสหาบั๊กในชีตเดียวกัน (16 ธ.ค.) → +20 เคส 🐞 G ซื้อ/ชำระเงิน (ยอดเปลี่ยนกลางทาง · 2 แท็บ · สลิปแปลก · โน้ต HTML) · H ทีม/สิทธิ์ (ลูกทีมเปิดแผงซื้อ — แผงไม่เช็คบทบาท) · I หลังบ้าน (CS 2 คน · อนุมัติโค้ดตัวเอง · ปรับวัน · การ์ด GPU · CSV · แบนเนอร์ · ภาษี · ลิงก์ยกเลิกรับ) รวม 40 เคส (P0 10 · P1 25 · P2 5) uid 24621–24640** · **ผู้ใช้สั่ง "แยกชื่อตามเมนูที่ทำมาใหม่" (16 ธ.ค. ก่อนมีผลเทส) → จัดกลุ่มใหม่ตามเมนูซ้าย 12 กลุ่ม A–L (🆕 = เมนูใหม่หลัง 18 ส.ค.) เปลี่ยนเลขเคสตามกลุ่ม uid เดิมตามเคส · เคสหาบั๊กติด 🐞 หน้าชื่อเคส** · ตัวละคร ลูกค้า L (wanlee.t+hubjdec) · ลูกทีม M (wanlee.t+hubjdecm) · ทีม QA-JDEC · qa-cs/finance/marketing/promo_approver/compliance · แอดมิน qa@takra.ai อยู่หัวชีต · ไม่ทำ: ขั้นยิง API · กระทบยอด · แก้ราคา/ปิดขายแพ็กเกจ (ไม่มีปุ่ม) · Shopgenix · บั๊ก TKH-448–451 · ชีต MVP-1/MVP-2 เดิมไม่แก้ · เคสเขียนเป็น Python ในโมดูล (`web()` · `BUY` · `SLIP` · `CS_OPEN`) · uid 24601– ตรึงใน `takra-hub-journey-dec-sources/uid_map.json` (`tools/build/hub_journey_dec_cases.py` → `python3 tools/build/build_hub_report.py hubjourneydec`)
>
> **ปฏิทินทดสอบ + ภาพรวม (ทุกโปรเจกต์)** (16 ก.ย. 2026) — `timeline/index.html?project=timeline` (ชีต: Epic + Story/Task ลูก · สถานะ · เริ่ม DEV/กำหนด DEV **จาก Jira ที่ BA/PM ปัก** · แก้ในหน้าแล้ว auto-save ขึ้น GitHub ผ่าน store-data) และ `timeline/overview.html` (Gantt อ่านสดจาก index.html · แท่ง = เริ่ม DEV → กำหนด DEV) · ขั้นตอน: `python3 tools/build/fetch_jira_snapshot.py` (ดึง Jira → `tools/build/jira-snapshot/<KEY>.json` · auth จาก `~/.config/jira-auth` ผ่าน `~/.claude/scripts/jira.py` · ห้าม print token) แล้ว `python3 tools/build/build_timeline_calendar.py` (แทนที่เฉพาะระหว่าง `<!-- CAL:START -->…<!-- CAL:END -->` ไม่แตะ store-data) · takra-farm ไม่มี Jira → อ่านจาก `docs/prd.md` · ฟิลด์ Jira: Start date = `customfield_10015` · Due = `duedate` · Sprint = `customfield_10020`

> **แผน Regression ทุกโปรเจกต์ (รอบ 5–9 ต.ค. 2569)** (29 ก.ย. 2026) — `timeline/regression-plan.html` (#timeline Gantt สัปดาห์ · #plan ตารางแผน) ดีไซน์เดียวกับ feature-status · ข้อมูลแก้มือใน array `PLAN` ในไฟล์ · ยังไม่ผูก Jira/test case ตามที่ตกลง — จะผูกตอนใกล้รอบ
>
> **รายงานรอบ regression 5–9 ต.ค.** (29 ก.ย.) — 6 ไฟล์ใต้ `projects/<proj>/2026/10/reports/*-regression-oct0509-*` (store แยกจากชุดหลัก) build ด้วย `python3 tools/build/build_hub_report.py <key>`: regai1 (Live — **รวม 6 ต.ค. เป็นไฟล์เดียว 490 เคส**: happy 258 + fail+ฟีเจอร์ ก.ย. 165 (uid 13501–13665 · id ซ้ำเติม `-RF`) + 🆕 อัปเดตตาม UAT 6 ต.ค. 213 เคส `TC-OCT-*` (ตรวจทั้งโปรเจกต์ A–U + คลังสินค้าตรวจซ้ำ H.4–H.13) จาก `ai_reg_oct_new_cases.py` (uid 13666–13878 · เคสเดิมที่ถูกแทน + `-RF` ที่ซ้ำ ถูกเอาออกตอน build เฉพาะที่ยังไม่มีผลใน store + กลุ่ม "จุดที่เคย FAIL" ทั้งกลุ่ม (`RETIRED` · 146 เคส · คงไว้ 33 เคสที่มีผล · Epic 14 RTMP ใส่กลับได้ตอน TAKRA-783 merge) · UI ที่เปลี่ยนให้**เพิ่มเคสใหม่ต่อท้าย ไม่แก้เคสเดิม**) · ไฟล์ > 1 MB: build แพตช์ auto-save ให้ดึงไฟล์ raw — ก่อนแพตช์ แท็บค้างเคยเขียนทับโครงรายงาน) · **regaimenu** (6 ต.ค. · ใช้บันทึกผลแทน regai1 — เคส/uid ชุดเดียวกับ regai1 จัดใหม่เป็น 24 เมนู → 63 ชุดฟีเจอร์ตามแถบเมนูของแอป · ตัดซ้ำ/ถูกแทน/P2 ที่ `DROP` (454 เคส) · กติกา Graham + "AI Live" + สุ่มฉากหลังครอบเคสไลฟ์ที่ regex จับไม่ได้ผ่าน `SCENE_EXTRA_PRE` ใน reg_ai_happy_oct_cases.py · ผังเมนูอยู่ `MENUS` ใน `reg_ai_bymenu_oct_cases.py` · เคสใหม่ต้องใส่ชุดก่อนไม่งั้น build ล้ม · regai1 ติดป้ายย้ายแล้ว) · regai2 (ไฟล์ fail-features เดิม เลิกใช้บันทึกผลแล้ว) · regrerun (80 · os_cols) · reginsight (66 · os_cols) · regradar (130) · regfarm (54) — โมดูล `tools/build/reg_*_oct_cases.py` คัดจากชุดหลัก อย่าแก้เคสในโมดูล reg ให้แก้ชุดหลักแล้ว build ใหม่ · ลิงก์แปะครบทุกแถวในหน้าแผนแล้ว · Lib-Sync + Clip + Hub ถูกตัดออกจากรอบ (29 ก.ย.)
>
> Jira เป็นลิงก์อ้างอิงสำหรับคน — ไม่มี API token ใน repo นี้ ถ้าต้องดึงสถานะใบงานให้ผู้ใช้ export/แปะข้อมูลมา

**2 index แยกกัน:** รายงานผลทดสอบ = `index.html` (`/?project=<id>`) · เอกสาร timeline/แผนเดินงาน = `timeline/index.html` (`/timeline/?project=<id>`) — เอกสาร timeline ไม่ต้องใส่ในหน้ารายงาน

---

## ชั้น 3 — scope ราย task (ระบุทุกครั้ง ห้ามล้ำ)

- ทำงานตาม scope ที่สั่ง **เป๊ะ** ไม่ลามไปแตะส่วนที่ไม่ได้สั่ง
- **MVP / Epic:** ถ้าสั่ง "แก้เฉพาะ MVP-1" หรือ "เฉพาะ Epic N" → เคสนอก scope ห้ามแตะเลย
  (เอกสารก็ใช้เฉพาะที่ตรง scope เช่น MVP-1 ไม่เปิด `epics-mvp2.md`)
- **ฟิลด์ที่แก้:** ถ้าสั่ง "แก้แค่ Test Steps + Expected Result" → ห้ามแตะ ID · ชื่อเคส · Priority · Epic/Feature · Precondition · Test Data · สถานะผลเทส · โครง HTML/harness · จำนวน/ลำดับเคส

### 2 โหมดการแก้ — ถามถ้าไม่ชัด
- **แก้ในที่เดิม (edit-in-place):** เคสยังตรงกับ flow ปัจจุบัน แค่ปรับถ้อยคำ/สไตล์ → คง ID + จำนวนเคสเท่าเดิม แก้เฉพาะฟิลด์ที่สั่ง
- **Recreate (เขียนใหม่ เพราะ flow เปลี่ยน):** UI/flow เปลี่ยนจน step เดิมใช้ไม่ได้ → เขียนเคสใหม่จาก UI ปัจจุบัน แต่ **คงโครงไฟล์/harness + ธรรมเนียม ID เดิม** และระบุชัดว่าเคสไหน recreate/เพิ่ม/ลบ

---

## เทคนิคไฟล์รายงาน (harness)
- แต่ละไฟล์ self-contained: `<script id="store-data">` เก็บสถานะผลเทส (key = uid `tc-N`), `<textarea class="actualbox">`, auto-save ขึ้น GitHub
- Actual Result เป็น `<textarea>` (ไม่ใช่ contenteditable)
- uid ใหม่ต้องไม่ชนของเดิม (การเพิ่มเคสไม่ควรกระทบสถานะที่บันทึกไว้)
- ลิงก์ให้ผู้ใช้ = GitHub Pages: `https://wanlee-tankunnatam.github.io/qa-test-reports/projects/<proj>/reports/<file>.html` (cache ~10 นาที)
- เครื่องมือปรับสไตล์ steps: `tools/build/normalize_steps.py` (idempotent)
