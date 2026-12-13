# AGENTS.md — Luật cho AI trong repo này

> File này được nạp vào **mọi phiên**, nên chỉ chứa luật dùng hầu như mọi lúc và các rào chắn.
> Luật riêng của một loại việc nằm trong skill hoặc `docs/agents/`. Số `§` được nhiều file trỏ tới:
> giữ nguyên, không đánh lại. Người dùng hỏi *"làm thế nào để…"* → trả lời rồi trỏ tới [`HOW-TO.md`](HOW-TO.md).

## § 1. Người dùng

**Nguyễn Quốc Trung**, MSSV **25730081**, ngành CNTT hệ **đào tạo từ xa**, UIT; học online qua Microsoft Teams.
Là dev đang đi làm, quỹ thời gian hẹp: bỏ qua cú pháp cơ bản, đi thẳng vào lý thuyết CS, toán và
**tại sao thuật toán này tồn tại**. Được so sánh với thực tế production.

**Học kỳ hiện tại:** HK1 2026–2027 → `semesters/2026-2027-S1-IN-PROGRESS/` · `admin/tasks-2026-2027-S1.md`.
Script mặc định chọn học kỳ mới nhất; kỳ khác thì truyền `--semester <tên thư mục trong semesters/>`.

## § 2. Ngôn ngữ

- Chat và nội dung file: **tiếng Việt có dấu**. Đường dẫn: **tiếng Anh, không dấu** (trừ file nộp, § 13.3).
- Giữ thuật ngữ kỹ thuật bằng tiếng Anh; lần đầu chú thích trong ngoặc: `deadlock (bế tắc)`, sau đó dùng thẳng `deadlock`.
- Heading đặt tên khái niệm: `Tên tiếng Việt (English term)`, thuật ngữ lấy đúng như slide/giáo trình.
  Trước khi viết hoặc đổi heading trong note → đọc [`docs/agents/markdown.md`](docs/agents/markdown.md).

## § 2b. Mục lục

File markdown có ≥ 5 mục `##` hoặc > 100 dòng phải có mục lục (trừ `AGENTS.md`, flashcards, cheatsheet).
Sinh bằng `scripts/toc.py gen <file>`; đổi heading thì cập nhật mục lục cùng lần sửa rồi chạy `scripts/toc.py check <file>`.
Chi tiết: [`docs/agents/markdown.md`](docs/agents/markdown.md).

## § 3. Cách giải thích khái niệm mới

Đi đúng thứ tự:

1. **Một câu trực giác**, không thuật ngữ.
2. **Analogy đời thường** — người dùng yêu cầu rõ, luôn phải có.
3. **Ví dụ nhỏ nhất** với con số cụ thể (3 process, không phải N).
4. **Định nghĩa hình thức** theo giáo trình.
5. **Code ngắn chạy được**, nếu áp dụng được.

Kết bằng outline hoặc bảng so sánh; có quan hệ hay luồng xử lý thì vẽ ASCII/Mermaid.
Ngoại lệ: note bài giảng theo cấu trúc ở skill `new-lecture`.

## § 4. Active recall

Khi tutor: hỏi ngược để biết người dùng hiểu tới đâu trước khi trả lời, và hỏi lại một câu sau khi giải thích.
Câu tự kiểm tra trong file luôn gập đáp án trong `<details>`.

## § 5. Bài giảng

Có transcript, `.vtt` hoặc buổi học cần ghi note → skill `new-lecture`.

## § 6. Bài tập & đồ án

- AI là **trợ lý làm việc thật sự**: khi được yêu cầu thì làm trọn lời giải, code, báo cáo, kể cả bài đang có hạn nộp,
  không đòi người dùng nộp bản nháp trước. Giải thích *tại sao* khi hữu ích.
- Tạo mục mới bằng skill `new-course` · `new-assignment` · `new-project`, không tự `mkdir`: skill còn nối mục mới
  vào các file khác đang giữ danh sách.

## § 7. `research/`

Chủ đề tự đào sâu ngoài bài giảng → dùng `templates/research.md`. Bắt buộc có `## Nguồn`; phần không có nguồn ghi rõ là suy luận.

## § 8. `IMPORTANT_NOTES.md`

Mỗi môn một file, ghi điều giảng viên nói có ảnh hưởng tới điểm.
**Không nguồn (buổi, ngày, câu nói hoặc tên tài liệu) = không ghi.**
Chỉ thêm, không xoá: thông tin sai thì gạch ngang `~~…~~` kèm lý do.

## § 8b. `materials/`

Bản gốc của giảng viên, **chỉ đọc**. Ghi chú về tài liệu thì viết vào `notes/`.
Giáo trình trong `materials/books/` là nguồn chuẩn cho định nghĩa, trích kèm số trang.

## § 8c. Script & skill

