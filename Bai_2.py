branch_count = int(input("Nhập số lượng chi nhánh: "))
class_count = int(input("Nhập số lớp học của mỗi chi nhánh: "))

# Vòng lặp ngoài: Duyệt qua từng chi nhánh từ 1 đến hết branch_count
for branch in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch}")
    
    # SỬA LỖI LOGIC: Đặt biến tổng ở đây để tự động reset về 0 mỗi khi chuyển sang chi nhánh mới
    # GIẢI THÍCH TỔNG QUÁT KHI NGƯỜI DÙNG NHẬP BẤT KỲ DỮ LIỆU NÀO:
    # - Khi bắt đầu vòng lặp của một chi nhánh mới (ví dụ Chi nhánh 2), biến total_students lập tức được gán lại bằng 0.
    # - Toàn bộ dữ liệu của chi nhánh trước đó (dù người dùng nhập bao nhiêu) đều bị xóa sạch khỏi bộ nhớ của biến này.
    # - Nhờ vậy, phép cộng dồn (total_students += student_count) ở vòng lặp trong sẽ luôn luôn bắt đầu cộng từ số 0.
    # - Kết quả in ra ở cuối mỗi chi nhánh luôn luôn là tổng số học viên thực tế của riêng chi nhánh đó, không bao giờ bị cộng dồn sai từ chi nhánh cũ.
    total_students = 0
    
    # Vòng lặp trong: Duyệt qua từng lớp học của chi nhánh hiện tại để người dùng nhập số liệu bất kỳ từ bàn phím
    for classroom in range(1, class_count + 1):
        # Biến student_count sẽ hứng giá trị số nguyên bất kỳ do người dùng nhập vào tại thời điểm đó
        student_count = int(input(f"Nhập số học viên lớp {classroom}: "))
        total_students += student_count  # Cộng dồn giá trị vừa nhập vào tổng riêng của chi nhánh hiện tại
        
    # In kết quả thống kê độc lập của chi nhánh hiện tại sau khi đã cộng tổng xong các lớp
    print(f"Chi nhánh {branch}: {total_students} học viên")