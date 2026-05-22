so_luong_hoa_don = int(input("Nhập số lượng hóa đơn trong ca: "))

max_hoa_don = None
min_hoa_don = None

for i in range(1, so_luong_hoa_don + 1):
    gia_tri = int(input(f"Nhập giá trị hóa đơn thứ {i}: "))

    if max_hoa_don is None or gia_tri > max_hoa_don:
        max_hoa_don = gia_tri

    if min_hoa_don is None or gia_tri < min_hoa_don:
        min_hoa_don = gia_tri

print(f"Hóa đơn có giá trị cao nhất: {max_hoa_don} VND")
print(f"Hóa đơn có giá trị thấp nhất: {min_hoa_don} VND")