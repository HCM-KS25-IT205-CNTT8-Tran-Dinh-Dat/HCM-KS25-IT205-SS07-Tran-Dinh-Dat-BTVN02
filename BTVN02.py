transaction = "  nguyễn văn a | PYTHON-01 | 1500000 | paid  "

# Xóa khoảng trắng đầu cuối
transaction = transaction.strip()

# Tách dữ liệu
parts = transaction.split("|")

# Chuẩn hóa dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

# In kết quả
print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", format(amount, ","), "VND")
print("Trạng thái:", status)