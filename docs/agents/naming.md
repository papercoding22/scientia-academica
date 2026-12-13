# Đặt tên, đánh số và chỗ để file

> Phần chi tiết của `AGENTS.md` § 13 và § 14. Đọc khi tạo, đổi tên, đánh số hoặc xếp file.
> Tên **file nộp cho giảng viên** theo luật riêng ở `AGENTS.md` § 13.3.

## Tên đường dẫn: tiếng Anh, không dấu

| Loại | Quy ước | Ví dụ |
|---|---|---|
| Thư mục | `kebab-case` | `exam-prep/`, `knowledge-base/` |
| File markdown thường | `kebab-case.md` | `process-scheduling.md` |
| File quy ước đặc biệt | chữ HOA | `README.md`, `IMPORTANT_NOTES.md`, `ASSIGNMENT_TEMPLATE.docx` |
| Thư mục môn | `<MÃ MÔN>-<tên tiếng Anh>` | `IT007-operating-systems` |
| Ảnh thực hành | mô tả nội dung, trong `images/` của chính bài đó | `step3-ping-result.png` |
| Slide gắn với buổi học | tiền tố `L<nn>` khớp note, trừ khi tên gốc mang số chương | `slides/L03-cpu-scheduling.pdf` |

Tên tiếng Việt đầy đủ của môn ghi trong `README.md` của môn.

## Đánh số

Thư mục mục nộp = **tiền tố loại việc + số giảng viên đặt**, không đánh lại tuần tự: số bài có thể nhảy cóc,
có phần A/B, hoặc xen lab.

| Loại | Quy ước | Ví dụ |
|---|---|---|
| Bài tập | `a<số><phần?>/` | Bài tập 3A → `a3a/` |
| Bài thực hành / lab | `lab<số><phần?>/` | Lab 2B → `lab2b/` |
| Đồ án | `prj<số>/` | Đồ án 1 → `prj1/` |
| Loại có tên riêng do giảng viên đặt | `<prefix><số><phần?>/` | Quiz 2 → `quiz2/` |

- Tiền tố là tiếng Anh, chữ thường; chỉ thêm tiền tố mới khi giảng viên thực sự gọi như vậy.
- Tiền tố trong tên file nộp bám theo giảng viên, nên `a1/` chứa `LAB01-….pdf` là chủ ý, không phải lỗi.
- Buổi học: `L01`, `L02`… · Ngày: `YYYY-MM-DD` · Học kỳ: `2025-2026-S3` (S = Semester); thư mục trong `semesters/`
  có thêm hậu tố trạng thái, vd `-IN-PROGRESS`, `-DONE`.

## Thư mục trong một môn học

| Thư mục | Dùng khi | Có nộp không |
|---|---|---|
| `materials/` | Tài liệu giảng viên cung cấp: `syllabus/` · `slides/` · `books/` · `references/`. Chỉ đọc | Không |
| `lectures/` | Note theo từng buổi học; bản thô ở `_raw/` | Không |
| `notes/` | Note theo khái niệm, gom từ nhiều buổi | Không |
| `code/` | Thử nhanh, chạy lại ví dụ bài giảng | Không |
| `assignments/<aN, labN>/` | Bài tập hoặc lab có hạn nộp | **Có** |
| `projects/prjN/` | Đồ án, nhiều buổi, nhiều file | **Có** |
| `research/` | Tự đào sâu ngoài syllabus | Không |
| `exam-prep/` | Flashcard, cheatsheet, ôn thi | Không |

## Tài liệu: phân theo phạm vi, không theo loại file

| Phạm vi | Thư mục |
|---|---|
| Cả môn, giảng viên cung cấp | `materials/` |
| Chỉ một bài tập — đề bài | `assignments/aN/brief/` |
| Chỉ một bài tập — tài liệu phụ | `assignments/aN/resources/` |
| Chỉ một đồ án — đề bài | `projects/prjN/brief/` |
| Tự tìm được khi đào sâu | `research/` (link ở mục `## Nguồn`) |
