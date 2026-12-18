# IE221.G11.CN1.CNTT — BT05: hàm — bài tập cơ bản và QLNV không OOP
# Họ tên và MSSV được điền trong bản nộp riêng.
#
# Mọi hàm nhận dữ liệu qua tham số và trả kết quả bằng return (Input → Process → Output,
# Chapter 5 trang 16); phần in kết quả nằm trong các hàm demo_* ở cuối mỗi bài.

import random
import statistics


# =============================================================== BÀI #1
def can_bac_n(x: float, n: int) -> float:
    """Căn bậc n của số thực x. Số âm chỉ có căn thực khi n lẻ."""
    if n == 0:
        raise ValueError("Bậc căn phải khác 0.")
    if x < 0:
        if n % 2 == 0:
            raise ValueError(f"Số âm {x} không có căn bậc chẵn {n} trong tập số thực.")
        return -(abs(x) ** (1 / n))      # (-8) ** (1/3) trong Python ra số phức, nên tách dấu
    return x ** (1 / n)


def binh_phuong_so_duong(x: float) -> float:
    """Bình phương của một số dương; số <= 0 bị từ chối vì đề yêu cầu số dương."""
    if x <= 0:
        raise ValueError(f"{x} không phải số dương.")
    return x ** 2


def la_chan_am(x: int) -> bool:
    """True nếu x là số chẵn và âm, ngược lại False."""
    return x < 0 and x % 2 == 0


def phan_loai_am_le_duong_chan(x: int) -> int:
    """-1 nếu x âm và lẻ; 1 nếu x dương và chẵn; 0 cho mọi trường hợp khác (kể cả 0)."""
    if x < 0 and x % 2 != 0:
        return -1
    if x > 0 and x % 2 == 0:
        return 1
    return 0


def nhap_trong_doan(thap: float = -89, cao: float = 90, nhap=input) -> float:
    """Yêu cầu nhập đến khi được một số thuộc đoạn [thap, cao].

    Tham số `nhap` mặc định là input(); truyền hàm khác để chạy thử không cần bàn phím.
    """
    while True:
        chuoi = nhap(f"Nhập một số trong đoạn [{thap}, {cao}]: ")
        try:
            so = float(chuoi)
        except ValueError:
            print(f"  '{chuoi}' không phải số, nhập lại.")
            continue
        if thap <= so <= cao:
            return so
        print(f"  {so} nằm ngoài đoạn [{thap}, {cao}], nhập lại.")


def demo_bai_1(nhap=input):
    print("=== BÀI #1 ===")
    for x, n in ((27, 3), (-8, 3), (16, 4), (2, 2), (-4, 2), (5, 0)):
        try:
            print(f"Căn bậc {n} của {x} = {round(can_bac_n(x, n), 10)}")
        except ValueError as loi:
            print(f"Căn bậc {n} của {x}: lỗi — {loi}")
    for x in (3, 2.5, -2):
        try:
            print(f"Bình phương {x} = {binh_phuong_so_duong(x)}")
        except ValueError as loi:
            print(f"Bình phương {x}: lỗi — {loi}")
    for x in (-4, -3, 4, 0):
        print(f"la_chan_am({x}) = {la_chan_am(x)}")
    for x in (-3, 4, 3, -4, 0):
        print(f"phan_loai({x}) = {phan_loai_am_le_duong_chan(x)}")
    print(f"Giá trị hợp lệ: {nhap_trong_doan(nhap=nhap)}")


# =============================================================== BÀI #2
TINH = [('Tiền Giang', 63), ('Long An', 62), ('Vĩnh Long', 64), ('Bình Dương', 60)]


def sap_xep_theo_so(ds: list, giam_dan: bool = False) -> list:
    """Trả list mới sắp theo phần tử thứ hai (con số) của mỗi tuple."""
    return sorted(ds, key=lambda cap: cap[1], reverse=giam_dan)


def demo_bai_2():
    print("\n=== BÀI #2 ===")
    print("Tăng dần theo số:", sap_xep_theo_so(TINH))
    # sorted(TINH) không key tình cờ cũng ra cùng thứ tự vì tên B < L < T < V; thêm một tỉnh để thấy khác biệt
    thu = TINH + [('An Giang', 70)]
    print("Không key (sai):  ", sorted(thu))
    print("Có key (đúng):    ", sap_xep_theo_so(thu))


# =============================================================== BÀI #3
def khoi_tao_seq(seed=None) -> list:
    """Câu 1: N ngẫu nhiên 30–80 phần tử, mỗi phần tử là int hoặc float (2 chữ số thập phân) trong [-79, 39]."""
    rng = random.Random(seed)
    n = rng.randint(30, 80)
    seq = []
    for _ in range(n):
        if rng.choice((True, False)):
            seq.append(rng.randint(-79, 39))
        else:
            seq.append(round(rng.uniform(-79, 39), 2))
    return seq


