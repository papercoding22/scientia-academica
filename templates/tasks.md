# Task — HK<n> <yyyy>–<yyyy>

| | |
|---|---|
| Học kỳ | **HK<n> <yyyy>–<yyyy>** → [`semesters/<kỳ>/`](../semesters/<kỳ>/README.md) |
| Trạng thái | ⬜ sắp học · 🔄 đang học · ✅ đã xong |
| Vai trò | **Nguồn sự thật duy nhất** cho mọi task có hạn và lịch thi của học kỳ — xem và quản lý ngay tại đây |
| Đồng bộ ra | Notion ☕ Tasks · Google Calendar lịch `Work` — skill [`notion-tasks`](../.claude/skills/notion-tasks/SKILL.md) |

> **Cách dùng:** mỗi dòng là một task. Sửa *Trạng thái* hoặc *Hạn* ngay trên dòng, thêm task mới vào
> nhóm 1, rồi chạy `scripts/tasks-overview.py` (AI tự chạy sau mỗi lần sửa) — script chuyển dòng sang
> đúng nhóm, tính lại *Còn lại* và sinh lại nhóm 4. Không xoá dòng: xong thì đổi sang `✅`.

- **ID** — `T001`, `T002`… **duy nhất trong toàn repo**, không bao giờ dùng lại. Dòng mới để **trống** ô này,
  script tự cấp số kế tiếp. Nhắc task trong prompt bằng ID: *"T015 xong rồi"*, *"dời T010 sang tối mai"*.
  ID cũng đứng đầu tên task Notion và tiêu đề sự kiện Calendar: `[T015] ANTT: …`.
- **Hạn** — ngày tuyệt đối `YYYY-MM-DD [HH:MM]`, chưa biết thì `❓`. **Còn lại** — script tự tính.
- **Loại** — `Hạn nộp` (hạn giảng viên đặt) · `Thi` · `Ôn thi` (buổi ôn tự đặt, skill `exam-plan`).
  Mốc nhóm tự đặt không ghi ở đây (README đồ án + Notion); lịch học xem ở lịch `UIT Class`.
- **Trạng thái** — `⬜ chưa làm` · `🔄 đang làm` · `📤 chờ nộp` · `✅ đã nộp` / `✅ xong` · `⚠️ trễ hạn` · `🚫 bỏ`. Dòng `Thi` để `—`.
- **Khoá** — `<MÃ>/aN` · `labN` · `prjN` · `prjN/<mốc>` · `exam-mid` · `exam-final` · `exam-…/rNN`.
  Cầu nối với Notion và Calendar trong `admin/notion-map.json` — **không đổi khoá** của dòng đã đồng bộ.
- **Ghi chú** — ngắn, khoảng 100 ký tự: nguồn (buổi, ngày), ngày nộp, điểm, ca thi. Chi tiết để ở README bài.

---

## Mục lục

- [1. Sẽ làm](#1-sẽ-làm)
- [2. Đang làm](#2-đang-làm)
- [3. Trễ tiến độ](#3-trễ-tiến-độ)
- [4. Quan trọng, đáng chú ý](#4-quan-trọng-đáng-chú-ý)
- [5. Đã xong](#5-đã-xong)
- [6. Chờ hạn](#6-chờ-hạn)

---

<!-- tasks:start — sửa dòng thoải mái, rồi chạy scripts/tasks-overview.py để xếp lại nhóm -->

> Xếp lại ngày **YYYY-MM-DD**. *Còn lại* và nhóm của từng dòng tính theo ngày này.

## 1. Sẽ làm

Chưa bắt đầu, đã có hạn · kỳ thi đã có ngày. **Thêm task mới vào đây** — hạn `❓` thì script tự chuyển xuống nhóm 6.

| ID | Hạn | Còn lại | Môn | Loại | Việc | Trạng thái | Khoá | Ghi chú |
|---|---|---|---|---|---|---|---|---|

---

## 2. Đang làm

Trạng thái `🔄` hoặc `📤` (làm xong, chờ nộp), chưa quá hạn.

| ID | Hạn | Còn lại | Môn | Loại | Việc | Trạng thái | Khoá | Ghi chú |
|---|---|---|---|---|---|---|---|---|

---

## 3. Trễ tiến độ

Quá hạn mà chưa `✅`, hoặc Trạng thái `⚠️`.

| ID | Hạn | Còn lại | Môn | Loại | Việc | Trạng thái | Khoá | Ghi chú |
|---|---|---|---|---|---|---|---|---|

---

## 4. Quan trọng, đáng chú ý

**Chỉ để xem — tự sinh, đừng sửa ở đây.** Việc `📤` chờ nộp · kỳ thi sắp tới · hạn giảng viên còn ≤ 7 ngày · hạn hôm nay/ngày mai. Task vẫn nằm ở nhóm 1–3.

Không có.

---

## 5. Đã xong

Trạng thái `✅` hoặc `🚫` · kỳ thi đã qua. Giữ làm lịch sử — không xoá dòng.

| ID | Hạn | Còn lại | Môn | Loại | Việc | Trạng thái | Khoá | Ghi chú |
|---|---|---|---|---|---|---|---|---|

---

## 6. Chờ hạn

Chắc chắn phải làm nhưng hạn còn `❓`. Có hạn thì điền vào cột *Hạn*, script tự chuyển lên nhóm 1.

| ID | Hạn | Còn lại | Môn | Loại | Việc | Trạng thái | Khoá | Ghi chú |
|---|---|---|---|---|---|---|---|---|

<!-- tasks:end -->
