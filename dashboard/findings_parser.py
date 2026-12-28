"""Bóc phát hiện rủi ro (định dạng YAML chung của CLAUDE.md) và phán quyết từ báo cáo agent.

Báo cáo của agent là markdown tự do có chứa các khối:
    - id: L-01
      domain: Pháp lý
      title: "..."
      likelihood: 4
      impact: 5
      financial_exposure_vnd: 120000000000
Parser chịu lỗi: không cần YAML hợp lệ tuyệt đối, chỉ cần mỗi khối bắt đầu bằng `- id: X-NN`.
Chỉ dùng stdlib (Python 3.9).
"""
import re

SEVERE_MIN = 15  # thang mức độ trong CLAUDE.md: >=15 NGHIÊM TRỌNG
HIGH_MIN = 8
MEDIUM_MIN = 4

FINDING_START = re.compile(r"^[ \t]*-[ \t]*id:\s*[\"']?([LCFP]-\d+)[\"']?", re.MULTILINE)
FIELD_LINE = re.compile(r"^\s*([a-z_]+):\s*(.*?)\s*$")
BLOCK_END = re.compile(r"^\s*(```|#{1,6}\s)")
VERDICT = re.compile(r"Phán quyết[^\n]*?(NO-GO|CONDITIONAL GO|GO)\b", re.IGNORECASE)
TEXT_FIELDS = ("domain", "title", "description", "worst_case", "evidence", "legal_basis", "mitigation", "deal_protection", "owner")
INT_FIELDS = ("likelihood", "impact", "financial_exposure_vnd")


def severity_level(score):
    if score >= SEVERE_MIN:
        return "NGHIÊM TRỌNG"
    if score >= HIGH_MIN:
        return "CAO"
    if score >= MEDIUM_MIN:
        return "TRUNG BÌNH"
    return "THẤP"


def _clean_text(raw):
    value = raw.split(" #", 1)[0].strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        value = value[1:-1]
    return value


def _to_int(raw):
    digits = re.sub(r"[^\d]", "", _clean_text(raw))
    return int(digits) if digits else None


def _block_lines(text, start):
    """Các dòng của một khối phát hiện, dừng ở khối kế tiếp, code fence hoặc heading."""
    lines = text[start:].splitlines()
    block = [lines[0]] if lines else []
    for line in lines[1:]:
        if FINDING_START.match(line) or BLOCK_END.match(line):
            break
        block.append(line)
    return block


def _join_wrapped(lines):
    """Gộp giá trị dài bị xuống dòng (kể cả dạng `key: >` / `key: |`) về một dòng cho mỗi trường."""
    joined = []
    for line in lines:
        if not line.strip():
            continue
        if joined and not FIELD_LINE.match(re.sub(r"^\s*-\s*", "", line)):
            joined[-1] = re.sub(r":\s*[>|][+-]?\s*$", ":", joined[-1]) + " " + line.strip()
        else:
            joined.append(line)
    return joined


def _parse_block(lines):
    finding = {}
    lines = _join_wrapped(lines)
    for index, line in enumerate(lines):
        stripped = re.sub(r"^\s*-\s*", "", line) if index == 0 else line
        match = FIELD_LINE.match(stripped)
        if not match:
            continue
        key, raw = match.group(1), match.group(2)
        if key == "id":
            finding["id"] = _clean_text(raw)
        elif key in TEXT_FIELDS:
            finding[key] = _clean_text(raw)
        elif key in INT_FIELDS:
            finding[key] = _to_int(raw)
    return finding


def parse_findings(text):
    """Trả về list phát hiện, mỗi id xuất hiện 1 lần (lần sau ghi đè lần trước)."""
    if not text:
        return []
    by_id = {}
    for match in FINDING_START.finditer(text):
        finding = _parse_block(_block_lines(text, match.start()))
        finding["id"] = match.group(1)
        likelihood, impact = finding.get("likelihood"), finding.get("impact")
        if likelihood and impact:
            finding["score"] = likelihood * impact
            finding["level"] = severity_level(finding["score"])
        by_id[finding["id"]] = finding
    return list(by_id.values())


def parse_verdict(text):
    if not text:
        return None
    match = VERDICT.search(text)
    return match.group(1).upper() if match else None