def kiem_tra_kieu(seq: list) -> list:
    """Câu 2: list các tuple (giá trị, tên kiểu)."""
    return [(x, type(x).__name__) for x in seq]


def thong_ke(seq: list) -> dict:
    """Câu 3: tổng số phần tử, theo kiểu dữ liệu và theo dấu."""
    return {
        "tong": len(seq),
        "int": sum(1 for x in seq if type(x) is int),
        "float": sum(1 for x in seq if type(x) is float),
        "am": sum(1 for x in seq if x < 0),
        "duong": sum(1 for x in seq if x > 0),
        "bang_0": sum(1 for x in seq if x == 0),
    }


def sap_xep(seq: list) -> list:
    """Câu 4: trả seqB tăng dần, không sửa seqA."""
    return sorted(seq)


def trung_binh(seq: list) -> float:
    """Câu 5: trung bình cộng."""
    if not seq:
        raise ValueError("Dãy rỗng.")
    return sum(seq) / len(seq)


def gia_tri_giua(seq_b: list) -> float:
    """Câu 6: trung vị của dãy ĐÃ SẮP XẾP — N lẻ lấy phần tử giữa, N chẵn lấy TB hai phần tử giữa."""
    if not seq_b:
        raise ValueError("Dãy rỗng.")
    n = len(seq_b)
    giua = n // 2
    if n % 2 == 1:
        return seq_b[giua]
    return (seq_b[giua - 1] + seq_b[giua]) / 2


def khoang_cach_max_min(seq: list) -> dict:
    """Câu 7: max, min và khoảng cách giữa chúng (như nhau với seqA hay seqB)."""
    lon, nho = max(seq), min(seq)
    return {"max": lon, "min": nho, "khoang_cach": round(lon - nho, 2)}


def so_sanh(tb: float, giua: float) -> dict:
    """Câu 8: so sánh trung bình (câu 5) và giá trị giữa (câu 6)."""
    chenh = round(tb - giua, 4)
    if abs(chenh) < 1e-9:
        ket_luan = "Trung bình = giá trị giữa: dãy cân đối"
    elif chenh > 0:
        ket_luan = "Trung bình > giá trị giữa: vài giá trị lớn kéo trung bình lên (lệch phải)"
    else:
        ket_luan = "Trung bình < giá trị giữa: vài giá trị nhỏ kéo trung bình xuống (lệch trái)"
    return {"trung_binh": round(tb, 4), "gia_tri_giua": round(giua, 4), "chenh_lech": chenh, "ket_luan": ket_luan}


def demo_bai_3(seed=None):
    print("\n=== BÀI #3 ===")
    seq_a = khoi_tao_seq(seed)
    print(f"1. seqA ({len(seq_a)} phần tử): {seq_a}")
    print(f"2. Kiểu 5 phần tử đầu: {kiem_tra_kieu(seq_a)[:5]} ...")
    print(f"3. Thống kê: {thong_ke(seq_a)}")
    seq_b = sap_xep(seq_a)
    print(f"4. seqB: {seq_b}")
    tb = trung_binh(seq_a)
    print(f"5. Trung bình: {tb:.4f}")
    giua = gia_tri_giua(seq_b)
    print(f"6. Giá trị giữa (N {'chẵn' if len(seq_b) % 2 == 0 else 'lẻ'}): {giua} "
          f"— statistics.median: {statistics.median(seq_a)}")
    print(f"7. Max/min: {khoang_cach_max_min(seq_a)}")
    print(f"8. So sánh: {so_sanh(tb, giua)}")


# =============================================================== QLNV CƠ BẢN (không OOP)
# Một nhân viên = dict; nhiều nhân viên = list các dict.
MAX_NV = 300
LUONG_MOI_NGAY = 150_000
TIEN_MOI_SAN_PHAM = 18_000
VAN_PHONG, BAN_HANG = "Văn phòng", "Bán hàng"


def tao_nv(maNV: str, hoTen: str, luongCB: float, loai: str) -> dict:
    """Tạo một nhân viên chỉ từ mã, họ tên, lương cơ bản; số ngày/số sản phẩm mặc định 0."""
    if loai not in (VAN_PHONG, BAN_HANG):
        raise ValueError(f"Loại nhân viên không hợp lệ: {loai}")
    nv = {"maNV": maNV, "hoTen": hoTen, "luongCB": luongCB, "loai": loai, "luongHT": 0}
    nv["soNgay" if loai == VAN_PHONG else "soSP"] = 0
    return nv


def them_nv(ds: list, nv: dict) -> None:
    if len(ds) >= MAX_NV:
        raise OverflowError(f"Công ty đã đủ {MAX_NV} nhân viên.")
    if tim_nv(ds, nv["maNV"]) is not None:
        raise ValueError(f"Mã {nv['maNV']} đã tồn tại.")
    ds.append(nv)


