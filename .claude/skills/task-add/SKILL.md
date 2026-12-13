---
name: task-add
description: Thêm nhanh một hoặc vài task có hạn vào admin/tasks-<học kỳ>.md — bài giảng viên giao, mốc đồ án, ngày thi — rồi đề xuất đưa lên Notion và Google Calendar. Dùng khi người dùng báo việc mới bằng lời như "thầy giao X, hạn Y", "thêm task …", "nhớ giúp tôi nộp … ngày …", "thi môn X ngày …"; và khi skill khác (new-lecture, new-assignment, new-project, exam-plan…) cần ghi dòng task mới. Cần dựng cả thư mục bài làm thì dùng new-assignment hoặc new-project.
---

# Thêm task vào `admin/tasks-<kỳ>.md`

Nguồn duy nhất cho luật **thêm dòng task**. Skill khác cần thêm task thì theo đúng file này.

## 1. Có đáng thành task không?

Chỉ thêm khi **chắc chắn người dùng phải làm hoặc phải có mặt**.

| Tình huống | Làm gì |
|---|---|
| Phải làm, biết hạn | Thêm dòng |
| Phải làm, chưa biết hạn (vd tiểu luận đã công bố) | Thêm dòng, *Hạn* `❓` → script xếp vào nhóm 6 |
| Kỳ thi đã xác nhận là có | Thêm dòng `Thi`, hạn `❓` nếu chưa có ngày |
| Chưa rõ có phải làm, có thi hay không; nghe không rõ trong transcript | **Không thêm.** Ghi câu hỏi vào `IMPORTANT_NOTES.md` của môn, kèm nguồn |
| Việc cá nhân tự đặt, không phải buổi ôn thi | **Không thêm.** Chế độ add của `notion-tasks` |

## 2. Có cần hỏi trước không?

- **Người dùng tự nói ra việc đó** → ghi luôn, rồi nói lại việc, ID và ngày đã quy đổi.
- **AI tự rút ra** từ transcript, slide, đề → in danh sách, chờ người dùng duyệt (*"OK trừ 2"*), rồi mới ghi:

  | # | Môn | Việc | Hạn | Căn cứ | Thêm mới / sửa dòng nào |
  |---|---|---|---|---|---|

Ngày tương đối → quy đổi theo ngày của buổi học hoặc lúc người dùng nói. Không đủ căn cứ thì để `❓` và hỏi, không đoán.

## 3. Tìm dòng trùng

Trước khi thêm, đọc mọi dòng **cùng môn** trong file (nhóm 1, 2, 3, 5, 6). Cùng một việc dù tên hơi khác
→ **cập nhật dòng đó** (hạn, khoá, link), giữ ID. Không chắc có phải cùng việc → hỏi.

## 4. Ghi dòng

Thêm vào nhóm 1, để script tự chuyển nhóm:

| Cột | Ghi gì |
|---|---|
| *ID*, *Còn lại* | Để trống |
| *Hạn* | `YYYY-MM-DD [HH:MM]` hoặc `❓` |
| *Loại* | `Hạn nộp` · `Thi` · `Ôn thi` |
| *Việc* | Tên ngắn giảng viên gọi, link tới thư mục bài nếu có |
| *Trạng thái* | `⬜ chưa làm`; dòng `Thi` để `—` |
| *Khoá* | `<MÃ>/<thư mục bài>` đúng từng chữ (`IE106/seminar2`). Chưa có thư mục → đặt theo tên thư mục **sẽ** tạo (`docs/agents/naming.md`). Thi: `<MÃ>/exam-mid`, `exam-final` |
| *Ghi chú* | **Nguồn + tối đa một lưu ý, khoảng 100 ký tự**: `L02 2026-11-06 [01:03:26] · nộp PDF`. Trích dẫn, suy luận, yêu cầu chi tiết để ở README bài hoặc note buổi học |

Chạy `scripts/tasks-overview.py admin/tasks-<kỳ>.md`. Script báo trùng khoá → quay lại bước 3.

## 5. Sau khi ghi

1. Bài có thư mục → điền ID vào dòng **Task** của README bài và cột *Task* ở README môn. Hai nơi đó **chỉ giữ ID**, không chép trạng thái.
2. Commit: `<MÃ MÔN>: thêm task <ID> — <việc>` (gộp vào commit của skill đang gọi nếu có).
3. Task **có ngày** → đề xuất `notion-tasks` ngay, chỉ cho các dòng vừa thêm, in luôn bảng xem trước. Task hạn `❓` thì chưa cần.
4. Báo lại kèm ID. Đây là bài phải làm mà chưa có thư mục → hỏi có muốn dựng bằng `new-assignment` / `new-project` không.
