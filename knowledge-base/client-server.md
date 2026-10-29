# Mô hình yêu cầu và cung cấp (Client/Server)

**Xuất hiện ở:** [IE104 — L02, 2026-10-27](../semesters/2026-2027-S1-IN-PROGRESS/IE104-internet-web-technologies/lectures/L02-html-basics.md).
**Dùng lại:** khi học mạng máy tính, backend và kiểm thử API; đây là liên hệ ngoài bài giảng, chưa khẳng định đã học ở các môn khác.

---

## Mục lục

- [Một câu](#một-câu)
- [Analogy](#analogy)
- [Ví dụ nhỏ nhất](#ví-dụ-nhỏ-nhất)
- [Định nghĩa hình thức](#định-nghĩa-hình-thức)
- [Code](#code)
- [Khi nào dùng / không dùng](#khi-nào-dùng--không-dùng)
- [Nhầm lẫn thường gặp](#nhầm-lẫn-thường-gặp)
- [Nguồn](#nguồn)

---

## Một câu

Một bên hỏi lấy thông tin hoặc nhờ làm việc, bên kia tiếp nhận và cung cấp kết quả.

## Analogy

Khách đặt món là client, quầy nhận yêu cầu và trả món là server; quy tắc đặt món tương ứng với giao thức.
Địa chỉ quầy giúp tìm đúng nơi, tên món chỉ thứ cần lấy.

**Chỗ analogy vỡ:** một chương trình có thể vừa làm client ở một cuộc trao đổi, vừa làm server ở cuộc trao đổi khác;
không phải cứ “máy mạnh” là server, “máy yếu” là client. Đây là giải thích bổ sung ngoài slide.

## Ví dụ nhỏ nhất

*Ví dụ tự đặt, ngoài slide.* Browser yêu cầu `index.html`; tài liệu lại tham chiếu `images/laptop.svg`.

| Bước | Client | Server |
|---|---|---|
| 1 | Yêu cầu tài liệu HTML | Trả tài liệu |
| 2 | Đọc HTML, yêu cầu ảnh | Trả ảnh |
| 3 | Hiển thị trang | Chờ yêu cầu khác |

```text
Client/browser → yêu cầu tài nguyên → Server
Client/browser ← nội dung tài nguyên ← Server
```

Một web page có thể dùng nhiều tài nguyên; số request không tự cho biết số web page.

## Định nghĩa hình thức

> “Server: Máy chủ cung cấp thông tin”
>
> “Client: Máy trạm dùng để lấy thông tin trên Server”

Nguồn nguyên văn: `Bai1_TongQuan.pdf`, s8.

Trong Web, browser và phần mềm web server đảm nhận hai vai trò tương ứng; Web dùng HTTP
để trao đổi theo tài liệu nhập môn (s10, s12–s15). Internet còn có các dịch vụ khác; Web không đồng nghĩa toàn bộ Internet (s16).

**Bổ sung ngoài slide:** vai trò thuộc về chương trình/cuộc trao đổi. Một backend nhận request từ browser rồi gọi
backend khác là server đối với browser, đồng thời là client đối với backend phía sau. HTTP là ví dụ của mô hình,
không phải mọi Client/Server đều bắt buộc dùng HTTP.

## Code

Chạy ví dụ của [note IE104 L02](../semesters/2026-2027-S1-IN-PROGRESS/IE104-internet-web-technologies/lectures/L02-html-basics.md):
từ root repo, dùng lệnh `python3 -m http.server` được ghi ở mục 1 của note. Python phục vụ file,
browser là client. Server tĩnh không thực thi PHP và không tự có database.

**Trạng thái kiểm chứng:** server local khởi động được; source và đường dẫn demo đã được kiểm tra.
Chưa xác minh hiển thị trên browser vì quyền truy cập localhost chưa được quyết định trong lần xử lý này.

## Khi nào dùng / không dùng

| Dùng để phân tích | Không đủ để kết luận |
|---|---|
| Ai tạo yêu cầu, ai phục vụ? | Máy nào luôn luôn là client/server trong mọi tình huống |
| URL nào và giao thức nào đang được dùng? | Request đúng thì nghiệp vụ đã lưu dữ liệu thành công |
| Response nào thuộc tài liệu, ảnh hoặc API? | Một trang chỉ có một request |

## Nhầm lẫn thường gặp

- Editor soạn source; browser đọc/hiển thị; web server phục vụ. Ba vai trò khác nhau.
- Client và server có thể chạy trên cùng máy qua loopback; không bắt buộc hai máy vật lý riêng — ngoài slide.
- Website là tập trang liên quan; ảnh là tài nguyên, không mặc nhiên là một trang HTML.
- IP không phải danh tính vĩnh viễn của một máy; domain/URL cũng không đồng nghĩa với IP — làm rõ ngoài slide.

## Nguồn

- [Bai1_TongQuan.pdf](../semesters/2026-2027-S1-IN-PROGRESS/IE104-internet-web-technologies/materials/slides/Bai1_TongQuan.pdf): s7–s17, đặc biệt s8 (Client/Server), s14 (website), s16 (Internet và WWW).
- [Transcript IE104 L02](../semesters/2026-2027-S1-IN-PROGRESS/IE104-internet-web-technologies/lectures/_raw/L02.docx), 2026-10-27, phần tổng quan trước HTML.
- [Note L02](../semesters/2026-2027-S1-IN-PROGRESS/IE104-internet-web-technologies/lectures/L02-html-basics.md) liên kết ngược về buổi học.

| Thành phần | Câu hỏi nhớ nhanh |
|---|---|
| Client | Ai khởi tạo yêu cầu trong cuộc trao đổi này? |
| Server | Ai nhận yêu cầu và cung cấp kết quả? |
| Giao thức | Các bên thống nhất trao đổi theo quy tắc nào? |
| Tài nguyên | Đang yêu cầu thứ gì, ở địa chỉ nào? |
