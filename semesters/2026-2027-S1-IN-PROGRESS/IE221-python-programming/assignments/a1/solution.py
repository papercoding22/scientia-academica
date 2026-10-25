# IE221.G11.CN1.CNTT — BT 01
# Họ tên: [điền trong bản nộp riêng]
# MSSV: [điền trong bản nộp riêng]

# Câu 1: Chọn VS Code + Jupyter Notebook trên máy tính.
# Notebook đi kèm dùng Python local; không cần tài khoản Azure/Google Colab.
import sys

print("Câu 1: Kiểm tra môi trường Python")
print("Phiên bản Python:", sys.version.split()[0])
print("Kiểm tra chạy chương trình:", 2 + 3)

# Câu 2: Nhập thông tin, in ra chuỗi và kiểm tra kiểu dữ liệu.
print("\nCâu 2: Nhập, xuất và kiểm tra kiểu dữ liệu")
thong_tin = input("Nhập thông tin: ")
print("Thông tin đã nhập:", thong_tin)
print("Kiểu dữ liệu:", type(thong_tin))

# Câu 3: Nhập hai string, hiển thị bằng cả dấu phẩy và toán tử +.
print("\nCâu 3: Kết hợp hai string")
chuoi_thu_nhat = input("Nhập chuỗi thứ nhất: ")
chuoi_thu_hai = input("Nhập chuỗi thứ hai: ")
print("Dùng dấu phẩy:", chuoi_thu_nhat, chuoi_thu_hai)
print("Dùng toán tử +:", chuoi_thu_nhat + chuoi_thu_hai)

# Câu 4: Lồng trực tiếp input() trong print().
print("\nCâu 4: Lồng input() trong print()")
print("Giá trị vừa nhập:", input("Nhập thông tin cần xuất: "))
