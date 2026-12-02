#!/usr/bin/env bash
# SessionStart hook: đảm bảo .venv tồn tại và đã cài đúng requirements.txt.
# Chạy được cả local (macOS) lẫn Claude Code on the web (container Linux mới mỗi phiên).
# Idempotent: nếu requirements.txt không đổi và .venv còn dùng được thì thoát ngay.
set -u

PROJECT_DIR="${CLAUDE_PROJECT_DIR:-$(cd "$(dirname "$0")/../.." && pwd)}"
VENV_DIR="$PROJECT_DIR/.venv"
VENV_PY="$VENV_DIR/bin/python"
REQ_FILE="$PROJECT_DIR/requirements.txt"
STAMP_FILE="$VENV_DIR/.requirements.sha256"

fail() {
  echo "[setup_env] LỖI: $1" >&2
  exit 1
}

command -v python3 >/dev/null 2>&1 || fail "không tìm thấy python3"
[ -f "$REQ_FILE" ] || fail "không tìm thấy $REQ_FILE"

REQ_HASH="$(python3 -c 'import hashlib,sys;print(hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())' "$REQ_FILE")"

if [ -x "$VENV_PY" ] && "$VENV_PY" -c 'import sys' 2>/dev/null \
   && [ -f "$STAMP_FILE" ] && [ "$(cat "$STAMP_FILE")" = "$REQ_HASH" ]; then
  exit 0
fi

if ! [ -x "$VENV_PY" ] || ! "$VENV_PY" -c 'import sys' 2>/dev/null; then
  python3 -m venv --clear "$VENV_DIR" || fail "không tạo được .venv (Linux có thể cần gói python3-venv)"
fi

"$VENV_PY" -m pip install -q --disable-pip-version-check -r "$REQ_FILE" \
  || fail "pip install thất bại — kiểm tra quyền truy cập mạng tới PyPI"

echo "$REQ_HASH" > "$STAMP_FILE"
echo "[setup_env] Môi trường Python sẵn sàng: .venv ($("$VENV_PY" --version 2>&1))"
