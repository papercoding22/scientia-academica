# IE221.G11.CN1.CNTT — BT08: quản lý nhân viên bằng OOP
# Họ tên và MSSV được điền trong bản nộp riêng.
#
# Áp dụng đủ 4 tính chất OOP theo thiết kế Chapter 8, trang 94:
#   abcNhanVien (trừu tượng) → NhanVien → NVVanPhong, NVBanHang;  CongTy quản lý danh sách.

from abc import ABC, abstractmethod


def dinh_dang_tien(so):
    """5300000 → '5.300.000'."""
    return f"{so:,.0f}".replace(",", ".")


# ---------------------------------------------------------------- Trừu tượng
class abcNhanVien(ABC):
    """Bản thiết kế: mọi nhân viên đều phải tự biết cách tính lương hằng tháng."""

    @abstractmethod
    def tinhLuongHT(self):
        pass


# ---------------------------------------------------------------- Đóng gói
class NhanVien(abcNhanVien):
    """Phần chung của mọi nhân viên. Không cài tinhLuongHT → vẫn là lớp trừu tượng."""

    def __init__(self, maNV, hoTen, luongCB):
        self._maNV = maNV
        self._hoTen = hoTen
        self.luongCB = luongCB          # đi qua setter để kiểm tra hợp lệ
        self._luongHT = 0

    @property
    def maNV(self):
        return self._maNV

    @property
    def hoTen(self):
        return self._hoTen

    @property
    def luongCB(self):
        return self._luongCB

    @luongCB.setter
    def luongCB(self, giaTri):
        if not isinstance(giaTri, (int, float)) or giaTri < 0:
            raise ValueError("Lương cơ bản phải là số không âm.")
        self._luongCB = giaTri

    @property
    def luongHT(self):
        return self._luongHT

    def xuatThongTin(self):
        print(f"{self._maNV:<6} | {self._hoTen:<18} | {dinh_dang_tien(self._luongCB):>11} "
              f"| {dinh_dang_tien(self._luongHT):>11}", end="")


# ---------------------------------------------------------------- Kế thừa + đa hình
class NVVanPhong(NhanVien):
    LUONG_MOI_NGAY = 150_000

    def __init__(self, maNV, hoTen, luongCB):
        super().__init__(maNV, hoTen, luongCB)
        self.__soNgay = 0

    @property
    def soNgay(self):
        return self.__soNgay

    @soNgay.setter
    def soNgay(self, giaTri):
        if not isinstance(giaTri, int) or giaTri < 0:
            raise ValueError("Số ngày làm phải là số nguyên không âm.")
        self.__soNgay = giaTri

    def tinhLuongHT(self):
        self._luongHT = self._luongCB + self.__soNgay * self.LUONG_MOI_NGAY
        return self._luongHT

    def xuatThongTin(self):
        super().xuatThongTin()
        print(f" | Văn phòng | {self.__soNgay} ngày")


class NVBanHang(NhanVien):
    TIEN_MOI_SAN_PHAM = 18_000

    def __init__(self, maNV, hoTen, luongCB):
        super().__init__(maNV, hoTen, luongCB)
        self.__soSanPham = 0

    @property
    def soSanPham(self):
        return self.__soSanPham

    @soSanPham.setter
    def soSanPham(self, giaTri):
        if not isinstance(giaTri, int) or giaTri < 0:
            raise ValueError("Số sản phẩm phải là số nguyên không âm.")
        self.__soSanPham = giaTri

    def tinhLuongHT(self):
        self._luongHT = self._luongCB + self.__soSanPham * self.TIEN_MOI_SAN_PHAM
        return self._luongHT

    def xuatThongTin(self):
        super().xuatThongTin()
        print(f" | Bán hàng  | {self.__soSanPham} SP")


