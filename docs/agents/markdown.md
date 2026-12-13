# Quy ước markdown: heading và mục lục

> Phần chi tiết của `AGENTS.md` § 2 và § 2b. Đọc khi viết hoặc đổi heading trong note, hoặc khi thêm mục lục.

## Heading khái niệm: `Tên tiếng Việt (English term)`

Áp dụng cho mọi heading đặt tên một khái niệm hay chủ đề trong note bài giảng, `notes/`, `knowledge-base/`,
note ôn chương, knowledge map. Lý do: đề thi và slide thường dùng thuật ngữ tiếng Anh, heading tiếng Việt
thuần thì người đọc không nối được.

| Tình huống | Viết | Không viết |
|---|---|---|
| Heading tiếng Việt | `### 5. Phân mảnh — nội và ngoại (Fragmentation — Internal/External)` | `### 5. Phân mảnh — nội và ngoại` |
| Thuật ngữ đang nằm lẫn trong heading | `### 3. Chuyển đổi địa chỉ (Address binding)` | `### 3. Chuyển đổi địa chỉ — address binding` |
| Có phần liệt kê sau dấu `:` | `### 8. Cài đặt bảng trang (Page table implementation): PTBR, TLB và EAT` | ngoặc dồn cuối, xa tên khái niệm |
| Slide/giáo trình chỉ dùng tiếng Anh | `### 11. Swapping` | tự dịch ra `Hoán đổi (Swapping)` |

- Thuật ngữ lấy đúng như slide/giáo trình; không có thì dùng thuật ngữ chuẩn của giáo trình gốc, không tự chế.
- Ngoặc đặt ngay sau tên khái niệm, thứ tự trong ngoặc khớp thứ tự tiếng Việt. Nhiều khái niệm thì nối bằng `&` hoặc `/`.
- Không áp dụng cho heading cấu trúc (`## Mục lục`, `#### 📚 Lý thuyết`, `## Tự kiểm tra`…) và heading câu hỏi của FAQ.
- Đổi heading là đổi anchor: sinh lại mục lục, rồi `grep` cả repo tìm link tới anchor cũ để sửa theo.

## Mục lục

| Trường hợp | Có mục lục? |
|---|---|
| ≥ 5 mục `##`, hoặc > 100 dòng | ✅ Bắt buộc |
| `IMPORTANT_NOTES.md` | ✅ Luôn có, vì file lớn dần suốt học kỳ |
| 3–4 mục, file ngắn | Tuỳ, nghiêng về có nếu file sẽ dài thêm |
| < 3 mục, hoặc dưới 40 dòng | ❌ Không |
| `flashcards.md`, `cheatsheet*.md`, `AGENTS.md` | ❌ Không |

- Đặt ngay sau tiêu đề `#` và bảng thông tin đầu file, trước mục nội dung đầu tiên, ngăn trên dưới bằng `---`.
- Chỉ lấy `##` và `###`, gạch đầu dòng, thụt hai khoảng cho `###`.
- Anchor sinh bằng `scripts/toc.py gen <file>`, không viết tay: ký tự như `§`, `→`, `⚠️` bị bỏ nên rất dễ tính nhầm.
