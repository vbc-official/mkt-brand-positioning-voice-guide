# Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)

> **Nhóm chuyên môn:** SEO, Nội dung, Social & Thương hiệu | **Kho độc lập:** `vbc-official/mkt-brand-positioning-voice-guide` | **Giấy phép:** MIT

Hướng dẫn xác lập tuyên ngôn định vị thương hiệu, giá trị cốt lõi, chân dung khách hàng mục tiêu và bộ quy tắc Giọng văn (Brand Voice & Tone) nhất quán trên mọi điểm chạm truyền thông tại thị trường Việt Nam.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 5 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp mới ra mắt thương hiệu hoặc tái định vị (Rebranding) cần tài liệu chuẩn để đội ngũ nội dung và agency thực thi đồng nhất.
- Nội dung truyền thông trên website, fanpage, sàn TMĐT và CSKH bị rời rạc, mỗi người viết một kiểu thiếu bản sắc.
- Thương hiệu mở rộng sang phân khúc khách hàng mới hoặc kênh mới (TikTok, LinkedIn) và cần điều chỉnh sắc thái giọng điệu (Tone) phù hợp.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mkt-brand-positioning-voice-guide` để thực hiện: Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Xây dựng Định vị thương hiệu và Tài liệu Giọng văn (Brand Voice)."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Luật Sở hữu trí tuệ 2005 (sửa đổi, bổ sung 2022) về bảo hộ nhãn hiệu, tên thương mại và khẩu hiệu (Slogan).
- Luật Quảng cáo 2012 và Luật sửa đổi, bổ sung một số điều của Luật Quảng cáo số 75/2025/QH15 (hiệu lực từ 01/01/2026) về tính trung thực, không gây nhầm lẫn trong tuyên bố thương hiệu.
- Mô hình định vị thương hiệu (Positioning Statement, Brand Archetype, Value Proposition Canvas) và chuẩn Brand Voice Matrix.

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Thông tin doanh nghiệp & Sản phẩm** | Ngành hàng, danh mục sản phẩm/dịch vụ chủ lực, lợi thế cạnh tranh (USP/RTB) và mức giá. |
| **Chân dung khách hàng mục tiêu** | Nhân khẩu học, nỗi đau (Pain Points), động lực mua hàng và ngôn ngữ đời thường khách hàng sử dụng. |
| **Bối cảnh cạnh tranh** | 3-5 đối thủ trực tiếp, cách họ đang định vị và khoảng trống thị trường chưa được khai thác. |
| **Tầm nhìn, Sứ mệnh & Tính cách mong muốn** | 3-5 tính từ mô tả hình mẫu thương hiệu (ví dụ: Chuyên gia tận tâm, Trẻ trung thực tế, Sang trọng tối giản). |
| **Kênh truyền thông chính** | Website, Facebook, TikTok, Zalo OA, Email hoặc bao bì để phân bổ sắc thái giọng điệu theo ngữ cảnh. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Thông tin doanh nghiệp & Sản phẩm": "<Ngành hàng, danh mục sản phẩm/dịch vụ chủ lực, l>",
  "Chân dung khách hàng mục tiêu": "<Nhân khẩu học, nỗi đau (Pain Points), động lực m>",
  "Bối cảnh cạnh tranh": "<3-5 đối thủ trực tiếp, cách họ đang định vị và k>",
  "Tầm nhìn, Sứ mệnh & Tính cách mong muốn": "<3-5 tính từ mô tả hình mẫu thương hiệu (ví dụ: C>",
  "Kênh truyền thông chính": "<Website, Facebook, TikTok, Zalo OA, Email hoặc b>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Phân tích bối cảnh và xác định lợi thế khác biệt (RTB)
  - Tổng hợp điểm mạnh thực chất của sản phẩm/dịch vụ (Reason to Believe - RTB) dựa trên bằng chứng đo lường được thay vì tính từ sáo rỗng.
  - Đối chiếu nhu cầu chưa được đáp ứng của khách hàng với vị thế của đối thủ để chọn 1-2 trụ cột định vị sắc nét nhất.

### Bước 2: Soạn thảo Tuyên ngôn định vị (Positioning Statement)
  - Hoàn thiện khung chuẩn: Dành cho [Nhóm khách hàng], [Thương hiệu] là [Ngành hàng] mang lại [Lợi ích cốt lõi] khác biệt nhờ [Bằng chứng/Năng lực].
  - Rút gọn thành Tagline/Slogan (tối đa 5-8 từ tiếng Việt), kiểm tra sơ bộ khả năng bảo hộ nhãn hiệu và tránh trùng lặp trên thị trường.

### Bước 3: Thiết lập 4 trụ cột Giọng văn (Brand Voice Matrix)
  - Chọn 4 đặc tính giọng văn cốt lõi và định nghĩa rõ ranh giới: 'Là [Tính chất A] - Không phải [Tính chất B quá đà]' (ví dụ: Gần gũi - Không suồng sã; Chuyên môn - Không hàn lâm).
  - Quy định cách xưng hô nhất quán (ví dụ: Chúng tôi / Thương hiệu X - Bạn / Anh/Chị / Quý khách) theo từng cấp độ kênh.

### Bước 4: Xây dựng Ma trận Sắc thái (Tone by Context) và Từ điển từ vựng
  - Định nghĩa sự biến thiên sắc thái (Tone) cho 5 ngữ cảnh: Bài bán hàng, Bài giáo dục kiến thức, Video giải trí, Xử lý khiếu nại và Thông báo khủng hoảng.
  - Lập danh sách Từ nên dùng (Power Words mang bản sắc thương hiệu) và Từ cấm dùng (từ sáo rỗng, từ vi phạm Luật Quảng cáo như 'tốt nhất', 'số 1' không có chứng minh).

### Bước 5: Viết mẫu đối chiếu Trước - Sau và đóng gói Brand Voice Guide
  - Viết 3-5 cặp ví dụ thực tế (Cách viết sai lệch vs. Cách viết chuẩn Brand Voice) cho tiêu đề landing page, bài đăng Facebook và tin nhắn CSKH.
  - Đóng gói tài liệu Brand Positioning & Voice Guide ngắn gọn (5-10 trang) kèm prompt mẫu để AI và nhân sự mới áp dụng ngay.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Công thức Tuyên ngôn định vị: Dành cho [Khách hàng mục tiêu] đang cần [Nhu cầu/Vấn đề], [Thương hiệu] là [Phân khúc] cung cấp [Giải pháp/Lợi ích] vượt trội hơn [Đối thủ] nhờ [Bằng chứng xác thực].
- Quy tắc 4 Cặp ranh giới Brand Voice: Mỗi tính chất giọng văn bắt buộc có cặp đối xứng 'Nên làm (Do)' và 'Tránh làm (Don't)' để không bị hiểu sai khi triển khai.
- Quy tắc Nhất quán Voice - Linh hoạt Tone: Brand Voice (tính cách) giữ cố định 100%, còn Tone (cảm xúc) điều chỉnh theo tâm trạng người đọc tại từng điểm chạm.

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] Định vị chung chung bằng các từ 'chất lượng cao', 'uy tín hàng đầu', 'giá tốt' mà không có bằng chứng hoặc phân khúc cụ thể.
- [!] Chọn quá nhiều tính cách mâu thuẫn nhau (vừa sang trọng quý tộc vừa hài hước bình dân) khiến khách hàng bối rối.
- [!] Chỉ viết lý thuyết trừu tượng mà không có bảng từ vựng mẫu, quy tắc xưng hô và ví dụ Trước - Sau cho người viết nội dung.

### Checklist đầu ra bắt buộc
- [ ] Bản Tuyên ngôn định vị thương hiệu (Positioning Statement) và Bộ 3 trụ cột giá trị cốt lõi.
- [ ] Ma trận Brand Voice 4 đặc tính (kèm ranh giới Nên/Không nên) và Ma trận Tone theo 5 ngữ cảnh.
- [ ] Bảng Từ điển thương hiệu (Từ khóa ưu tiên, Cách xưng hô, Danh sách từ cấm dùng).
- [ ] Bộ 5 mẫu nội dung đối chiếu Trước - Sau áp dụng thực tế cho Web, Social và CSKH.

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mkt-brand-positioning-voice-guide.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mkt-brand-positioning-voice-guide` (Windows) hoặc `~/.gemini/config/plugins/mkt-brand-positioning-voice-guide` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mkt-brand-positioning-voice-guide/` vào `.agents/skills/mkt-brand-positioning-voice-guide` hoặc `.claude/skills/mkt-brand-positioning-voice-guide`.

### Cấu trúc tệp trong Repository
```text
mkt-brand-positioning-voice-guide/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mkt-brand-positioning-voice-guide/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
