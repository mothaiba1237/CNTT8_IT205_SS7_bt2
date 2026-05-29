# 1. PHÂN TÍCH LỖI

# - transaction.strip() không làm thay đổi chuỗi gốc
#   vì string trong Python là immutable (bất biến).
# - Chuỗi giao dịch được phân tách bằng ký tự "|".
# - transaction.split("-") là sai vì "-" chỉ xuất hiện trong mã khóa học.
# - Tách sai delimiter làm dữ liệu trong parts bị lệch vị trí.
# - Cần strip() từng phần sau split() để loại bỏ khoảng trắng thừa.
# - Cần chuyển amount sang kiểu số để định dạng tiền bằng dấu phẩy.

# 2. SỬA LỖI

transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

transaction = transaction.strip()

parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

print("Học viên:", student_name)
print("Khóa học:", course_code)
print("Số tiền:", format(amount, ",") + " VND")
print("Trạng thái:", status)