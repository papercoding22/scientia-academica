# SKILLS — Danh mục skill của repo

Tra nhanh skill nào làm gì. Gọi bằng `$<tên-skill>` trong Codex, `/<tên-skill>` trong Claude Code, hoặc nói tự nhiên như cột *Câu gọi mẫu*.
Chi tiết từng skill ở `.claude/skills/<tên>/SKILL.md`.

---

## Tra nhanh

| Skill | Làm gì | Câu gọi mẫu |
|---|---|---|
| [`new-course`](.claude/skills/new-course/SKILL.md) | Tạo môn mới, nối vào 5 file đang giữ danh sách môn | *thêm môn IT008, GV …* |
| [`slide-knowledge-map`](.claude/skills/slide-knowledge-map/SKILL.md) | Đọc hết slide, lập bản đồ kiến thức có dẫn chiếu slide | *lập knowledge map môn IE103* |
| [`new-lecture`](.claude/skills/new-lecture/SKILL.md) | Transcript + slide → note buổi học, gợi ý thi, deadline, flashcard | *xử lý buổi 6 môn IT007* |
| [`study-tutor`](.claude/skills/study-tutor/SKILL.md) | Gia sư hỏi đáp nhiều lượt, cuối phiên đề xuất FAQ/flashcard | *kèm tôi chương 5 IT007* |
| [`faq-answer`](.claude/skills/faq-answer/SKILL.md) | Trả lời nhanh, dồn câu hỏi vào `faqs-<chương>.md` | *tập trung chương 3, trả lời nhanh* |
| [`add-note-image`](.claude/skills/add-note-image/SKILL.md) | Chèn ảnh có sẵn vào đúng mục của ghi chú, giữ ảnh gốc và tránh trùng | *thêm hình bounded waiting vào L05 IT007* |
| [`illustrate-concept`](.claude/skills/illustrate-concept/SKILL.md) | Tạo hình giải thích khái niệm, kiểm tra nội dung rồi chèn vào đúng mục của note | *tạo hình address binding và thêm vào L08 IT007* |
| [`illustrate-mechanism`](.claude/skills/illustrate-mechanism/SKILL.md) | Tạo hình cho thấy các thành phần và trạng thái thay đổi khi cơ chế hoạt động, rồi chèn vào note | *minh họa cơ chế dynamic loading từng bước vào L08 IT007* |
| [`concept-mindmap`](.claude/skills/concept-mindmap/SKILL.md) | Vẽ mind map một concept: khái niệm ngắn gọn và các ý cốt lõi; chèn vào note khi được yêu cầu | *vẽ mind map cho address binding* |
| [`new-assignment`](.claude/skills/new-assignment/SKILL.md) | Dựng `aN/` · `labN/`, trích đề từ transcript, ghi hạn nộp | *thầy giao bài tập 8 IE105* |
| [`new-project`](.claude/skills/new-project/SKILL.md) | Dựng `projects/prjN/`, trích đề + tiêu chí chấm + các mốc, nối `admin/tasks-<kỳ>.md` và Notion | *thầy giao đồ án nhóm IE101* |
| [`assignment-guide`](.claude/skills/assignment-guide/SKILL.md) | Sinh `GUIDE.md` — các bước + tiêu chí chấm; yêu cầu thì làm luôn bài hoàn chỉnh | *bài tập 5 IE105 làm thế nào* |
| [`exam-map`](.claude/skills/exam-map/SKILL.md) | Đề mẫu → map câu về chương/slide + exam blueprint | *phân tích đề mẫu IE105* |
| [`exam-study-guide`](.claude/skills/exam-study-guide/SKILL.md) | Chắt lọc kiến thức một chương từ đề mẫu, kèm đáp án, giải thích từng câu và dẫn chiếu nguồn | *tổng hợp kiến thức chương 5 IT007 từ đề mẫu và hướng dẫn từng câu* |
| [`exam-cheatsheet`](.claude/skills/exam-cheatsheet/SKILL.md) | Chắt lọc một/vài câu trong guide chương thành mục cheatsheet: công thức, các bước, kiểm tra, bẫy từng phương án | *chắt lọc câu 20 chương 7 IT007 ra cheatsheet* |
| [`exam-plan`](.claude/skills/exam-plan/SKILL.md) | Đọc lịch, xếp buổi ôn lùi từ ngày thi, tạo task Notion + sự kiện Google Calendar | *lên kế hoạch ôn thi IT007 và IE105* |
| [`replan-late`](.claude/skills/replan-late/SKILL.md) | Xếp lại nhanh task trễ tiến độ vào khung trống trước hạn/ngày thi; dời cùng lúc repo, Notion, Calendar | *planning lại các việc bị trễ* |
| [`notion-tasks`](.claude/skills/notion-tasks/SKILL.md) | Đồng bộ bài nộp, lịch thi từ `admin/tasks-<kỳ>.md` lên Notion và Google Calendar; tạo task lẻ | *đồng bộ Notion* · *đồng bộ lịch* |
| [`task-add`](.claude/skills/task-add/SKILL.md) | Ghi nhanh việc mới có hạn vào `admin/tasks-<kỳ>.md`, kiểm tra trùng, rồi đề xuất lên Notion/Calendar | *thầy giao BT05 IE221, hạn 21/12 20:00* |
| [`task-status`](.claude/skills/task-status/SKILL.md) | Cập nhật trạng thái task theo lời bạn: ghi `admin/tasks-<kỳ>.md`, rồi đẩy Status lên Notion | *T015 xong rồi* · *đã nộp bài tập 8 IE105* |
| [`task-summary`](.claude/skills/task-summary/SKILL.md) | Tóm tắt việc cần làm, hạn nộp, lịch thi và mốc nhóm; chỉ rõ quá hạn/chưa rõ hạn | *tóm tắt task và deadline tuần này* |
| [`tidy-files`](.claude/skills/tidy-files/SKILL.md) | Đổi tên, xếp file thả tay vào đúng thư mục | *tôi vừa thả file vào IE103, dọn giúp* |

