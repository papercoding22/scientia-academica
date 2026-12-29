<?php
include "connect.php";

$thongBao = "";
$loaiThongBao = "";

if (isset($_POST["Submit"])) {
    $maChiNhanh = $_POST["machinhanh"];
    $maPhong = "";
    $maNhanVien = trim($_POST["ma"]);
    $tenNhanVien = trim($_POST["ten"]);
    $luongThang = trim($_POST["luong"]);

    if (isset($_POST["maphong"])) {
        $maPhong = $_POST["maphong"];
    }

    if (isset($_POST["gioitinh"])) {
        $gioiTinh = 1;
    } else {
        $gioiTinh = 0;
    }

    $stmt = $connect->prepare("SELECT MaPhong FROM PHONGBAN WHERE MaPhong = ? AND MaChiNhanh = ?");
    $stmt->bind_param("ss", $maPhong, $maChiNhanh);
    $stmt->execute();
    $ketQuaPhong = $stmt->get_result();

    if ($maNhanVien === "" || $tenNhanVien === "") {
        $thongBao = "Vui lòng nhập đầy đủ mã và tên";
        $loaiThongBao = "danger";
    } elseif (mb_strlen($maNhanVien) > 40 || mb_strlen($tenNhanVien) > 40) {
        $thongBao = "Mỗi ô chỉ được nhập tối đa 40 ký tự";
        $loaiThongBao = "danger";
    } elseif (is_numeric($luongThang) === false || $luongThang < 0) {
        $thongBao = "Lương phải là số không âm";
        $loaiThongBao = "danger";
    } elseif ($ketQuaPhong->num_rows === 0) {
        $thongBao = "Vui lòng chọn phòng ban thuộc chi nhánh";
        $loaiThongBao = "danger";
    } else {
        try {
            $sql = "INSERT INTO NHANVIEN (MaNhanVien, TenNhanVien, LuongThang, GioiTinh, MaPhong) VALUES (?, ?, ?, ?, ?)";
            $stmt = $connect->prepare($sql);
            $stmt->bind_param("ssdis", $maNhanVien, $tenNhanVien, $luongThang, $gioiTinh, $maPhong);
            $stmt->execute();
            $thongBao = "Thêm thành công";
            $loaiThongBao = "success";
        } catch (mysqli_sql_exception $loi) {
            $loaiThongBao = "danger";
            if ($loi->getCode() === 1062) {
                $thongBao = "Thêm không thành công: mã đã tồn tại";
            } else {
                $thongBao = "Thêm không thành công: " . $loi->getMessage();
            }
        }
    }
}

$danhSachChiNhanh = $connect->query("SELECT MaChiNhanh, TenChiNhanh FROM CHINHANH ORDER BY MaChiNhanh");
$connect->close();
?>
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>IV - Bài 4: Thêm nhân viên</title>
    <link rel="stylesheet" href="lib/bootstrap.min.css">
    <link rel="stylesheet" href="css/style.css">
</head>
<body>
<div class="container khung-trang">
<h1 class="h4">IV - Bài 4: Thêm nhân viên</h1>
<p><a href="index.php">Về trang chủ</a></p>

<?php
if ($thongBao !== "") {
    echo "<div class='alert alert-" . $loaiThongBao . "'>" . htmlspecialchars($thongBao) . "</div>";
}
?>

<form method="post" id="form-nhan-vien" autocomplete="off">
    <table class="bang-form">
        <tr><th colspan="2">Thêm nhân viên</th></tr>
        <tr>
            <td>Tên chi nhánh</td>
            <td>
                <select name="machinhanh" id="chi-nhanh" required>
                    <option value="">-- Chọn chi nhánh --</option>
                    <?php
                    while ($row = $danhSachChiNhanh->fetch_assoc()) {
                        $ma = htmlspecialchars($row["MaChiNhanh"]);
                        $ten = htmlspecialchars($row["TenChiNhanh"]);
                        echo "<option value='" . $ma . "'>" . $ten . "</option>";
                    }
                    ?>
                </select>
            </td>
        </tr>
        <tr>
            <td>Tên phòng ban</td>
            <td>
                <select name="maphong" id="phong-ban" required>
                    <option value="">-- Chọn phòng ban --</option>
                </select>
            </td>
        </tr>
        <tr>
            <td>Mã nhân viên</td>
            <td><input type="text" name="ma" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Tên nhân viên</td>
            <td><input type="text" name="ten" maxlength="40" required></td>
        </tr>
        <tr>
            <td>Lương</td>
            <td><input type="number" name="luong" min="0" step="any" required></td>
        </tr>
        <tr>
            <td>Giới tính (chọn là nam)</td>
            <td><input type="checkbox" name="gioitinh" value="1"></td>
        </tr>
        <tr>
            <td></td>
            <td>
                <input type="submit" name="Submit" value="Thêm" id="nut-them">
                <input type="reset" value="Reset">
            </td>
        </tr>
    </table>
</form>
</div>

<script src="lib/jquery-3.7.1.min.js"></script>
<script>
$(document).ready(function () {
    function datPhongBan(noiDung) {
        var luaChon = $("<option></option>");
        luaChon.val("");
        luaChon.text(noiDung);
        $("#phong-ban").empty();
        $("#phong-ban").append(luaChon);
    }

    $("#chi-nhanh").on("change", function () {
        var maChiNhanh = $("#chi-nhanh").val();
        datPhongBan("-- Chọn phòng ban --");
        $("#nut-them").prop("disabled", false);

        if (maChiNhanh === "") {
            return;
        }

        $.ajax({
            url: "lay-phong-ban.php",
            method: "GET",
            data: { machinhanh: maChiNhanh },
            dataType: "json",
            success: function (danhSach) {
                if ($("#chi-nhanh").val() !== maChiNhanh) {
                    return;
                }

                if (danhSach.length === 0) {
                    datPhongBan("Chưa có phòng ban");
                    $("#nut-them").prop("disabled", true);
                    return;
                }

                for (var i = 0; i < danhSach.length; i = i + 1) {
                    var luaChon = $("<option></option>");
                    luaChon.val(danhSach[i].MaPhong);
                    luaChon.text(danhSach[i].TenPhong);
                    $("#phong-ban").append(luaChon);
                }
            },
            error: function () {
                datPhongBan("Không tải được phòng ban");
                $("#nut-them").prop("disabled", true);
            }
        });
    });

    $("#form-nhan-vien").on("reset", function () {
        datPhongBan("-- Chọn phòng ban --");
        $("#nut-them").prop("disabled", false);
    });
});
</script>
</body>
</html>
