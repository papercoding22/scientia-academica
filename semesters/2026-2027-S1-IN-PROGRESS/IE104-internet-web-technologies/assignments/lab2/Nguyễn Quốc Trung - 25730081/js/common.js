// =============================================================
// common.js — Các hàm dùng chung cho nhiều câu trong bài
// =============================================================

// Định dạng số tiền theo kiểu Việt Nam: 109000 -> "109.000"
function dinhDangTien(soTien) {
    return Number(soTien).toLocaleString("vi-VN");
}

// Thêm số 0 phía trước nếu số chỉ có 1 chữ số: 6 -> "06"
function themSoKhong(so) {
    if (so < 10) {
        return "0" + so;
    }
    return "" + so;
}

// Lấy ngày giờ hệ thống theo mẫu: "Thứ 2, 06/07/2020, 11:00"
function layNgayGioHienTai() {
    var bayGio = new Date();

    // getDay(): 0 = Chủ nhật, 1 = Thứ 2, ..., 6 = Thứ 7
    var danhSachThu = ["Chủ nhật", "Thứ 2", "Thứ 3", "Thứ 4", "Thứ 5", "Thứ 6", "Thứ 7"];
    var thu = danhSachThu[bayGio.getDay()];

    var ngay = themSoKhong(bayGio.getDate());
    var thang = themSoKhong(bayGio.getMonth() + 1); // tháng trong JS tính từ 0
    var nam = bayGio.getFullYear();
    var gio = themSoKhong(bayGio.getHours());
    var phut = themSoKhong(bayGio.getMinutes());

    return thu + ", " + ngay + "/" + thang + "/" + nam + ", " + gio + ":" + phut;
}

// Đổi ngày từ "2020-07-05" (giá trị của <input type="date">) sang "05/07/2020"
function doiNgay(ngayDangISO) {
    var cacPhan = ngayDangISO.split("-"); // ["2020", "07", "05"]
    return cacPhan[2] + "/" + cacPhan[1] + "/" + cacPhan[0];
}

// Lưu dữ liệu sang trang khác: dùng localStorage của trình duyệt.
// localStorage chỉ lưu được chuỗi, nên phải đổi object -> chuỗi JSON.
function luuDuLieu(ten, duLieu) {
    localStorage.setItem(ten, JSON.stringify(duLieu));
}

// Đọc lại dữ liệu đã lưu ở trang trước (đổi chuỗi JSON -> object)
function docDuLieu(ten) {
    var chuoi = localStorage.getItem(ten);
    if (chuoi === null) {
        return null;
    }
    return JSON.parse(chuoi);
}
