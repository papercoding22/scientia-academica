# IE106 — Seminar 2 · Lời giải phần chương 5

| | |
|---|---|
| Bài tập | [`README.md`](README.md) · hướng dẫn: [`GUIDE.md`](GUIDE.md) · dàn ý: [`resources/ch5-outline.md`](resources/ch5-outline.md) |
| Phạm vi | DOET chương 5 *To Err Is Human* — PDF tr.121–156 (ấn bản 1988/1990) |
| Trạng thái | ✅ Bước 2 (bản tóm tắt) · ⬜ Bước 3 (slide + kịch bản nói) |

---

## Mục lục

- [Bước 2 — Bản tóm tắt chương 5](#bước-2--bản-tóm-tắt-chương-5)
- [Bạn cần thao tác](#bạn-cần-thao-tác)
- [Vì sao viết như vậy](#vì-sao-viết-như-vậy)

---

## Bước 2 — Bản tóm tắt chương 5

> Phần nằm giữa hai đường kẻ dưới đây là **bản gửi nhóm trưởng**. Copy nguyên khối vào Word hoặc Google Docs.

---

### Chương 5. Con người thì phải mắc lỗi (*To Err Is Human*)

*Tóm tắt từ Don Norman, The Design of Everyday Things, tr.105–140.*

Chương mở đầu bằng một mẩu tin thật. Ở London, một nhân viên bấm nhầm **một phím** trên máy tính, và Sở giao dịch chứng khoán rơi vào hỗn loạn: đội kỹ thuật phải sửa suốt đêm. Norman dùng câu chuyện này để nêu luận điểm của cả chương: **ai cũng mắc lỗi, đó là chuyện bình thường**. Khi nói chuyện với nhau, ta nói vấp và tự sửa liên tục mà không ai để ý. Máy móc thì không "dễ tính" như vậy. Bấm sai một nút là có thể gây hậu quả lớn. Vì vậy câu hỏi đúng không phải là "làm sao để người dùng đừng sai", mà là **"thiết kế thế nào để cái sai không thành thảm hoạ"**.

#### 1. Hai loại lỗi: lỗi trượt và nhầm lẫn (Slips & Mistakes)

| | Lỗi trượt (slip) | Nhầm lẫn (mistake) |
|---|---|---|
| Chuyện gì xảy ra | Ý định **đúng**, nhưng làm trật | Ý định **sai** ngay từ đầu |
| Nguồn gốc | Hành động tự động, theo thói quen | Suy nghĩ, đánh giá có chủ đích |
| Mức độ | Thường nhỏ | Có thể rất nghiêm trọng |
| Phát hiện | Dễ, vì kết quả lệch hẳn với mong muốn | Khó, vì hành động khớp với ý định (sai) |

#### 2. Lỗi trượt (Slips)

Phần lớn lỗi hằng ngày là lỗi trượt. Điều đáng chú ý là chúng xảy ra **nhiều nhất ở người đã thành thạo**: tay làm theo thói quen, còn đầu đang nghĩ chuyện khác. Norman chia làm sáu loại:

| Loại | Ý nghĩa | Ví dụ trong sách |
|---|---|---|
| **Capture error** | Thói quen quen thuộc "cướp" mất việc đang định làm | Đang đếm trang photocopy thì đếm thành "…9, 10, J, Q, K" vì dạo này hay chơi bài |
| **Description error** | Làm đúng thao tác nhưng trên **nhầm đồ vật** giống nhau | Định ném áo bẩn vào giỏ đồ giặt, lại ném vào bồn cầu |
| **Data-driven error** | Thứ đang nhìn thấy chen vào việc đang làm | Định gọi cho thư ký, lại bấm số phòng đang nhìn trước mặt |
| **Associative activation error** | Một ý nghĩ liên tưởng kích hoạt hành động sai | Điện thoại reo, nhấc máy lên nói "Mời vào!" |
| **Loss-of-activation error** | Quên mất mục đích giữa chừng | Đi vào phòng ngủ rồi đứng đó không nhớ vào làm gì |
| **Mode error** | Cùng một nút nhưng ở chế độ khác thì làm việc khác | Bấm nút bật đèn đồng hồ, nhưng đồng hồ đang ở chế độ bấm giờ nên xoá mất thành tích chạy |

Lỗi chế độ (mode error) gần với giao diện số nhất. Nó xảy ra khi thiết bị có nhiều chức năng hơn số nút, và **người dùng không thấy được thiết bị đang ở chế độ nào**.

**Phát hiện lỗi trượt.** Muốn biết mình làm sai thì phải **thấy được kết quả** (feedback). Ngay cả khi đã biết có gì đó không ổn, người ta vẫn hay sửa sai chỗ. Ví dụ: chìa khoá không mở được cửa xe, người ta xoay chìa, lật chìa, lắc cửa, rồi mới nhận ra mình đang mở **nhầm xe**.

**Bài học thiết kế:**
- Giảm số chế độ, hoặc ít nhất cho người dùng thấy rõ đang ở chế độ nào.
- Làm những thứ khác nhau trông khác nhau. Các nắp bình chất lỏng trong khoang máy ô tô có hình dạng và màu khác nhau, nên khó đổ nhầm.
- **Hộp hỏi "Bạn có chắc không?" gần như vô dụng.** Người dùng xác nhận *hành động xoá* chứ không kiểm tra *mình xoá file nào*. Cách tốt hơn là cho phép **lấy lại**: xoá thì đưa vào chỗ tạm, như thùng rác.
- Nhưng một khi đã có cơ chế cho phép lấy lại, người ta sẽ dựa hẳn vào nó, nên **cơ chế đó phải thật sự đáng tin**.

#### 3. Nhầm lẫn (Mistakes)

Nhầm lẫn xảy ra khi ta **đánh giá sai tình huống** nên chọn sai việc cần làm. Gốc rễ nằm ở cách con người suy nghĩ: ta không suy luận chặt chẽ như máy, mà **dựa vào kinh nghiệm cũ**. Thấy chuyện mới giống chuyện cũ là áp vào luôn. Trí nhớ còn hay thiên lệch: những lần bình thường nhập lại thành một ấn tượng chung mờ nhạt, còn một lần bất thường thì nhớ rất rõ.

Norman cũng chỉ ra rằng **việc hằng ngày nên đơn giản**: hoặc ít lựa chọn ở mỗi bước (như làm theo công thức nấu ăn), hoặc nhiều lựa chọn nhưng chọn xong là hết (như gọi kem). Việc vừa nhiều lựa chọn vừa nhiều bước, như đánh cờ, chỉ hợp để giải trí, không hợp với đồ dùng hằng ngày.

Hai yếu tố khiến nhầm lẫn thành tai nạn lớn:
- **Giải thích cho qua (explaining away):** thấy dấu hiệu lạ là tìm một lý do hợp lý để bỏ qua. Nghe tiếng như súng nổ thì nghĩ "chắc xe ai nổ pô". Các vụ như Three Mile Island hay Chernobyl đều là một **chuỗi lỗi nhỏ**, mà lỗi nào lúc đó trông cũng hợp lý.
- **Áp lực xã hội (social pressure):** trễ giờ, sợ tốn tiền, sợ cấp trên khiến người ta không dám dừng lại. Trong vụ hai máy bay đâm nhau ở Tenerife năm 1977, khiến 583 người chết, đã có người nghi ngờ nhưng không ai dừng lại. Trước vụ Korean Air 007, hãng từng doạ phạt phi công nào quay đầu về sân bay.

Kết luận của Norman: *"thủ phạm thật sự, hầu như lúc nào cũng là thiết kế"*, và **phạt người làm đúng quy trình an toàn không bao giờ là cách khôn ngoan**.

#### 4. Thiết kế cho lỗi (Designing for error)

Norman đưa ra bốn việc người thiết kế phải làm:
1. **Hiểu vì sao người ta sai**, rồi thiết kế để giảm các nguyên nhân đó.
2. **Cho phép làm lại (undo)**, còn việc không làm lại được thì khiến nó khó thực hiện hơn.
3. **Làm cho lỗi dễ thấy và dễ sửa.**
4. **Đổi cách nhìn:** người dùng không "phạm lỗi", họ đang **mò dần** tới điều mình muốn.

**Cảnh báo không phải lời giải.** Chuông báo quên chìa trong xe kêu cả khi bạn cố ý mở cửa. Phòng điều khiển nhà máy điện có hàng nghìn tín hiệu, và khi có sự cố thật thì tất cả cùng kêu. Kết quả là người ta tắt chuông, dán băng keo lên đèn báo.

**Hàm cưỡng bức (forcing function)** là cách mạnh nhất: thiết kế sao cho **làm sai thì không đi tiếp được**. Có ba dạng:

| Dạng | Tác dụng | Ví dụ |
|---|---|---|
| **Interlock** | Bắt làm đúng thứ tự | Lò vi sóng mở cửa là tự ngắt điện · thanh chắn không cho mở cửa trượt khi đang đổ xăng |
| **Lockin** | Không cho dừng giữa chừng | Nút tắt máy kiểm tra đã lưu file chưa rồi mới tắt |
| **Lockout** | Chặn lối vào chỗ nguy hiểm | Cầu thang thoát hiểm có thanh chắn ở tầng trệt, không cho chạy tuột xuống tầng hầm khi cháy |

Ví dụ quen thuộc nhất là **máy ATM bắt rút thẻ ra trước rồi mới nhả tiền**, nên không ai bỏ quên thẻ. Ngược lại, sách hướng dẫn máy chơi game Nintendo in chữ "CHÚ Ý!!" thật to, dặn tắt nguồn trước khi rút băng game. Trẻ con sẽ không đọc: đáng lẽ phải có cơ chế tự ngắt điện. Forcing function thường gây phiền trong lúc dùng bình thường. Bài học từ dây an toàn ô tô ở Mỹ, khi luật từng bắt xe không nổ máy được nếu chưa cài dây, là: nếu bị ghét quá hoặc hay hỏng, **người ta sẽ tìm cách vô hiệu hoá nó**.

#### 5. Kết luận

Norman khép lại chương bằng một triết lý: đừng chia đôi thành "đúng" và "lỗi". Hãy coi việc dùng đồ vật là **sự phối hợp giữa người và máy**, trong đó hiểu lầm có thể đến từ cả hai phía. Hãy giả định **mọi sự cố đều sẽ xảy ra**, rồi thiết kế để người dùng luôn **thấy mình đang làm gì, khó làm sai, và sai thì sửa được**.

Ngày nay những ý này có mặt ở khắp nơi: nút **Undo**, **thùng rác** trong máy tính, hộp xác nhận xoá **ghi rõ tên** thứ bị xoá, bắt gõ lại tên repo trước khi xoá trên GitHub. Đây cũng chính là nguyên lý **an toàn (Safety)** mà môn học đang dạy.

---

## Bạn cần thao tác

- [ ] Hỏi nhóm trưởng định dạng (Word / Google Docs) và độ dài. Bản trên dài khoảng 1.500 chữ, tức khoảng 2,5–3 trang A4. Nếu cần ngắn hơn, cắt mục 3 (đoạn về công việc hằng ngày) và bảng sáu loại slip, chỉ giữ 2–3 loại.
- [ ] Copy khối tóm tắt vào file của nhóm. Bảng Markdown dán vào Google Docs sẽ thành chữ thường, nên phải dựng lại bảng.
- [ ] Gửi nhóm trưởng, rồi cập nhật nhật ký trong [`README.md`](README.md).

---

## Vì sao viết như vậy

- **Bám bố cục của Norman** (lỗi trượt → nhầm lẫn → thiết kế cho lỗi): người nghe đối chiếu với sách dễ, và nhóm trưởng ghép với chương 4 cũng không lệch.
- **Mỗi ý một ví dụ của chính sách.** Thầy dặn "nắm ý chính" chứ không dịch từng chữ, mà ý chính của Norman luôn đi kèm một câu chuyện. Giữ câu chuyện thì lớp nhớ lâu hơn định nghĩa.
- **Rút gọn phần tâm lý học** (lý thuyết trí nhớ, connectionism, ý thức và tiềm thức) xuống còn một đoạn. Phần này dài nhất chương nhưng ít liên quan tới thiết kế giao diện nhất.
- **Đoạn liên hệ cuối bài** (Undo, thùng rác, GitHub) là phần **bổ sung**, không có trong sách, vì sách viết năm 1988. Đoạn này nối chương 5 với nguyên lý Safety trong slide chương 1 của môn.
