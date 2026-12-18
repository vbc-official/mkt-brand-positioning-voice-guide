#!/usr/bin/env python3
"""Python runner and input validator for mkt-brand-positioning-voice-guide."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "151",
  "slug": "mkt-brand-positioning-voice-guide",
  "title": "Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)",
  "description": "Hướng dẫn xác lập tuyên ngôn định vị thương hiệu, giá trị cốt lõi, chân dung khách hàng mục tiêu và bộ quy tắc Giọng văn (Brand Voice & Tone) nhất quán trên mọi điểm chạm truyền thông tại thị trường Việt Nam.",
  "category": "SEO, Nội dung, Social & Thương hiệu",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Thông tin doanh nghiệp & Sản phẩm",
      "detail": "Ngành hàng, danh mục sản phẩm/dịch vụ chủ lực, lợi thế cạnh tranh (USP/RTB) và mức giá."
    },
    {
      "field": "Chân dung khách hàng mục tiêu",
      "detail": "Nhân khẩu học, nỗi đau (Pain Points), động lực mua hàng và ngôn ngữ đời thường khách hàng sử dụng."
    },
    {
      "field": "Bối cảnh cạnh tranh",
      "detail": "3-5 đối thủ trực tiếp, cách họ đang định vị và khoảng trống thị trường chưa được khai thác."
    },
    {
      "field": "Tầm nhìn, Sứ mệnh & Tính cách mong muốn",
      "detail": "3-5 tính từ mô tả hình mẫu thương hiệu (ví dụ: Chuyên gia tận tâm, Trẻ trung thực tế, Sang trọng tối giản)."
    },
    {
      "field": "Kênh truyền thông chính",
      "detail": "Website, Facebook, TikTok, Zalo OA, Email hoặc bao bì để phân bổ sắc thái giọng điệu theo ngữ cảnh."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Phân tích bối cảnh và xác định lợi thế khác biệt (RTB)",
      "actions": [
        "Tổng hợp điểm mạnh thực chất của sản phẩm/dịch vụ (Reason to Believe - RTB) dựa trên bằng chứng đo lường được thay vì tính từ sáo rỗng.",
        "Đối chiếu nhu cầu chưa được đáp ứng của khách hàng với vị thế của đối thủ để chọn 1-2 trụ cột định vị sắc nét nhất."
      ]
    },
    {
      "stepTitle": "Soạn thảo Tuyên ngôn định vị (Positioning Statement)",
      "actions": [
        "Hoàn thiện khung chuẩn: Dành cho [Nhóm khách hàng], [Thương hiệu] là [Ngành hàng] mang lại [Lợi ích cốt lõi] khác biệt nhờ [Bằng chứng/Năng lực].",
        "Rút gọn thành Tagline/Slogan (tối đa 5-8 từ tiếng Việt), kiểm tra sơ bộ khả năng bảo hộ nhãn hiệu và tránh trùng lặp trên thị trường."
      ]
    },
    {
      "stepTitle": "Thiết lập 4 trụ cột Giọng văn (Brand Voice Matrix)",
      "actions": [
        "Chọn 4 đặc tính giọng văn cốt lõi và định nghĩa rõ ranh giới: 'Là [Tính chất A] - Không phải [Tính chất B quá đà]' (ví dụ: Gần gũi - Không suồng sã; Chuyên môn - Không hàn lâm).",
        "Quy định cách xưng hô nhất quán (ví dụ: Chúng tôi / Thương hiệu X - Bạn / Anh/Chị / Quý khách) theo từng cấp độ kênh."
      ]
    },
    {
      "stepTitle": "Xây dựng Ma trận Sắc thái (Tone by Context) và Từ điển từ vựng",
      "actions": [
        "Định nghĩa sự biến thiên sắc thái (Tone) cho 5 ngữ cảnh: Bài bán hàng, Bài giáo dục kiến thức, Video giải trí, Xử lý khiếu nại và Thông báo khủng hoảng.",
        "Lập danh sách Từ nên dùng (Power Words mang bản sắc thương hiệu) và Từ cấm dùng (từ sáo rỗng, từ vi phạm Luật Quảng cáo như 'tốt nhất', 'số 1' không có chứng minh)."
      ]
    },
    {
      "stepTitle": "Viết mẫu đối chiếu Trước - Sau và đóng gói Brand Voice Guide",
      "actions": [
        "Viết 3-5 cặp ví dụ thực tế (Cách viết sai lệch vs. Cách viết chuẩn Brand Voice) cho tiêu đề landing page, bài đăng Facebook và tin nhắn CSKH.",
        "Đóng gói tài liệu Brand Positioning & Voice Guide ngắn gọn (5-10 trang) kèm prompt mẫu để AI và nhân sự mới áp dụng ngay."
      ]
    }
  ],
  "rules": [
    "Công thức Tuyên ngôn định vị: Dành cho [Khách hàng mục tiêu] đang cần [Nhu cầu/Vấn đề], [Thương hiệu] là [Phân khúc] cung cấp [Giải pháp/Lợi ích] vượt trội hơn [Đối thủ] nhờ [Bằng chứng xác thực].",
    "Quy tắc 4 Cặp ranh giới Brand Voice: Mỗi tính chất giọng văn bắt buộc có cặp đối xứng 'Nên làm (Do)' và 'Tránh làm (Don't)' để không bị hiểu sai khi triển khai.",
    "Quy tắc Nhất quán Voice - Linh hoạt Tone: Brand Voice (tính cách) giữ cố định 100%, còn Tone (cảm xúc) điều chỉnh theo tâm trạng người đọc tại từng điểm chạm."
  ],
  "pitfalls": [
    "Định vị chung chung bằng các từ 'chất lượng cao', 'uy tín hàng đầu', 'giá tốt' mà không có bằng chứng hoặc phân khúc cụ thể.",
    "Chọn quá nhiều tính cách mâu thuẫn nhau (vừa sang trọng quý tộc vừa hài hước bình dân) khiến khách hàng bối rối.",
    "Chỉ viết lý thuyết trừu tượng mà không có bảng từ vựng mẫu, quy tắc xưng hô và ví dụ Trước - Sau cho người viết nội dung."
  ],
  "checklist": [
    "Bản Tuyên ngôn định vị thương hiệu (Positioning Statement) và Bộ 3 trụ cột giá trị cốt lõi.",
    "Ma trận Brand Voice 4 đặc tính (kèm ranh giới Nên/Không nên) và Ma trận Tone theo 5 ngữ cảnh.",
    "Bảng Từ điển thương hiệu (Từ khóa ưu tiên, Cách xưng hô, Danh sách từ cấm dùng).",
    "Bộ 5 mẫu nội dung đối chiếu Trước - Sau áp dụng thực tế cho Web, Social và CSKH."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
