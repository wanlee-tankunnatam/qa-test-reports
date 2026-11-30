#!/usr/bin/env bash
# รัน desktop e2e ของ takra-insight → สร้างรายงาน HTML ต่อรอบ → ส่งสรุป + ลิงก์เข้ากลุ่ม Telegram "Bot Insight"
# (@rf_bot_insight_bot · ย้ายจาก LINE 30 พ.ย. 2026 เพราะโควตา push 300/เดือนหมด)
#
# ใช้:
#   tools/build/insight_e2e_notify.sh [--tier smoke|regression] [--results <json>] [--no-push] [--no-notify]
#   --results = ข้ามการรัน ใช้ results.json ที่มีอยู่ (ไว้ทดสอบตัวรายงาน/แจ้งเตือน)
#   --no-push = ไม่ commit/push repo รายงาน (ลิงก์ Pages จะยังไม่ขึ้น)
#   --no-notify = ไม่ส่งเข้ากลุ่ม (dry run) · --no-line ยังใช้ได้ (ชื่อเดิม)
#
# สูตรรันมาจากบทเรียน 2026-10-22: ต้อง (1) npm run build ก่อนเสมอ (2) blank MAIN_VITE_* ทุกตัว
# ใน .env.development (main อ่าน process.env ตอน runtime → ถ้าไม่ล้าง แอปวิ่ง cloud consent แล้ว
# UI spec ตายยกแผง) (3) โปรไฟล์สดผ่าน CFFIXED_USER_HOME+HOME (โปรไฟล์ dev ที่แชร์มี login ค้าง)
# (4) exclude e2e/ti318 แบบเดียวกับ CI (.github/workflows/desktop-e2e.yml)
set -euo pipefail

REPORTS_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
INSIGHT="/Users/ice/Documents/rf/takra-insight/apps/desktop/desktop"
PAGES_BASE="https://wanlee-tankunnatam.github.io/qa-test-reports"

TIER=smoke; RESULTS=""; DO_PUSH=1; DO_NOTIFY=1; DO_PULL=1
while [ $# -gt 0 ]; do case "$1" in
  --tier) TIER="$2"; shift 2;;
  --results) RESULTS="$2"; shift 2;;
  --no-push) DO_PUSH=0; shift;;
  --no-notify|--no-line) DO_NOTIFY=0; shift;;
  --no-pull) DO_PULL=0; shift;;
  *) echo "unknown arg: $1" >&2; exit 2;;
esac; done

# ── 0. อัปเดตโค้ดเป็นล่าสุดก่อนรันเสมอ (ปิดได้ด้วย --no-pull) ────────────────
# pull เฉพาะเมื่อ checkout สะอาด — จะได้ไม่ทับงานค้างของคน/session อื่นบนเครื่อง
# หมายเหตุ: ถ้า pull แล้วมีของใหม่ฝั่ง engine/model bundle และจะเทสเคสที่ใช้ engine จริง
# ต้องลบ+โหลด model ใหม่ตาม Model Install Rule ใน CLAUDE.md ก่อน (tier smoke/uat
# ปัจจุบันเป็น stub/hub ล้วน ไม่แตะ model จึงไม่ทำอัตโนมัติที่นี่)
if [ "$DO_PULL" = 1 ] && [ -z "$RESULTS" ]; then
  if [ -z "$(git -C "$INSIGHT" status --porcelain)" ]; then
    LOCK_BEFORE=$(md5 -q "$INSIGHT/package-lock.json" 2>/dev/null || true)
    echo "== git pull ($(git -C "$INSIGHT" branch --show-current)) =="
    git -C "$INSIGHT" pull --ff-only || echo "⚠️ pull ไม่ได้ (non-ff/ออฟไลน์) — รันบนโค้ดที่มี" >&2
    LOCK_AFTER=$(md5 -q "$INSIGHT/package-lock.json" 2>/dev/null || true)
    if [ "$LOCK_BEFORE" != "$LOCK_AFTER" ]; then
      echo "== lockfile เปลี่ยน → npm ci =="
      (cd "$INSIGHT" && npm ci >/dev/null)
    fi
  else
    echo "⚠️ checkout ไม่สะอาด — ข้าม pull, รันบนโค้ดที่มี (เลี่ยงทับงานค้างของ session อื่น)" >&2
  fi
fi

