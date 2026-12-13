---
name: assignment-guide
description: Sinh file GUIDE.md hướng dẫn chi tiết từng bước cách thực hiện một bài tập, dựa trên đề bài đã có trong aN/README.md cộng lời giảng viên trong transcript — phương pháp, tiêu chí chấm, bẫy hay mắc. Khi người dùng yêu cầu, làm luôn bài hoàn chỉnh (lời giải, code, bảng, mô hình). Dùng khi người dùng nói "hướng dẫn làm bài tập N", "bài này làm thế nào", "chỉ tôi cách làm", "tạo hướng dẫn cho bài tập", "không biết bắt đầu từ đâu", "làm luôn bài tập N giúp tôi", "giải hoàn chỉnh bài này".
---

# Hướng dẫn cách làm bài tập

Sinh `assignments/aN/GUIDE.md` — các bước thực hiện, tiêu chí chấm, bẫy hay mắc.
Khi người dùng muốn có kết quả, **làm luôn bài hoàn chỉnh** (`AGENTS.md` § 6).

---

## Mục lục

- [Hai chế độ](#hai-chế-độ)
- [Bước 1 — Kiểm tra đã có đề bài chưa](#bước-1--kiểm-tra-đã-có-đề-bài-chưa)
- [Bước 2 — Gom bối cảnh](#bước-2--gom-bối-cảnh)
- [Bước 3 — Viết GUIDE.md](#bước-3--viết-guidemd)
- [Bước 3b — Làm bài hoàn chỉnh (khi được yêu cầu)](#bước-3b--làm-bài-hoàn-chỉnh-khi-được-yêu-cầu)
- [Bước 4 — Commit và báo lại](#bước-4--commit-và-báo-lại)
- [Không làm](#không-làm)

---

## Hai chế độ

| Người dùng nói | Chế độ | Đầu ra |
|---|---|---|
| *"hướng dẫn"*, *"làm thế nào"*, *"chỉ tôi cách làm"* | **Hướng dẫn** (mặc định) | `GUIDE.md` — các bước, tiêu chí, bẫy |
| *"làm luôn"*, *"giải giúp"*, *"viết hoàn chỉnh"*, *"cho tôi kết quả"* | **Làm hoàn chỉnh** | `GUIDE.md` (nếu chưa có) + lời giải đầy đủ — Bước 3b |

Đang ở chế độ hướng dẫn mà người dùng xin làm tiếp phần nào → chuyển sang làm hoàn chỉnh
phần đó, không cần hỏi lại. Không rõ người dùng muốn chế độ nào → mặc định hướng dẫn,
cuối phần báo lại đề nghị một câu: *"Muốn tôi làm luôn bài hoàn chỉnh không?"*

---

## Bước 1 — Kiểm tra đã có đề bài chưa

Đọc `assignments/aN/README.md` mục **Yêu cầu đề bài**.

Còn `❓ CHƯA CÓ ĐỀ BÀI` → **dừng lại**. Không có đề thì không hướng dẫn được,
và **tuyệt đối không bịa đề**. Báo người dùng cách lấy đề (transcript buổi học,
slide, hoặc chụp đề bỏ vào `brief/`).

---

## Bước 2 — Gom bối cảnh

Guide tốt hơn hẳn khi có bốn thứ này. Tìm đủ trước khi viết:

| Cần | Tìm ở đâu |
|---|---|
| **Lời giảng viên quanh chỗ đọc đề** | `lectures/_raw/L<nn>-*` — thầy thường nói thêm tiêu chí, gợi ý công cụ, mức độ cần đạt |
| **Kiến thức nền** | `lectures/L<nn>-*.md` · `notes/` · `materials/slides/` |
| **Quy định nộp bài** | `IMPORTANT_NOTES.md` mục 1 và 4 — tỷ trọng điểm, mẫu tên file, định dạng |
| **Bài tập cũ cùng môn** | `assignments/a*/` — bài đã nộp cho thấy giảng viên chấp nhận mức chi tiết nào |

File `.docx` → `scripts/peek.py <file>`.

> 💡 Bài đã nộp trước đó là nguồn tốt nhất để biết **độ dài và độ sâu kỳ vọng**.
> Bài 3A của IE105 ~1.400 từ, bài 3B ~3.700 từ — chênh lệch đó nói lên nhiều điều.

Lời giảng viên quý nhất là mấy câu định mức: *"mô hình có thể phức tạp, có thể đơn giản"* ·
*"không phải chỉ liệt kê cái tên là xong"* · *"không yêu cầu nắm quá sâu"*.
Trích nguyên văn vào guide, kèm nguồn.

---

## Bước 3 — Viết GUIDE.md

Dùng `templates/assignment-guide.md`, lưu thành `assignments/aN/GUIDE.md`.

**Mỗi câu hỏi viết đủ 5 phần:**

| Phần | Nội dung |
|---|---|
| **Đề hỏi** | Diễn lại bằng lời khác — đề gốc hay mơ hồ, diễn lại là đã giúp được nửa |
| **Đầu ra** | Bảng mấy cột? Đoạn văn mấy ý? Có cần ảnh chụp không? |
| **Công cụ** | Công cụ cụ thể và cách dùng |
| **Các bước** | Thao tác, đánh số — đủ để làm theo mà không phải đoán |
| **Thế nào là đủ** | Tiêu chí, trích lời giảng viên nếu có |

Thêm **Bẫy thường gặp** khi biết chỗ dễ sai. Được phép đưa ví dụ cụ thể
(tên phần mềm, lệnh, giá trị mẫu) khi nó giúp các bước rõ hơn.

**Khi người dùng xin "hướng dẫn chi tiết" một bước cụ thể có thao tác qua công cụ
GUI (SSMS, Import/Export Wizard, Enterprise Manager...)**, mở rộng đúng bước đó
(không viết lại cả guide) theo khuôn sau:

1. **Các bước thao tác đánh số**, mô tả đúng chuỗi click/gõ trong công cụ: mở gì
   trước, kiểm tra trạng thái nào (vd ngữ cảnh CSDL hiện hành ở status bar) trước
   khi chạy, refresh ở đâu vì công cụ không tự cập nhật. Viết đủ để người dùng làm
   theo được mà không phải đoán.
2. **Bảng ảnh cần chụp**, ba cột `Điểm quyết định | Chụp lúc nào | Tên file ảnh`
   (đúng mẫu đã dùng ở phần Import/Export) — liệt kê chính xác **những gì phải nhìn
   thấy trong ảnh** để chứng minh bước đã chạy đúng (câu lệnh + kết quả thực thi,
   danh sách đối tượng trong Object Explorer sau khi refresh, kết quả truy vấn kiểm
   tra...), không chỉ nói chung chung "chụp màn hình".
3. **Tên file theo quy ước nhất quán trong cả guide**: `images/<mã-gói>-<nhóm/bước>-<mô-tả>.png`
   (vd `g2-a-create-login-run.png`, `g2-a-create-login-verify.png`). Giữ cùng một
   quy ước xuyên suốt các bước liên quan để người chấm dò theo thứ tự dễ hơn.
4. Nếu bước đó có thể kiểm tra bằng truy vấn T-SQL/metadata thay vì chỉ nhìn GUI,
   nêu cả hai lựa chọn (Object Explorer và truy vấn) — truy vấn thường là bằng
   chứng khách quan hơn để đưa vào báo cáo.

**Nhớ người dùng là dev đang đi làm** (`AGENTS.md` § 1): bỏ qua bước hiển nhiên,
nói thẳng vào chỗ khó. Ước lượng thời gian thật để họ xếp lịch.

---

## Bước 3b — Làm bài hoàn chỉnh (khi được yêu cầu)

Người dùng xin làm luôn → viết kết quả đầy đủ, đúng đầu ra đề yêu cầu: bảng đã điền,
đoạn văn hoàn chỉnh, mô hình/sơ đồ, code hoặc SQL chạy được, câu lệnh kèm kết quả mong đợi.

- **Đặt ở đâu:** `assignments/aN/SOLUTION.md` (một file, chia theo câu như `GUIDE.md`).
  Code/SQL dài → file riêng trong `assignments/aN/` (vd `solution.sql`, `src/`), link từ `SOLUTION.md`.
- **Giữ tiêu chí chấm:** đối chiếu từng câu với mục *Thế nào là đủ* và lời giảng viên;
  độ dài, độ sâu bám theo bài đã nộp trước đó của môn.
- **Giải thích tại sao** ngắn gọn ở chỗ đáng học (vì sao chọn cách này, vì sao kết quả như vậy),
  không giảng lại kiến thức người dùng đã biết.
- **Phần chỉ người dùng làm được** — chụp màn hình trên máy họ, chạy lệnh trên môi trường
  của họ, số liệu phụ thuộc máy (hash file đã tải, IP, thời gian chạy) — ghi rõ thành
  checklist `## Bạn cần thao tác trên máy`, kèm giá trị/kết quả mong đợi để họ đối chiếu.
- **Thông tin thực tế không chắc chắn** (phiên bản phần mềm, URL, giá trị hash công bố)
  → ghi rõ cần kiểm tra lại, không bịa con số.
- File `.docx` nộp bài: chỉ soạn nội dung để dán vào; **không điền tên, MSSV vào trang bìa**
  trong repo (repo public — `AGENTS.md` § 6), không đổi tên file nộp (§ 13.3).

---

## Bước 4 — Commit và báo lại

```
<MÃ MÔN>: hướng dẫn cách làm bài tập <N>
<MÃ MÔN>: lời giải bài tập <N>          # khi đã làm hoàn chỉnh
```

Đã **làm hoàn chỉnh** cả bài và kiểm tra xong → đổi dòng task của bài sang `📤 chờ nộp` trong `admin/tasks-<kỳ>.md`, chạy
`scripts/tasks-overview.py`, gộp vào commit trên, và nhắc người dùng: *"còn bước nộp, hạn …"*. Còn phần người dùng phải tự
làm (ảnh chụp, thao tác máy) → `🔄 đang làm`. Chỉ đổi sang `✅` khi người dùng nói đã nộp (`task-status`).

Báo lại: đã sinh guide/lời giải cho bài nào · **lấy được tiêu chí gì từ lời giảng viên** ·
ước lượng thời gian · phần nào người dùng còn phải tự thao tác trên máy (nếu có).
Chỉ ở chế độ hướng dẫn → đề nghị làm luôn bài hoàn chỉnh nếu cần.

---

## Không làm

- ❌ **Không bịa đề bài.** Chưa có đề thì dừng, báo người dùng.
- ❌ **Không bịa tiêu chí chấm.** Không nghe giảng viên nói thì ghi là suy luận của mình.
- ❌ **Không bịa kết quả thực nghiệm** (hash, output lệnh, ảnh chụp) — cái gì phải chạy
  trên máy người dùng thì ghi là việc họ cần làm, kèm kết quả mong đợi.
- ❌ **Không viết guide dài hơn mức cần.** Người dùng đi làm, quỹ thời gian hẹp —
  guide 200 dòng cho bài 2 tiếng là phản tác dụng.
