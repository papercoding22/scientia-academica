# IE221 — BT04: mô phỏng vé số Vietlot 6/45

| | |
|---|---|
| Môn | IE221 — Kỹ thuật lập trình Python |
| Buổi giao | ❓ chưa xác nhận |
| Hạn nộp | **2026-11-30 20:00**, giờ Việt Nam — người dùng xác nhận |
| Task | **T037** — [bảng task học kỳ](../../../../../admin/tasks-2026-2027-S1.md) |
| Hình thức | ❓ cá nhân hay nhóm chưa xác nhận |
| File nộp | Notebook `.ipynb` theo người dùng xác nhận; bản local trong `submission/`; mẫu tên ❓ |
| Trạng thái | 🔄 đã hoàn thành bài làm và kiểm tra; chờ người dùng nộp |
| Nguồn đề | Người dùng xác định BT04 nằm ở [Chapter 7, trang 28](../../materials/slides/Chapter7.pdf#page=28); ví dụ kết quả ở trang 29 |
| Hướng dẫn | [Cách làm và kiểm tra](GUIDE.md) |
| Bài làm | [Lời giải và cách chạy](SOLUTION.md) · [Notebook](solution.ipynb) |

---

## Mục lục

- [Yêu cầu đề bài](#yêu-cầu-đề-bài)
- [Checklist](#checklist)
- [Hướng tiếp cận](#hướng-tiếp-cận)
- [Ghi chú và kết quả](#ghi-chú-và-kết-quả)
- [Thư mục](#thư-mục)

---

## Yêu cầu đề bài

Viết chương trình minh họa vé số Vietlot 6/45 theo slide:

1. Mỗi vé có 6 số khác nhau trong khoảng 1–45; người mua có thể mua nhiều vé, và các vé có thể trùng dãy số. Giá mỗi vé là **10.000 đồng**.
2. Máy xổ ngẫu nhiên 6 số khác nhau trong khoảng 1–45 để tạo dãy số trúng thưởng.
3. So sánh từng vé với dãy số trúng thưởng và thống kê số tiền người chơi nhận được:

| Số trùng | Tiền thưởng |
|---|---:|
| 3 | 30.000 đồng |
| 4 | 300.000 đồng |
| 5 | 10.000.000 đồng |
| 6 | 10.000.000.000 đồng |

Ví dụ trang 29: vé `10-18-26-33-39-44`, dãy xổ `10-19-22-39-40-44` → trùng 3 số, nhận **30.000 đồng**. Slide không nêu yêu cầu cụ thể về giao diện, định dạng file nộp hay xử lý vé trùng dưới 3 số.

> Nguồn: [Chapter 7, trang 28–29](../../materials/slides/Chapter7.pdf#page=28). Việc đây là BT04 và hạn nộp do người dùng cung cấp ngày 2026-11-30; chưa đối chiếu LMS.

## Checklist

- [ ] Đối chiếu yêu cầu và mẫu tên file BT04 trên LMS; người dùng xác nhận định dạng notebook.
- [x] Viết chương trình chọn vé, xổ số, dò kết quả và thống kê tiền thưởng.
- [x] Kiểm tra vé trùng 0–6 số, nhập sai và trường hợp nhiều vé giống nhau trong kernel Jupyter.
- [ ] Nộp trước hạn; xác nhận trạng thái trên LMS.

## Hướng tiếp cận

Dùng `random.sample` xổ một dãy chung; giao hai `set` để đếm số trùng, tra bảng thưởng rồi cộng theo từng vé. Chi tiết và giả định ở [lời giải](SOLUTION.md).

## Ghi chú và kết quả

| Mục | Thông tin |
|---|---|
| Bài làm | Hoàn thành và kiểm tra 2026-11-30; chưa xác nhận upload LMS |
| Ngày nộp thực tế | ❓ |
| Điểm | ❓ |
| Nhận xét | ❓ |

## Thư mục

| Thư mục | Công dụng |
|---|---|
| [`brief/`](brief/) | Đề gốc riêng cho bài, nếu được cung cấp — chỉ đọc |
| [`resources/`](resources/) | Tài liệu tham khảo |
| [`images/`](images/) | Ảnh quá trình làm bài |
| `submission/` | Notebook nộp có thông tin cá nhân — chỉ lưu trên máy, Git bỏ qua |
