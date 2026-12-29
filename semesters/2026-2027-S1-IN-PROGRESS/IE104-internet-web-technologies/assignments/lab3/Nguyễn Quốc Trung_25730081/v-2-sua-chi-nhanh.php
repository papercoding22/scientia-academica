<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";
$maChiNhanh = "";

if (isset($_POST["Submit"])) {
    $maChiNhanh = $_POST["machinhanh"];
    $tenChiNhanh = trim($_POST["ten"]);
    $diaChi = trim($_POST["diachi"]);
    $maCongTy = $_POST["macongty"];

    if ($maChiNhanh === "" || $tenChiNhanh === "" || $maCongTy === "") {
        $thongBao = "Vui lòng chọn chi nhánh, nhập tên và chọn công ty";
        $loaiThongBao = "danger";
    } elseif (mb_strlen($tenChiNhanh) > 40 || mb_strlen($diaChi) > 40) {
        $thongBao = "Mỗi ô chỉ được nhập tối đa 40 ký tự";
        $loaiThongBao = "danger";
    } else {
        try {
            $sql = "UPDATE CHINHANH SET TenChiNhanh = ?, DiaChi = ?, MaCongTy = ? WHERE MaChiNhanh = ?";
            $stmt = $connect->prepare($sql);
            $stmt->bind_param("ssss", $tenChiNhanh, $diaChi, $maCongTy, $maChiNhanh);
            $stmt->execute();
            $thongBao = "Cập nhật thành công";
            $loaiThongBao = "success";
        } catch (mysqli_sql_exception $loi) {
            $thongBao = "Cập nhật không thành công: " . $loi->getMessage();
            $loaiThongBao = "danger";
        }
    }
}

$danhSachChiNhanh = $connect->query("SELECT MaChiNhanh, TenChiNhanh FROM CHINHANH ORDER BY MaChiNhanh");
$danhSachCongTy = $connect->query("SELECT MaCongTy, TenCongTy FROM CONGTY ORDER BY MaCongTy");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>V - Bài 2: Sửa thông tin chi nhánh</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">V - Bài 2: Sửa thông tin chi nhánh</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="post">
    <table class="bang-form">
        <tr><th colspan="2">Sửa thông tin chi nhánh</th></tr>
        <tr>
            <td>Tên chi nhánh</td>
            <td>
                <select name="machinhanh" id="chi-nhanh" required>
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
            </td>
        </tr>
        <tr>
            <td>Mã chi nhánh</td>
            <td><input type="text" id="ma" readonly></td>
        </tr>
        <tr>
            <td>Tên chi nhánh</td>
            <td><input type="text" name="ten" id="ten" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Địa chỉ</td>
            <td><input type="text" name="diachi" id="diachi" maxlength="40"></td>
        </tr>
        <tr>
            <td>Tên công ty</td>
            <td>
                <select name="macongty" id="cong-ty" required>
                    <option value="">-- Chọn công ty --</option>
                    <?php
                    while ($row = $danhSachCongTy->fetch_assoc()) {
                        $ma = htmlspecialchars($row["MaCongTy"]);
                        $ten = htmlspecialchars($row["TenCongTy"]);
                        echo "<option value='" . $ma . "'>" . $ten . "</option>";
                    }
                    ?>
                </select>
            </td>
        </tr>
        <tr>
            <td></td>
            <td><input type="submit" name="Submit" value="Cập nhật"></td>
        </tr>
    </table>
</form>
</div>

<script src="lib/jquery-3.7.1.min.js"></script>
<script>
$(document).ready(function () {
    function napChiNhanh() {
        var maChiNhanh = $("#chi-nhanh").val();
        $("#ma").val("");
        $("#ten").val("");
        $("#diachi").val("");
        $("#cong-ty").val("");

        if (maChiNhanh === "") {
            return;
        }

        $.ajax({
            url: "lay-chi-nhanh.php",
            method: "GET",
            data: { machinhanh: maChiNhanh },
            dataType: "json",
            success: function (chiNhanh) {
                if ($("#chi-nhanh").val() !== maChiNhanh || chiNhanh === null) {
                    return;
                }

                $("#ma").val(chiNhanh.MaChiNhanh);
                $("#ten").val(chiNhanh.TenChiNhanh);
                $("#diachi").val(chiNhanh.DiaChi);
                $("#cong-ty").val(chiNhanh.MaCongTy);
            }
        });
    }

    $("#chi-nhanh").on("change", napChiNhanh);
    napChiNhanh();
});
</script>
</body>
</html>
