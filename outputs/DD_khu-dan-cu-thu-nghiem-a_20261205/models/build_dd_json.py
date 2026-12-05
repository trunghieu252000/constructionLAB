"""Dựng JSON thẩm định từ 4 báo cáo nguyên văn (YAML trong markdown) + phán quyết project-director.

Chỉ chép, không thêm nhận định. Điều chỉnh điểm/phơi nhiễm lấy đúng mục 4 và "Ghi chú cho excel-assistant"
của 04_project_director.md, ghi điểm gốc vào cuối description.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DD_DIR = ROOT / "outputs/DD_khu-dan-cu-thu-nghiem-a_20261205"
OUT_JSON = ROOT / "outputs/DD_khu-dan-cu-thu-nghiem-a_20261205.json"
REPORTS = ["01_legal.md", "02_construction_qc.md", "03_finance_cfo.md", "04_project_director.md"]
INT_KEYS = {"likelihood", "impact", "financial_exposure_vnd"}


def parse_yaml_findings(text: str) -> list:
    blocks = re.findall(r"```yaml\n(.*?)```", text, flags=re.S)
    findings = []
    for block in blocks:
        current = None
        for line in block.splitlines():
            if not line.strip():
                continue
            m = re.match(r"^(- |  )(\w+): (.*)$", line)
            if not m:
                raise ValueError(f"Dòng YAML không đọc được: {line!r}")
            prefix, key, raw = m.groups()
            if prefix == "- ":
                current = {}
                findings.append(current)
            raw = raw.strip()
            if raw.startswith('"'):
                value = json.loads(raw)
            elif key in INT_KEYS:
                value = int(raw)
            else:
                value = raw
            if key in current:
                raise ValueError(f"Trùng khoá {key} ở {current.get('id')}")
            current[key] = value
    return findings


# --- Điều chỉnh của project-director (04 mục 4), nguyên văn lý do
SCORE_ADJ = {
    "L-04": (4, 5, 5, 5, "Cùng rủi ro với F-02 (25). Cơ cấu 30/70 là dữ kiện duy nhất có thật (lời chào của Bên bán). Bên bán đã tiêu 90 tỷ tiền khách và đang nợ 300 tỷ, nên khả năng không thu hồi được 360 tỷ là gần chắc chắn"),
    "F-03": (4, 5, 5, 5, "Thống nhất với L-02 (25), vì đây là cùng một rủi ro. Không có một chứng từ nào. Theo `worst_case_ordered` thì coi như chưa nộp"),
    "L-08": (3, 5, 4, 5, "Khe hở số 12: nếu tiền SDĐ chưa nộp thì khoảng 280 tỷ không giải trình được. Cộng với hợp đồng góp vốn, đây là mô thức điển hình dẫn tới tố giác và kê biên"),
    "F-11": (3, 4, 4, 4, "Giá trị thi công theo QC (108 tỷ) thấp hơn số CFO dùng (177,6 tỷ), nên khoảng hụt nguồn/sử dụng vốn tăng từ khoảng 212 lên khoảng 282 tỷ"),
    "L-11": (3, 4, 4, 4, "Thống nhất với C-06 (16). Dừng thi công dài, đổi chủ sở hữu và chuyển tiếp Luật XD 135/2025 làm khả năng phải điều chỉnh GPXD/thiết kế cao"),
    "L-12": (4, 3, 4, 4, "Theo lịch thực tế, mở bán chậm ≥ 9–12 tháng, mất khoảng 95 tỷ giá trị (≈ 46% giá trị cơ sở thực tế), cộng peak funding > 2.100 tỷ ở giá chào. Tác động 3 là đánh giá thấp"),
    "F-07": (4, 4, 5, 4, "Lịch cơ sở của CFO (thi công lại Q2, mở bán Q4) không khả thi (mục 6), nên chậm so với mô hình gần như chắc chắn"),
    "F-05": (4, 5, 5, 5, "Với C2C của QC, peak ở giá chào là 2.159–3.212 tỷ. Không có bằng chứng nào về nguồn vốn của User"),
    "L-14": (3, 3, 3, 4, "User không đủ vốn chủ thì phương án bù đắp là liên doanh hoặc bơm vốn: pha loãng và chậm 6–12 tháng. Tác động lớn hơn mức 3"),
}
EXPOSURE_ADJ = {
    "F-01": (1960812750345, 2179500000000,
             "CẬP NHẬT PHƠI NHIỄM của project-director (04_project_director.md mục 4): gốc 1.960.812.750.345 (NPV Xấu nhất của CFO) → 2.179.500.000.000 (NPV ở giá chào, kịch bản Xấu nhất chạy lại với C2C QC Xấu nhất 1.108 tỷ, chậm 24 tháng). Điểm giữ 25 (5×5). Câu worst_case bên dưới giữ nguyên văn số gốc của CFO."),
    "L-02": (480000000000, 524055000000,
             "ĐIỀU CHỈNH PHƠI NHIỄM của project-director (04_project_director.md mục 3 dòng 3 và Ghi chú cho excel-assistant): bỏ con số tiền SDĐ 480.000.000.000 của Legal, dùng 524.055.000.000 của CFO (F-03) làm trần, để tránh hai số cho một rủi ro. Exposure hợp nhất tiền SDĐ: 103,5 (lời Bên bán) / 345 (chưa nộp) / 524 tỷ (worst). Câu worst_case bên dưới giữ nguyên văn số minh hoạ gốc của Legal."),
}
KEEP_NOTES = {
    "C-02": "project-director (04 mục 4): điểm giữ 25 (5×5); Hội đồng chấp nhận C2C của QC (639 / 822 / 1.108 tỷ) làm số chuẩn.",
}


def apply_adjustments(risk: dict) -> dict:
    out = dict(risk)
    rid = out["id"]
    notes = []
    if rid in SCORE_ADJ:
        l0, i0, l1, i1, reason = SCORE_ADJ[rid]
        if (out["likelihood"], out["impact"]) != (l0, i0):
            raise ValueError(f"{rid}: điểm gốc trong báo cáo ({out['likelihood']}×{out['impact']}) khác mục 4 của project-director ({l0}×{i0})")
        out["likelihood"], out["impact"] = l1, i1
        notes.append(f"ĐIỀU CHỈNH ĐIỂM của project-director (04_project_director.md mục 4): gốc K{l0}×T{i0} = {l0*i0} → K{l1}×T{i1} = {l1*i1}. Lý do: {reason}")
    if rid in EXPOSURE_ADJ:
        old, new, note = EXPOSURE_ADJ[rid]
        if out["financial_exposure_vnd"] != old:
            raise ValueError(f"{rid}: exposure gốc {out['financial_exposure_vnd']} khác {old}")
        out["financial_exposure_vnd"] = new
        notes.append(note)
    if rid in KEEP_NOTES:
        notes.append(KEEP_NOTES[rid])
    if notes:
        out["description"] = out["description"] + " " + " ".join(f"[{n}]" for n in notes)
    return out


def load_risks() -> list:
    risks = []
    for name in REPORTS:
        risks += parse_yaml_findings((DD_DIR / name).read_text(encoding="utf-8"))
    ids = [r["id"] for r in risks]
    if len(ids) != 50 or len(set(ids)) != 50:
        raise ValueError(f"Số phát hiện {len(ids)} / duy nhất {len(set(ids))}, cần 50")
    missing = set(SCORE_ADJ) | set(EXPOSURE_ADJ) | set(KEEP_NOTES)
    missing -= set(ids)
    if missing:
        raise ValueError(f"Không tìm thấy id cần điều chỉnh: {missing}")
    return [apply_adjustments(r) for r in risks]


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent))
    from dd_static_sections import build_static  # noqa: E402

    data = build_static()
    data["risks"] = load_risks()
    OUT_JSON.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Đã ghi {OUT_JSON} với {len(data['risks'])} rủi ro")
