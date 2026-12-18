#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="151"
SKILL_SLUG="mkt-brand-positioning-voice-guide"
REPO_URL="https://github.com/vbc-official/mkt-brand-positioning-voice-guide.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Thông tin doanh nghiệp & Sản phẩm" "Ngành hàng, danh mục sản phẩm/dịch vụ chủ lực, lợi thế cạnh tranh (USP/RTB) và mức giá."
  printf '  - %s: %s\n' "Chân dung khách hàng mục tiêu" "Nhân khẩu học, nỗi đau (Pain Points), động lực mua hàng và ngôn ngữ đời thường khách hàng sử dụng."
  printf '  - %s: %s\n' "Bối cảnh cạnh tranh" "3-5 đối thủ trực tiếp, cách họ đang định vị và khoảng trống thị trường chưa được khai thác."
  printf '  - %s: %s\n' "Tầm nhìn, Sứ mệnh & Tính cách mong muốn" "3-5 tính từ mô tả hình mẫu thương hiệu (ví dụ: Chuyên gia tận tâm, Trẻ trung thực tế, Sang trọng tối giản)."
  printf '  - %s: %s\n' "Kênh truyền thông chính" "Website, Facebook, TikTok, Zalo OA, Email hoặc bao bì để phân bổ sắc thái giọng điệu theo ngữ cảnh."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Bản Tuyên ngôn định vị thương hiệu (Positioning Statement) và Bộ 3 trụ cột giá trị cốt lõi."
  printf '%s\n' "2. [ ] Ma trận Brand Voice 4 đặc tính (kèm ranh giới Nên/Không nên) và Ma trận Tone theo 5 ngữ cảnh."
  printf '%s\n' "3. [ ] Bảng Từ điển thương hiệu (Từ khóa ưu tiên, Cách xưng hô, Danh sách từ cấm dùng)."
  printf '%s\n' "4. [ ] Bộ 5 mẫu nội dung đối chiếu Trước - Sau áp dụng thực tế cho Web, Social và CSKH."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
