<?php
include "connect.php";

$danhSachPhongBan = [];

if (isset($_GET["machinhanh"])) {
    $maChiNhanh = $_GET["machinhanh"];
    $stmt = $connect->prepare("SELECT MaPhong, TenPhong FROM PHONGBAN WHERE MaChiNhanh = ? ORDER BY MaPhong");
    $stmt->bind_param("s", $maChiNhanh);
    $stmt->execute();
    $result = $stmt->get_result();
    $danhSachPhongBan = $result->fetch_all(MYSQLI_ASSOC);
}

$connect->close();

header("Content-Type: application/json; charset=utf-8");
echo json_encode($danhSachPhongBan);
?>
