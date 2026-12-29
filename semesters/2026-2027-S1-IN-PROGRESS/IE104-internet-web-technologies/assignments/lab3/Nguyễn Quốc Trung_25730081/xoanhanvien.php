<?php
include "connect.php";

$thanhCong = false;
$thongBao = "Thiếu mã nhân viên";

if (isset($_POST["manhanvien"])) {
    $maNhanVien = $_POST["manhanvien"];

    try {
        $stmt = $connect->prepare("DELETE FROM NHANVIEN WHERE MaNhanVien = ?");
        $stmt->bind_param("s", $maNhanVien);
        $stmt->execute();

        if ($stmt->affected_rows > 0) {
            $thanhCong = true;
            $thongBao = "Xóa thành công";
        } else {
            $thongBao = "Nhân viên không tồn tại";
        }
    } catch (mysqli_sql_exception $loi) {
        $thongBao = "Xóa không thành công: " . $loi->getMessage();
    }
}

$connect->close();

header("Content-Type: application/json; charset=utf-8");
echo json_encode(["thanhCong" => $thanhCong, "thongBao" => $thongBao]);
?>
