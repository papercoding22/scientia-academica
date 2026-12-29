<?php
include "connect.php";

$chiNhanh = null;

if (isset($_GET["machinhanh"])) {
    $maChiNhanh = $_GET["machinhanh"];
    $stmt = $connect->prepare("SELECT MaChiNhanh, TenChiNhanh, DiaChi, MaCongTy FROM CHINHANH WHERE MaChiNhanh = ?");
    $stmt->bind_param("s", $maChiNhanh);
    $stmt->execute();
    $result = $stmt->get_result();
    $chiNhanh = $result->fetch_assoc();
}

$connect->close();

header("Content-Type: application/json; charset=utf-8");
echo json_encode($chiNhanh);
?>
