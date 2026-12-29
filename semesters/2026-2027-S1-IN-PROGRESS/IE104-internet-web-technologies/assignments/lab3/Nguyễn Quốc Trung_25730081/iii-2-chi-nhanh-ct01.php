<?php
include "connect.php";

$sql = "SELECT MaChiNhanh, TenChiNhanh FROM CHINHANH WHERE MaCongTy = 'CT01' ORDER BY MaChiNhanh";
$result = $connect->query($sql);
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>III - Bài 2: Chi nhánh của công ty CT01</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">III - Bài 2: Chi nhánh của công ty CT01</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($result->num_rows > 0) {
    echo "<table class='bang-du-lieu'>";
    echo "<tr><th>STT</th><th>Mã chi nhánh</th><th>Tên chi nhánh</th></tr>";
    $stt = 1;
    while ($row = $result->fetch_assoc()) {
        echo "<tr>";
        echo "<td>" . $stt . "</td>";
        echo "<td>" . htmlspecialchars($row["MaChiNhanh"]) . "</td>";
        echo "<td>" . htmlspecialchars($row["TenChiNhanh"]) . "</td>";
        echo "</tr>";
        $stt = $stt + 1;
    }
    echo "</table>";
} else {
    echo "<p>Không có dòng nào</p>";
}
?>
</div>
</body>
</html>
