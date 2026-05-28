# (1) Phân tích lỗi
# Vì sao cách duyệt này khiến báo cáo không gom dữ liệu theo từng chi nhánh?
# Vì cách duyệt này đang đặt sai thứ tự vòng lặp. Khi đề bài muốn duyệt 3 tháng của từng chi nhánh nhưng lại đặt vòng lặp tháng ở ngoài vì thế vòng lặp tháng kiểm soát vòng lặp của chi nhán
# dẫn đến sai lệch về thứ tự và dễ nhầm lẫn khi thống kê và so sánh.

# Theo yêu cầu nghiệp vụ, vòng lặp ngoài nên duyệt theo chi nhánh hay theo tháng?
# Theo yêu cầu nghiệp vụ vòng lặp ngoài nên duyệt theo chi nhánh.

# Vòng lặp trong nên duyệt theo chi nhánh hay theo tháng?
# Vòng lặp trong nên duyệt theo tháng

# (2) Sửa lỗi
# Viết lại source code đúng chuẩn.
#
# Đảm bảo hệ thống báo cáo chính xác theo quy định nghiệp vụ
branch_count = int(input("Nhập số lượng chi nhánh: "))
month_count = 3

result = ""

for branch in range(1, branch_count + 1):
    for month in range(1, month_count + 1):
        revenue = int(
            input(f"Nhập doanh thu Chi nhánh {branch}, tháng {month}: ")
        )
        
        result = result + f"Chi nhánh {branch}, tháng {month}: {revenue} triệu đồng\n"
    print()

print("-------------- Kết quả --------------")
print(result)
