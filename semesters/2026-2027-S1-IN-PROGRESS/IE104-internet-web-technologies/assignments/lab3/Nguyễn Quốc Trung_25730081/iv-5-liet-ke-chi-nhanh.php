<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";
$maCongTy = "";
$ketQuaChiNhanh = [];

if (isset($_GET["Submit"])) {
    $maCongTy = $_GET["macongty"];

    if ($maCongTy === "") {
        $thongBao = "Vui lòng chọn công ty";
        $loaiThongBao = "danger";
    } else {
        $stmt = $connect->prepare("SELECT TenChiNhanh FROM CHINHANH WHERE MaCongTy = ? ORDER BY MaChiNhanh");
        $stmt->bind_param("s", $maCongTy);
        $stmt->execute();
        $result = $stmt->get_result();
        $ketQuaChiNhanh = $result->fetch_all(MYSQLI_ASSOC);

        if (count($ketQuaChiNhanh) === 0) {
            $thongBao = "Công ty chưa có chi nhánh";
            $loaiThongBao = "warning";
        }
    }
}

$danhSachCongTy = $connect->query("SELECT MaCongTy, TenCongTy FROM CONGTY ORDER BY MaCongTy");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IV - Bài 5: Liệt kê chi nhánh của công ty</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">IV - Bài 5: Liệt kê chi nhánh của công ty</h1>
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
    <p><input type="submit" name="Submit" value="Liệt kê"></p>
</form>

<?php
if (count($ketQuaChiNhanh) > 0) {
    echo "<p>Danh sách các chi nhánh</p>";
    echo "<table class='bang-du-lieu'>";
    echo "<tr><th>STT</th><th>Tên chi nhánh</th></tr>";
    $stt = 1;
    foreach ($ketQuaChiNhanh as $dong) {
        echo "<tr>";
        echo "<td>" . $stt . "</td>";
        echo "<td>" . htmlspecialchars($dong["TenChiNhanh"]) . "</td>";
        echo "</tr>";
        $stt = $stt + 1;
    }
    echo "</table>";
}
?>
</div>
</body>
</html>
