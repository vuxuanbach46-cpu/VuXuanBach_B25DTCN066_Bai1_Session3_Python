print (" --- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG --- ")

# Vòng lặp chạy 3 lần dể nhập Lương cho 3 nhân viên
# Khoi tạo chiếc hộp dựng tổng tiền
total_budget = 0

for employee_number in range(1, 4):

  print ("Đang xử lý nhân viên số", employee_number)
  # Nhập mức Lương
  salary = int(input(" Nhập mức Lương (VNĐ): "))

  # Thực hiện thao tác cộng don tiền vào chiếc hộp
  total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print (" KẾT QUẢ: TONG NGÂN SÁCH CAN CHUAN BI LÀ:", total_budget, "VNĐ")