DU_LIEU_MAU = [
    (VAN_PHONG, "VP01", "Nguyễn Văn An", 5_000_000, 22),
    (VAN_PHONG, "VP02", "Trần Thị Bình", 6_000_000, 20),
    (VAN_PHONG, "VP03", "Lê Hoàng Cường", 5_500_000, 24),
    (BAN_HANG, "BH01", "Phạm Thị Chi", 4_000_000, 100),
    (BAN_HANG, "BH02", "Hoàng Văn Dũng", 4_500_000, 150),
    (BAN_HANG, "BH03", "Võ Thị Em", 3_800_000, 120),
]


def khoi_tao_tu_dong(du_lieu: list = DU_LIEU_MAU) -> list:
    """1. Tạo danh sách nhân viên từ dữ liệu mẫu."""
    ds = []
    for loai, ma, ten, luong_cb, so_luong in du_lieu:
        nv = tao_nv(ma, ten, luong_cb, loai)
        nv["soNgay" if loai == VAN_PHONG else "soSP"] = so_luong
        them_nv(ds, nv)
    return ds


def dinh_dang_tien(so: float) -> str:
    return f"{so:,.0f}".replace(",", ".")


def xuat_ds(ds: list) -> None:
    """2. In danh sách nhân viên dạng bảng."""
    print(f"{'Mã':<6} | {'Họ tên':<18} | {'Lương CB':>11} | {'Lương HT':>11} | {'Loại':<9} | Chi tiết")
    print("-" * 80)
    for nv in ds:
        chi_tiet = f"{nv['soNgay']} ngày" if nv["loai"] == VAN_PHONG else f"{nv['soSP']} SP"
        print(f"{nv['maNV']:<6} | {nv['hoTen']:<18} | {dinh_dang_tien(nv['luongCB']):>11} | "
              f"{dinh_dang_tien(nv['luongHT']):>11} | {nv['loai']:<9} | {chi_tiet}")


def tinh_luong(nv: dict) -> float:
    """Lương hằng tháng của một nhân viên — phải phân nhánh theo loại (BT08 thay bằng đa hình)."""
    if nv["loai"] == VAN_PHONG:
        return nv["luongCB"] + nv["soNgay"] * LUONG_MOI_NGAY
    return nv["luongCB"] + nv["soSP"] * TIEN_MOI_SAN_PHAM


def tinh_luong_ds(ds: list) -> None:
    """3. Tính và lưu lương hằng tháng cho cả danh sách."""
    for nv in ds:
        nv["luongHT"] = tinh_luong(nv)


def tim_nv(ds: list, ma: str):
    """4. Trả dict nhân viên có mã `ma`, hoặc None."""
    for nv in ds:
        if nv["maNV"] == ma:
            return nv
    return None


def tim_luong_max(ds: list) -> list:
    """5. Mọi nhân viên có lương hằng tháng cao nhất (có thể nhiều người bằng nhau)."""
    if not ds:
        return []
    cao_nhat = max(nv["luongHT"] for nv in ds)
    return [nv for nv in ds if nv["luongHT"] == cao_nhat]


def tim_bh_luong_min(ds: list) -> list:
    """6. Mọi nhân viên bán hàng có lương hằng tháng thấp nhất."""
    ban_hang = list(filter(lambda nv: nv["loai"] == BAN_HANG, ds))
    if not ban_hang:
        return []
    thap_nhat = min(nv["luongHT"] for nv in ban_hang)
    return [nv for nv in ban_hang if nv["luongHT"] == thap_nhat]


def demo_qlnv():
    print("\n=== QLNV CƠ BẢN ===")
    print("1. Khởi tạo tự động")
    ds = khoi_tao_tu_dong()
    print(f"   Đã tạo {len(ds)} nhân viên (tối đa {MAX_NV}).")
    print("\n2. Xuất các nhân viên (chưa tính lương)")
    xuat_ds(ds)
    print("\n3. Tính lương")
    tinh_luong_ds(ds)
    xuat_ds(ds)
    print("\n4. Tìm theo mã")
    for ma in ("BH02", "X99"):
        nv = tim_nv(ds, ma)
        if nv is None:
            print(f"   {ma}: không tìm thấy.")
        else:
            xuat_ds([nv])
    print("\n5. Lương hằng tháng cao nhất")
    xuat_ds(tim_luong_max(ds))
    print("\n6. Nhân viên bán hàng lương thấp nhất")
    xuat_ds(tim_bh_luong_min(ds))


def main():
    demo_bai_1()
    demo_bai_2()
    demo_bai_3()
    demo_qlnv()


if __name__ == "__main__":
    main()
