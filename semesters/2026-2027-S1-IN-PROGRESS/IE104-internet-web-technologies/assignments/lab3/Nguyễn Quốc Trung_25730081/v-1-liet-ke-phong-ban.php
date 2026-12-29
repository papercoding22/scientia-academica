<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";
$maCongTy = "";
$maChiNhanh = "";
$ketQuaPhongBan = [];

if (isset($_GET["Submit"])) {
    $maCongTy = $_GET["macongty"];
    $maChiNhanh = $_GET["machinhanh"];

    if ($maCongTy === "" || $maChiNhanh === "") {
        $thongBao = "Vui lòng chọn công ty và chi nhánh";
        $loaiThongBao = "danger";
    } else {
        $stmt = $connect->prepare("SELECT MaChiNhanh FROM CHINHANH WHERE MaChiNhanh = ? AND MaCongTy = ?");
        $stmt->bind_param("ss", $maChiNhanh, $maCongTy);
        $stmt->execute();
        $ketQuaKiemTra = $stmt->get_result();

        if ($ketQuaKiemTra->num_rows === 0) {
            $thongBao = "Chi nhánh không thuộc công ty đã chọn";
            $loaiThongBao = "danger";
        } else {
            $stmt = $connect->prepare("SELECT TenPhong FROM PHONGBAN WHERE MaChiNhanh = ? ORDER BY MaPhong");
            $stmt->bind_param("s", $maChiNhanh);
            $stmt->execute();
            $result = $stmt->get_result();
            $ketQuaPhongBan = $result->fetch_all(MYSQLI_ASSOC);

            if (count($ketQuaPhongBan) === 0) {
                $thongBao = "Chi nhánh chưa có phòng ban";
                $loaiThongBao = "warning";
            }
        }
    }
}

$danhSachCongTy = $connect->query("SELECT MaCongTy, TenCongTy FROM CONGTY ORDER BY MaCongTy");
$danhSachChiNhanh = $connect->query("SELECT MaChiNhanh, TenChiNhanh FROM CHINHANH ORDER BY MaChiNhanh");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>V - Bài 1: Liệt kê phòng ban của chi nhánh</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">V - Bài 1: Liệt kê phòng ban của chi nhánh</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="get">
    <p>
        <label for="macongty">Tên công ty:</label>
        <select name="macongty" id="macongty" required>
            <option value="">-- Chọn công ty --</option>
            <?php
            while ($row = $danhSachCongTy->fetch_assoc()) {
                $ma = htmlspecialchars($row["MaCongTy"]);
                $ten = htmlspecialchars($row["TenCongTy"]);
                if ($row["MaCongTy"] === $maCongTy) {
                    echo "<option value='" . $ma . "' selected>" . $ten . "</option>";
                } else {
                    echo "<option value='" . $ma . "'>" . $ten . "</option>";
                }
            }
            ?>
        </select>
    </p>
    <p>
        <label for="machinhanh">Tên chi nhánh:</label>
        <select name="machinhanh" id="machinhanh" required>
            <option value="">-- Chọn chi nhánh --</option>
            <?php
            while ($row = $danhSachChiNhanh->fetch_assoc()) {
                $ma = htmlspecialchars($row["MaChiNhanh"]);
                $ten = htmlspecialchars($row["TenChiNhanh"]);
                if ($row["MaChiNhanh"] === $maChiNhanh) {
                    echo "<option value='" . $ma . "' selected>" . $ten . "</option>";
                } else {
                    echo "<option value='" . $ma . "'>" . $ten . "</option>";
                }
            }
            ?>
        </select>
    </p>
    <p><input type="submit" name="Submit" value="Liệt kê"></p>
</form>

<?php
if (count($ketQuaPhongBan) > 0) {
    echo "<p>Danh sách các phòng ban trong chi nhánh</p>";
    echo "<table class='bang-du-lieu'>";
    echo "<tr><th>STT</th><th>Tên phòng ban</th></tr>";
    $stt = 1;
    foreach ($ketQuaPhongBan as $dong) {
        echo "<tr>";
        echo "<td>" . $stt . "</td>";
        echo "<td>" . htmlspecialchars($dong["TenPhong"]) . "</td>";
        echo "</tr>";
        $stt = $stt + 1;
    }
    echo "</table>";
}
?>
</div>
</body>
</html>