Ngoài repo còn skill dùng chung `lecture-analyzer`, được `new-lecture` dùng khi có transcript.

---

## Dùng skill nào, lúc nào

```mermaid
flowchart LR
  A[Đầu môn<br/>new-course] --> B[Có slide<br/>slide-knowledge-map]
  B --> C[Sau buổi học<br/>new-lecture]
  C --> D[Học lại<br/>study-tutor · faq-answer]
  C --> E[Có bài tập<br/>new-assignment]
  E --> F[Bí cách làm<br/>assignment-guide]
  E --> N[notion-tasks]
  C --> P[Có đồ án<br/>new-project]
  P --> N
  D --> G[Có đề mẫu<br/>exam-map]
  D --> H[Ôn từng chương từ đề<br/>exam-study-guide]
  G --> H
  G --> X[Biết ngày thi<br/>exam-plan]
  X --> N
```

| Giai đoạn | Skill | Ghi vào đâu |
|---|---|---|
| Đầu môn / đầu kỳ | `new-course` → `slide-knowledge-map` | thư mục môn · `materials/` map |
| Sau mỗi buổi | `new-lecture` | `lectures/` · `IMPORTANT_NOTES.md` · `admin/tasks-<kỳ>.md` · `exam-prep/` |
| Học lại, hỏi đáp | `study-tutor` · `faq-answer` | `exam-prep/faqs-*.md` · flashcard (sau khi duyệt) |
| Bổ sung ảnh minh họa | `add-note-image` | ghi chú liên quan · ảnh gốc hoặc `images/` phù hợp |
| Tạo hình giải thích khái niệm | `illustrate-concept` | ghi chú liên quan · ảnh mới trong `images/` cạnh note |
| Minh họa cơ chế hoạt động | `illustrate-mechanism` | ghi chú liên quan · ảnh diễn biến trong `images/` cạnh note |
| Tóm tắt một concept bằng mind map | `concept-mindmap` | hình trong chat · `images/` và note khi yêu cầu chèn |
| Có bài tập / lab | `new-assignment` → `assignment-guide` | `assignments/<aN\|labN>/` · `admin/tasks-<kỳ>.md` |
| Có đồ án | `new-project` → `notion-tasks` | `projects/prjN/` · `admin/tasks-<kỳ>.md` · Notion |
| Ôn thi | `exam-map` · `exam-study-guide` · `exam-cheatsheet` · `exam-plan` | `exam-prep/` · Notion · Google Calendar (lịch `Work`) |
| Quản lý việc | `notion-tasks` | `admin/tasks-<kỳ>.md` → Notion ☕ Tasks · Google Calendar `Work` |
| Vừa được giao việc | `task-add` | `admin/tasks-<kỳ>.md` → Notion · Calendar |
| Vừa nộp bài / xong buổi ôn | `task-status` | `admin/tasks-<kỳ>.md` · Notion `Status` |
| Lỡ buổi, có việc trễ tiến độ | `replan-late` | `admin/tasks-<kỳ>.md` (*Hạn*) · Notion `Deadline` · sự kiện lịch `Work` |
| Xem việc cần làm và deadline | `task-summary` | báo cáo trong chat; snapshot khi yêu cầu lưu |
| Lỡ thả file lung tung | `tidy-files` | đúng thư mục theo [`docs/agents/naming.md`](docs/agents/naming.md) |

---

## Script đi kèm

Skill gọi các script này; tự chạy được khi cần.

| Script | Việc |
|---|---|
| `scripts/new-course.sh` | Dựng khung môn học (dùng bởi `new-course`) |
| `scripts/new-lecture.sh` | Tạo file `_raw`, nạp `.vtt` Teams (dùng bởi `new-lecture`) |
| `scripts/new-assignment.sh` | Dựng mục nộp, copy file Word đúng mẫu tên (dùng bởi `new-assignment`) |
| `scripts/new-project.sh` | Dựng thư mục đồ án `prjN/` (dùng bởi `new-project`) |
| `scripts/check-layout.sh` | Tìm file sai chỗ / sai tên (dùng bởi `tidy-files`) |
| `scripts/toc.py gen\|check` | Sinh / kiểm tra mục lục markdown |
| `scripts/tasks-overview.py` | Cấp ID `T<nnn>` cho task mới, xếp task của `admin/tasks-<kỳ>.md` vào 6 nhóm, tính lại *Còn lại*, sinh nhóm Quan trọng (dùng bởi `task-add`, `notion-tasks`, `task-status`, `exam-plan`, `new-*`) |
| [`scripts/note-image.py`](scripts/note-image.md) | Mẫu concept/mechanism/mindmap → SVG → PNG; sinh Markdown với bullet Đọc hình, dùng chung cho các skill hình ảnh |
| `scripts/peek.py` | Xem nhanh `.pdf` / `.docx` / `.pptx` / `.xlsx` / `.vtt` |
| `scripts/slides-to-md.py` | Dựng bộ đệm text của PDF trong `materials/` → `.cache/md/` để `grep` |

---

## Thêm skill mới

1. Tạo **một** file `.claude/skills/<tên>/SKILL.md` — `.agents/skills` là symlink nên Codex tự thấy.
2. Thêm dòng vào bảng *Tra nhanh* ở trên. Không cần sửa `AGENTS.md`: AI tự thấy skill qua phần `description`.
