# transaction.strip làm mất khoảng trắng 2 đầu của chuỗi ban đầu
# chuỗi giao dịch thực tế được phân cách bởi dấu | 
# cần .strip sau split vì còn khoảng trống
# amount là kiểu số nguyên nên cần ép kiểu sang int

transaction = "   nguyEN vAn a | PYTHON-01 | 15000000 | paid   "

transaction.strip()

parts = transaction.split("|")

student_name = parts[0].title().strip()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].upper().strip()

print("Hoc viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", amount, "VND")
print("Trạng thái:", status)