import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