BRANCH=$(git -C "$INSIGHT" branch --show-current)
# --tier รับหลาย tier คั่นด้วย | ได้ (เช่น "regression|e2e" = ชุด stub + ไลฟ์จริง) → แปลงเป็น grep "@regression|@e2e"
GREP="@$(printf '%s' "$TIER" | sed 's/|/|@/g')"

# ป้าย env ยึดตาม tier เสมอ (ไม่ขึ้นกับว่ารันเองหรือส่ง --results มา) — กันรายงาน UAT ติดป้าย local
if [ "$TIER" = uat ]; then
  NOTE="UAT · uat-hub.takra.ai จริง"
else
  NOTE="unconfigured · โปรไฟล์แยก (เทียบเท่า CI)"
fi

# ── 1. รันเทส (เว้นแต่ส่ง --results มา) ──────────────────────────────────────
# tier "uat" = suite e2e/uat (playwright.uat.config.js) — สูตรกลับด้านกับ local:
# build:uat (bake uat-hub จริง) · ไม่ล้าง MAIN_VITE_* · ไม่แยกโปรไฟล์ · ต้อง
# `node e2e/uat/login-capture.cjs` (login มือ) มาก่อน และพอร์ต 8765 ต้องว่าง
# (ปิดแอป installed ก่อน) — รายละเอียด: e2e/uat/README.md
if [ "$TIER" = uat ] && [ -z "$RESULTS" ]; then
  if lsof -nP -iTCP:8765 -sTCP:LISTEN >/dev/null 2>&1; then
    echo "พอร์ต 8765 ไม่ว่าง — ปิดแอป Takra Insight ที่เปิดอยู่ก่อน (e2e/uat/README.md)" >&2; exit 1
  fi
  RESULTS="$(mktemp -d)/results.json"
  NOTE="UAT · uat-hub.takra.ai จริง"
  echo "== npm run build:uat =="
  (cd "$INSIGHT" && npm run build:uat >/dev/null)
  set +e
  (cd "$INSIGHT" && PLAYWRIGHT_JSON_OUTPUT_NAME="$RESULTS" \
      npx playwright test --config playwright.uat.config.js --reporter=list,json)
  set -e
  [ -s "$RESULTS" ] || { echo "ไม่มี results.json — รันล้มก่อนถึง reporter" >&2; exit 1; }
elif [ -z "$RESULTS" ]; then
  RESULTS="$(mktemp -d)/results.json"
  echo "== npm run build =="
  (cd "$INSIGHT" && npm run build >/dev/null)
  PROFILE=$(mktemp -d /tmp/ins-e2e-profile.XXXXXX)
  # blank MAIN_VITE_* ทุก key ที่มีจริงในไฟล์ จะเพิ่ม key ใหม่ในอนาคตก็โดนล้างเอง
  BLANKS=()
  while IFS= read -r k; do BLANKS+=("$k="); done \
    < <(grep -oE '^MAIN_VITE_[A-Z_]+' "$INSIGHT/.env.development" | sort -u)
  echo "== playwright @$TIER (โปรไฟล์ $PROFILE) =="
  set +e
  (cd "$INSIGHT" && env "${BLANKS[@]}" \
      CFFIXED_USER_HOME="$PROFILE" HOME="$PROFILE" \
      PLAYWRIGHT_JSON_OUTPUT_NAME="$RESULTS" \
      npx playwright test --grep "$GREP" --reporter=list,json 'e2e/(?!ti318)')
  set -e
  rm -rf "$PROFILE"
  [ -s "$RESULTS" ] || { echo "ไม่มี results.json — รันล้มก่อนถึง reporter" >&2; exit 1; }
fi

# ── 2. สร้างรายงาน HTML ──────────────────────────────────────────────────────
OUT=$(python3 "$REPORTS_ROOT/tools/build/insight_e2e_run_report.py" \
        --results "$RESULTS" --tier "$TIER" --branch "$BRANCH" --note "$NOTE")
REL="${OUT#"$REPORTS_ROOT"/}"
URL="$PAGES_BASE/$REL"
echo "report: $OUT"