# ---------------------------------------------------------------- Công ty
class CongTy:
    MAX_NV = 300

    def __init__(self, maCT, tenCT):
        self.__maCT = maCT
        self.__tenCT = tenCT
        self.__dsNV = []

    @property
    def soLuongNV(self):
        return len(self.__dsNV)

    def themNV(self, nv):
        if not isinstance(nv, NhanVien):
            raise TypeError("Chỉ thêm được đối tượng nhân viên.")
        if len(self.__dsNV) >= self.MAX_NV:
            raise OverflowError(f"Công ty đã đủ {self.MAX_NV} nhân viên.")
        if self.timNV(nv.maNV) is not None:
            raise ValueError(f"Mã nhân viên {nv.maNV} đã tồn tại.")
        self.__dsNV.append(nv)

    # 1. Khởi tạo tự động — mỗi nhân viên chỉ cần maNV, hoTen, luongCB
    def khoiTaoTuDong(self, duLieu):
        """duLieu: list (loại, maNV, hoTen, luongCB, soNgay/soSanPham); loại là 'VP' hoặc 'BH'."""
        for loai, maNV, hoTen, luongCB, soLuong in duLieu:
            if loai == "VP":
                nv = NVVanPhong(maNV, hoTen, luongCB)
                nv.soNgay = soLuong
            else:
                nv = NVBanHang(maNV, hoTen, luongCB)
                nv.soSanPham = soLuong
            self.themNV(nv)

    # 2. Xuất các nhân viên
    def xuatDS(self, dsNV=None):
        dsNV = self.__dsNV if dsNV is None else dsNV
        print(f"{'Mã':<6} | {'Họ tên':<18} | {'Lương CB':>11} | {'Lương HT':>11} | Loại      | Chi tiết")
        print("-" * 84)
        for nv in dsNV:
            nv.xuatThongTin()           # đa hình: mỗi lớp tự in phần riêng

    # 3. Tính lương hằng tháng
    def tinhLuong(self):
        for nv in self.__dsNV:
            nv.tinhLuongHT()            # đa hình: không cần biết nv thuộc loại nào

    # 4. Tìm theo mã
    def timNV(self, maNV):
        for nv in self.__dsNV:
            if nv.maNV == maNV:
                return nv
        return None

    def __layNV(self, maNV):
        nv = self.timNV(maNV)
        if nv is None:
            raise LookupError(f"Không tìm thấy nhân viên mã {maNV}.")
        return nv

    # 5. Cập nhật lương cơ bản
    def capNhatLuongCB(self, maNV, luongCB):
        nv = self.__layNV(maNV)
        nv.luongCB = luongCB
        nv.tinhLuongHT()                # lương HT phải theo kịp lương CB mới
        return nv

    # 6. Cập nhật số ngày làm (chỉ NV văn phòng)
    def capNhatSoNgay(self, maNV, soNgay):
        nv = self.__layNV(maNV)
        if not isinstance(nv, NVVanPhong):
            raise TypeError(f"{maNV} không phải nhân viên văn phòng, không có số ngày làm.")
        nv.soNgay = soNgay
        nv.tinhLuongHT()
        return nv

    # 7. Lương hằng tháng cao nhất (trả mọi người cùng mức cao nhất)
    def timLuongMax(self):
        if not self.__dsNV:
            return []
        cao_nhat = max(nv.luongHT for nv in self.__dsNV)
        return [nv for nv in self.__dsNV if nv.luongHT == cao_nhat]

    # 8. NV bán hàng có lương hằng tháng thấp nhất
    def timNVBHLuongMin(self):
        dsBH = [nv for nv in self.__dsNV if isinstance(nv, NVBanHang)]
        if not dsBH:
            return []
        thap_nhat = min(nv.luongHT for nv in dsBH)
        return [nv for nv in dsBH if nv.luongHT == thap_nhat]


# ---------------------------------------------------------------- Chương trình chính
DU_LIEU_MAU = [
    ("VP", "VP01", "Nguyễn Văn An", 5_000_000, 22),
    ("VP", "VP02", "Trần Thị Bình", 6_000_000, 20),
    ("VP", "VP03", "Lê Hoàng Cường", 5_500_000, 24),
    ("BH", "BH01", "Phạm Thị Chi", 4_000_000, 100),
    ("BH", "BH02", "Hoàng Văn Dũng", 4_500_000, 150),
    ("BH", "BH03", "Võ Thị Em", 3_800_000, 120),
]


def tieu_de(so, ten):
    print(f"\n=== {so}. {ten} ===")


def main():
    ct = CongTy("CT01", "Công ty ABC")

    tieu_de(1, "Khởi tạo tự động nhân viên")
    ct.khoiTaoTuDong(DU_LIEU_MAU)
    print(f"Đã tạo {ct.soLuongNV} nhân viên (tối đa {CongTy.MAX_NV}).")

    tieu_de(2, "Xuất các nhân viên (chưa tính lương)")
    ct.xuatDS()

    tieu_de(3, "Tính lương hằng tháng")
    ct.tinhLuong()
    ct.xuatDS()

    tieu_de(4, "Tìm nhân viên theo mã")
    for ma in ("BH02", "X99"):
        nv = ct.timNV(ma)
        if nv is None:
            print(f"{ma}: không tìm thấy.")
        else:
            ct.xuatDS([nv])

    tieu_de(5, "Cập nhật lương cơ bản theo mã")
    for ma, luong in (("VP01", 6_000_000), ("X99", 1_000_000), ("BH01", -5)):
        try:
            nv = ct.capNhatLuongCB(ma, luong)
            print(f"{ma}: lương CB → {dinh_dang_tien(nv.luongCB)}, lương HT → {dinh_dang_tien(nv.luongHT)}")
        except (LookupError, ValueError) as loi:
            print(f"{ma}: lỗi — {loi}")

    tieu_de(6, "Cập nhật số ngày làm của NV văn phòng theo mã")
    for ma, ngay in (("VP02", 25), ("BH01", 10)):
        try:
            nv = ct.capNhatSoNgay(ma, ngay)
            print(f"{ma}: số ngày → {nv.soNgay}, lương HT → {dinh_dang_tien(nv.luongHT)}")
        except (LookupError, TypeError, ValueError) as loi:
            print(f"{ma}: lỗi — {loi}")

    tieu_de(7, "Nhân viên có lương hằng tháng cao nhất")
    ct.xuatDS(ct.timLuongMax())

    tieu_de(8, "Nhân viên bán hàng có lương hằng tháng thấp nhất")
    ct.xuatDS(ct.timNVBHLuongMin())

    print("\n=== Minh họa tính trừu tượng ===")
    try:
        NhanVien("X01", "Nhân viên chung chung", 1_000_000)
    except TypeError as loi:
        print(f"Không tạo được NhanVien: {loi}")


if __name__ == "__main__":
    main()
