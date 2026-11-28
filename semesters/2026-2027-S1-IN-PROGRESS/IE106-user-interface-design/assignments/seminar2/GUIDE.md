# IE106 — Seminar 2 (chương 5 *To Err Is Human*) · Hướng dẫn cách làm

| | |
|---|---|
| Bài tập | [`README.md`](README.md) |
| Buổi học | [L01](../../lectures/L01-course-introduction.md#3-seminar-nhóm-group-seminar) · 2026-10-30 (giao đề) · báo cáo ở buổi 5 |
| **Hạn nộp** | **❓ chưa biết** — hỏi nhóm trưởng hạn gom bài (T032) |
| Ước lượng | **4–5 giờ**: đọc 2h · tóm tắt 1,5h · slide + tập nói 1h |
| Phạm vi | PDF tr.121–156 (sách tr.105–140), ~13.000 từ |

> File này hướng dẫn **cách làm** từng bước. Cần kết quả hoàn chỉnh → nhờ AI làm luôn,
> lời giải nằm ở [`SOLUTION.md`](SOLUTION.md).

---

## Mục lục

- [Đề yêu cầu gì](#đề-yêu-cầu-gì)
- [Kiến thức cần có](#kiến-thức-cần-có)
- [Bản đồ chương 5](#bản-đồ-chương-5)
- [Bước 1 — Đọc và lập dàn ý](#bước-1--đọc-và-lập-dàn-ý)
- [Bước 2 — Viết bản tóm tắt](#bước-2--viết-bản-tóm-tắt)
- [Bước 3 — Slide và phần nói](#bước-3--slide-và-phần-nói)
- [Checklist trước khi nộp](#checklist-trước-khi-nộp)

---

## Đề yêu cầu gì

Không phải dịch — là **đọc chương, rút ra chương muốn nói gì, kể lại cho lớp trong vài phút**.

> *L01, 2026-10-30 — "Dịch sách không phải là dịch toàn bộ, không phải là dịch từ từ từ từ mà mọi người dịch vắn tắt,
> nắm ý chính và báo cáo lại cho lớp nghe."*
> *— "…mọi người biết có cái phần, cái chương đó nó đang muốn truyền tải cái điều gì."*
> *— Mỗi nhóm báo cáo khoảng 10 phút, chỉ nói nội dung chính.* (`[18:45]`)

| Đầu ra | Dạng | Ghi chú |
|---|---|---|
| Bản tóm tắt chương 5 gửi nhóm trưởng | văn bản 1,5–2 trang | định dạng ❓ — hỏi nhóm trưởng (Word / Google Docs) |
| Phần slide chương 5 | **4–6 slide** | 10 phút cho **cả ch.4 + ch.5** → chương 5 chỉ có ~5 phút |
| Kịch bản nói (nếu được phân công thuyết trình) | gạch đầu dòng theo slide | |

> ⚠️ Định mức trên là **suy luận** từ "10 phút/nhóm, 2 chương" — thầy không nói số trang/số slide.

---

## Kiến thức cần có

| Cần biết | Học ở đâu |
|---|---|
| **7 giai đoạn hành động (Seven stages of action)**, gulf of execution / evaluation — chương 5 dùng nó để phân biệt slip và mistake | DOET chương 2 (PDF ~tr.61–70) |
| **Ràng buộc (Constraints)** vật lý / ngữ nghĩa / văn hoá / logic — forcing function là dạng cực đoan của nó | DOET chương 4 (phần của bạn cùng nhóm) |
| Nguyên lý **Safety** trong thiết kế giao diện — undo, xác nhận, phòng lỗi | [`Chuong 1-…Safety - 3 - Class.pdf`](<../../materials/slides/Chuong 1-Cac nguyen ly TKGD_Safety - 3 - Class.pdf>) |

Mấu nối với môn học: chương 5 chính là **lý thuyết phía sau nguyên lý Safety** trong slide chương 1.
Nói được câu này khi thuyết trình là điểm cộng — lớp đang học đúng phần đó.

---

## Bản đồ chương 5

Bản PDF là **ấn bản cũ (1988/1990)**. Số trang dưới đây là trang PDF.

| Phần | Mục con (heading trong sách) | Trang | Ý chốt |
|---|---|---|---|
| Mở đầu | — | 121–122 | Hai loại lỗi: **slip** (hành vi tự động trượt khỏi mục tiêu đúng) vs **mistake** (chọn sai mục tiêu do suy nghĩ có ý thức) |
| **Slips** | Types of slips: capture · description · data-driven · associative activation · loss-of-activation · **mode errors** | 122–126 | 6 loại slip, mỗi loại một ví dụ đời thường |
| | Detecting slips | 126–128 | Phát hiện slip cần **feedback** |
| | Design lessons from the study of slips | 128–130 | Giảm/hiện rõ mode · hộp xác nhận vô dụng vì người dùng xác nhận **hành động**, không xác nhận **đối tượng** → thay bằng **thao tác đảo ngược được** (thùng rác 7 ngày) |
| **Mistakes** | Some models of human thought · The connectionist approach | 130–135 | Con người không suy luận logic — dựa vào kinh nghiệm nhớ được, khái quát quá nhanh |
| | Wide and deep / shallow / narrow structures | 135–139 | Cấu trúc cây quyết định của task (cờ vua vs menu nhà hàng) |
| | The nature of everyday tasks | 140–142 | Việc hằng ngày thường **nông hoặc hẹp** → không cần lập kế hoạch nhiều |
| | Explaining away errors · Social pressure and mistakes | 143–146 | Lỗi bị "giải thích cho qua"; áp lực xã hội/thời gian → tai nạn Tenerife 1977, Air Florida |
| **Designing for error** | (4 việc designer phải làm) · How to deal with error — and how not to | 147–148 | Hiểu nguyên nhân · cho undo · dễ phát hiện & sửa · coi thao tác là **xấp xỉ** chứ không phải "lỗi". **Cảnh báo âm thanh thường không phải lời giải** |
| | Forcing functions: **interlock · lockin · lockout** | 148–155 | Ràng buộc cứng; ví dụ ATM rút thẻ trước khi nhả tiền, lò vi sóng, cầu thang thoát hiểm, máy Nintendo |
| | A design philosophy | 156 | Tương tác là **hợp tác người–máy**; đưa tri thức ra thế giới, dùng ràng buộc, thu hẹp hai gulf |

---

## Bước 1 — Đọc và lập dàn ý

**Đầu ra:** một dàn ý 3 tầng (phần → mục → 1 câu ý chốt + 1 ví dụ của Norman), lưu tạm ở `resources/ch5-outline.md`.

**Công cụ:** PDF gốc ở `materials/books/`; muốn tìm nhanh từ khoá thì `grep` trong bộ đệm
`.cache/md/…/The Design of Everyday Things - Don Norman.md` (mỗi trang một mục `## Trang N`).

**Các bước:**
1. Đọc **tr.121–122 và tr.147, 156** trước (mở đầu + Designing for error + Design philosophy) — 15 phút,
   nắm luận điểm của cả chương trước khi sa vào ví dụ.
2. Đọc lần lượt theo bảng [Bản đồ chương 5](#bản-đồ-chương-5). Mỗi mục ghi **một câu ý chốt + tên một ví dụ**.
3. Phần *connectionist approach* và *wide/deep structures* (tr.130–139) là phần lý thuyết nặng nhất
   và ít liên quan UI nhất → đọc lướt, chỉ giữ ý "việc hằng ngày nông/hẹp nên thiết kế phải giữ nó nông/hẹp".
4. Đánh dấu hình đáng dùng cho slide: hình 5.4 interlock (tr.152), 5.5 lockout (tr.153),
   5.6 hướng dẫn Nintendo (tr.155), cây quyết định wide/deep (tr.136–138).

**Thế nào là đủ:** nhìn dàn ý trả lời được *"chương 5 muốn designer làm gì khác đi?"* trong một câu.

**Bẫy thường gặp:**
- ⚠️ **Tóm tắt trên mạng phần lớn là ấn bản 2013**, chương 5 tên khác (*Human Error? No, Bad Design*)
  và có nội dung không có trong bản của lớp (phân loại lỗi rule-based/knowledge-based của Rasmussen,
  Swiss cheese model, checklist). Đem vào là lệch với sách thầy phát → chỉ bám PDF trong `materials/books/`.
- Sa đà vào ví dụ — chương có rất nhiều chuyện kể (đồng hồ bấm giờ, taxi Austin, tai nạn máy bay). Mỗi ý chỉ giữ một ví dụ.

---

## Bước 2 — Viết bản tóm tắt

**Đầu ra:** 1,5–2 trang, chia theo 3 phần Slips · Mistakes · Designing for error. Thuật ngữ gốc trong ngoặc
lần đầu xuất hiện: *lỗi trượt (slip)*, *nhầm lẫn (mistake)*, *lỗi chế độ (mode error)*, *hàm cưỡng bức (forcing function)*.

**Các bước:**
1. Mở đầu 2–3 câu: luận điểm của chương — *ai cũng mắc lỗi; thiết kế tệ biến lỗi nhỏ thành thảm hoạ*
   (ví dụ mở chương: một phím bấm sai làm loạn Sở giao dịch London).
2. **Slips**: định nghĩa → bảng 6 loại slip (tên · nghĩa · ví dụ Norman) → bài học thiết kế.
3. **Mistakes**: định nghĩa → vì sao người ta mắc (suy nghĩ không logic, giải thích cho qua, áp lực xã hội) → một ví dụ tai nạn.
4. **Designing for error**: 4 việc designer phải làm → forcing function và 3 dạng interlock/lockin/lockout (bảng) → triết lý cuối chương.
5. Kết 2 câu nối về UI hiện đại: undo / thùng rác, xác nhận xoá kèm **tên đối tượng**, hiện rõ trạng thái/mode.

**Thế nào là đủ:** người chưa đọc sách đọc bản tóm tắt **phân biệt được slip vs mistake** và kể được **một forcing function**.

**Bẫy thường gặp:** dịch từng đoạn rồi gọt — thầy dặn rõ là không dịch từng chữ. Viết từ dàn ý, không viết từ sách.

---

## Bước 3 — Slide và phần nói

**Đầu ra:** 4–6 slide ghép vào bộ slide của nhóm, kèm 3–4 gạch đầu dòng nói cho mỗi slide.

| Slide | Nội dung | Hình gợi ý |
|---|---|---|
| 1 | Chương 5 nói gì — slip vs mistake, đặt lên 7 giai đoạn hành động | sơ đồ 2 nhánh tự vẽ |
| 2 | 6 loại slip — bảng một dòng/loại | — |
| 3 | Bài học từ slip: mode hiển thị, hộp xác nhận vô dụng, undo | đoạn hội thoại xoá file (tr.129) |
| 4 | Mistakes & áp lực xã hội | — (tóm Tenerife một câu) |
| 5 | Designing for error + forcing functions | hình 5.4 / 5.5 / ATM |
| 6 | Liên hệ UI ngày nay + triết lý "hợp tác người–máy" | ảnh chụp undo/thùng rác của một app quen thuộc |

**Các bước:**
1. Hỏi nhóm trưởng template slide chung và thứ tự (ch.4 trước, ch.5 sau) để không lệch phong cách.
2. Chụp/crop hình từ PDF, lưu `images/` theo tên tiếng Anh: `ch5-interlock-nissan.png`, `ch5-lockout-stairs.png`,
   `ch5-nintendo-warning.png`, `ch5-decision-tree-wide-deep.png`. Ghi nguồn *"Norman, DOET, hình 5.x, tr. …"* dưới hình.
3. Tập nói canh giờ **≤ 5 phút**. Quá giờ thì cắt slide 4 trước — ít dính tới UI nhất.

**Thế nào là đủ:** nói hết trong 5 phút, mỗi slide một thông điệp, có ít nhất một ví dụ UI mà lớp dùng hằng ngày.

**Bẫy thường gặp:** chữ kín slide. Slide chỉ giữ từ khoá và hình; phần chữ nằm trong bản tóm tắt.

---

## Checklist trước khi nộp

- [ ] Đã hỏi nhóm trưởng: hạn gom bài · định dạng · độ dài · có phải thuyết trình không → cập nhật `README.md` và T032
- [ ] Dàn ý phủ đủ 3 phần Slips · Mistakes · Designing for error
- [ ] Tóm tắt bám **bản PDF của lớp**, không lẫn nội dung ấn bản 2013
- [ ] Thuật ngữ gốc trong ngoặc ở lần đầu; trích số trang khi dùng hình
- [ ] Slide 4–6 trang, ghép đúng template nhóm, tập nói ≤ 5 phút
- [ ] Gửi nhóm trưởng trước hạn gom bài