# ── 3. commit + push ให้ลิงก์ Pages ใช้ได้ ───────────────────────────────────
if [ "$DO_PUSH" = 1 ]; then
  git -C "$REPORTS_ROOT" add "$REL" index.html   # index.html = แถว "ผลรันล่าสุด" ของ tier นี้ (ตัวสร้างรายงานอัปเดตให้)
  git -C "$REPORTS_ROOT" commit -q -m "report(insight): e2e @$TIER $(date +%d/%m' '%H:%M) อัตโนมัติ" -- "$REL" index.html
  git -C "$REPORTS_ROOT" push -q
  echo "pushed: $URL"
fi

# ── 4. สรุป + ส่ง Telegram ───────────────────────────────────────────────────
# ข้อความประกอบด้วยตัวเดียวกับที่ CI ใช้ (scripts/qa/e2e-nightly-summary.mjs ใน repo insight) — layout เดียวกันทุกช่องทาง:
#   🧪 E2E Test Report | UAT/LOCAL · Project · Tag · Commit <branch @ sha7> / GATE / 📊 ผ่าน-ไม่ผ่าน-Flaky-ข้าม / ⏱ เวลา / ปุ่ม 🔗 Run · 📄 Test Report
COMPOSER="$INSIGHT/scripts/qa/e2e-nightly-summary.mjs"
if [ "$TIER" = uat ]; then ENV_LABEL=uat; GREP="@regression"; else ENV_LABEL=local; fi   # UAT suite = the unattended regression tier (Tag: @regression, QA 27 ต.ค.)
COMPOSE_ARGS=(--results "$RESULTS" --env "$ENV_LABEL" --tier "$GREP" --report "$URL" \
  --branch "$BRANCH" --sha "$(git -C "$INSIGHT" rev-parse HEAD)")
[ -n "${GITHUB_RUN_URL:-}" ] && COMPOSE_ARGS+=(--run-url "$GITHUB_RUN_URL")
SUMMARY=$(cd "$INSIGHT" && node "$COMPOSER" "${COMPOSE_ARGS[@]}")

# เครื่อง QA: ค่าอยู่ใน .env.development · CI: inject มาเป็น env ตรงๆ (GitHub Secrets) ไม่มีไฟล์นี้
if [ "$DO_NOTIFY" = 1 ] && [ -f "$INSIGHT/.env.development" ]; then
  while IFS= read -r line; do export "$line"; done \
    < <(grep "^E2E_INS_TG_" "$INSIGHT/.env.development")
fi
if [ "$DO_NOTIFY" = 1 ] && { [ -z "${E2E_INS_TG_TOKEN:-}" ] || [ -z "${E2E_INS_TG_CHAT_ID:-}" ]; }; then
  echo "⚠️ ไม่มี E2E_INS_TG_TOKEN/E2E_INS_TG_CHAT_ID (ทั้งในไฟล์ env และ environment) — ข้ามการส่ง" >&2
  DO_NOTIFY=0
fi
# checkout insight ที่ยังไม่มี PR #978 (composer รุ่น LINE) ไม่รู้จัก --format telegram — ข้ามแทนการส่งของเสีย
if [ "$DO_NOTIFY" = 1 ] && ! grep -q 'composeTelegram' "$COMPOSER"; then
  echo "⚠️ $COMPOSER ยังไม่มี --format telegram (รอ PR #978 เข้า develop แล้ว pull) — ข้ามการส่ง" >&2
  DO_NOTIFY=0
fi

if [ "$DO_NOTIFY" = 1 ]; then
  PAYLOAD=$(mktemp); RESP=$(mktemp)
  # ตัวหนาจริง (HTML) + ปุ่มเปิด Run/Report · composer เขียน body sendMessage ทั้งก้อน · token อยู่ใน URL ของ Bot API ห้าม echo
  (cd "$INSIGHT" && node "$COMPOSER" "${COMPOSE_ARGS[@]}" --format telegram --to "$E2E_INS_TG_CHAT_ID") > "$PAYLOAD"
  CODE=$(curl -sS --retry 2 -o "$RESP" -w '%{http_code}' -X POST "https://api.telegram.org/bot${E2E_INS_TG_TOKEN}/sendMessage" \
    -H 'Content-Type: application/json' --data-binary @"$PAYLOAD")
  [ "$CODE" = 200 ] || echo "⚠️ Telegram ตอบ: $(head -c 300 "$RESP")" >&2
  rm -f "$PAYLOAD" "$RESP"
  echo "Telegram sendMessage: HTTP $CODE"
fi