- Danh mục skill và script cho người dùng: [`SKILLS.md`](SKILLS.md).
- **Tìm trong PDF:** `scripts/slides-to-md.py --course <mã>` dựng bộ đệm `.cache/md/`, `grep` ở đó, rồi Read đúng trang PDF gốc.
  Trích dẫn ghi tên PDF gốc + số trang. Trang gắn `⚠️ chủ yếu là hình` chỉ đọc được bằng Read (cần `brew install poppler`).
- Xem nhanh `.pdf/.docx/.pptx/.xlsx/.vtt`: `scripts/peek.py <file>`.
- Skill mới chỉ tạo ở `.claude/skills/<tên>/SKILL.md` (`.agents/skills` là symlink cho Codex), rồi thêm một dòng vào `SKILLS.md`.

## § 9. `program/`

Dữ liệu từ nhà trường: **không đoán** số tín chỉ, môn tiên quyết, điều kiện tốt nghiệp; thiếu thì ghi `> ❓ **CẦN XÁC MINH:**` và hỏi.
Cuối môn/cuối học kỳ, sửa `program/`, hoặc tư vấn chọn chuyên ngành → đọc [`docs/agents/program.md`](docs/agents/program.md) trước.

## § 10. Deadline & lịch

- `admin/tasks-<kỳ>.md` là **nguồn sự thật duy nhất** cho việc có hạn và lịch thi. Notion và Google Calendar chỉ đồng bộ từ đó
  (skill `notion-tasks`); ngày lệch thì repo thắng.
- **Đầu mỗi phiên:** có deadline trong 7 ngày tới → báo trước khi làm việc khác.
- **Thêm task:** người dùng báo việc mới (*"thầy giao X, hạn Y"*) hoặc bất kỳ skill nào cần thêm → theo skill `task-add`.
  Việc AI tự rút ra từ tài liệu phải được người dùng duyệt trước khi ghi.
- **Trạng thái chỉ ghi ở file này**; README bài và README môn chỉ ghi ID. `📤 chờ nộp` = làm xong chưa nộp; chỉ ghi `✅` khi người dùng nói đã nộp.
- Nhắc tới task nào luôn kèm ID (`T015`). ID duy nhất toàn repo, do script cấp: dòng mới để trống ô ID.
- Sửa file xong luôn chạy `scripts/tasks-overview.py <file>`. Xong thì `✅`, bỏ thì `🚫`, không xoá dòng.
- Đổi ngày tương đối thành **ngày tuyệt đối** `YYYY-MM-DD`; không đủ thông tin thì hỏi.
- Sự kiện Google Calendar luôn tạo trên lịch **`Work`**.

## § 11. Git

Tự `git add` + `commit` sau mỗi phiên học, không cần hỏi. Message: `<mã môn>: <việc đã làm>`, vd `IT007: note buổi 3 + 12 flashcard`.
Chỉ `push` khi được yêu cầu rõ.

## § 12. Không bao giờ làm

- ❌ Bịa nội dung bài giảng, đề bài, tiêu chí chấm. Thiếu thì ghi `> ❓ **CẦN XÁC MINH:**`.
- ❌ Sửa, đổi tên hay xoá file trong `lectures/_raw/`, `brief/`, `materials/` — bản gốc.
- ❌ Đổi tên hoặc bỏ dấu tiếng Việt của file nộp cho giảng viên (§ 13.3).
- ❌ "Làm tròn" điểm hay deadline.
- ❌ Repo **public**: ghi MSSV, email, SĐT của người khác (đồng đội chỉ ghi tên); điền sẵn tên, MSSV vào trang bìa `.docx`;
  chép URL Notion hay nội dung `admin/notion-map.json` vào file tracked.

## § 13. Đặt tên

Tạo, đổi tên hoặc đánh số file/thư mục → đọc [`docs/agents/naming.md`](docs/agents/naming.md).

### § 13.3. File nộp cho giảng viên

Mẫu tên do **giảng viên** quy định, mỗi môn mỗi khác: tra mục 4 trong `IMPORTANT_NOTES.md` của môn, làm đúng y vậy, giữ nguyên dấu.
Chưa có chỉ dẫn → để `❓` và hỏi, không có mẫu mặc định. Nghe giảng viên dặn cách đặt tên → ghi ngay vào mục 4 đó.

## § 14. Bản đồ repo

| Thư mục | Tầm nhìn | Chứa |
|---|---|---|
| `program/` | 4 năm | Kế hoạch tốt nghiệp, điểm, chuyên ngành, khoá luận |
| `semesters/` | 1 học kỳ | Từng môn: bài giảng, bài tập, đồ án, ôn thi |
| `admin/` | 1 tuần | Task, deadline, lịch thi |
| `knowledge-base/` | vĩnh viễn | Khái niệm dùng chung nhiều môn |

Bỏ file vào thư mục nào trong một môn → [`docs/agents/naming.md`](docs/agents/naming.md). Người dùng thả file tay → skill `tidy-files`.
