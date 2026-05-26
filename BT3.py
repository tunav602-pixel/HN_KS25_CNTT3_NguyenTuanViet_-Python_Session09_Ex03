#   - Input hệ thống: 
#     + choice: Lựa chọn menu từ người dùng (Kiểu dữ liệu mong đợi: int, Phạm vi: 1-4).
#     + input_product / remove_product: Mã đơn hàng do người dùng nhập (Kiểu dữ liệu: str).
#   - Output hệ thống:
#     + Danh sách đơn hàng được định dạng hiển thị trực quan (Kiểu dữ liệu hiển thị: str).
#     + Các thông báo phản hồi trạng thái thành công hoặc thông báo lỗi nghiệp vụ (Kiểu dữ liệu: str).
#
# * ĐỀ XUẤT GIẢI PHÁP XỬ LÝ 3 BẪY NGHIỆP VỤ:
#   - Bẫy 1 (Chuẩn hóa mã): Sử dụng phương thức chuỗi `.strip()` để loại bỏ khoảng trắng thừa 
#     ở hai đầu và `.upper()` để chuyển toàn bộ ký tự thành chữ in hoa tiêu chuẩn.
#   - Bẫy 2 (Xóa mã không tồn tại): Sử dụng toán tử toán học `not in` để kiểm tra sự tồn tại 
#     của mã đơn hàng trong `order_list` trước khi thực hiện hàm `.remove()`.
#   - Bẫy 3 (Nhập sai menu): Sử dụng khối lệnh `try - except ValueError` để bắt lỗi khi người dùng 
#     nhập chữ/ký tự đặc biệt, kết hợp điều kiện `if choice <= 0 or choice > 4` để bắt lỗi nhập ngoài phạm vi.
#
# * THIẾT KẾ THUẬT TOÁN (LUỒNG CHƯƠNG TRÌNH):
#   Bắt đầu vòng lặp vô hạn (while True) -> Hiển thị Menu -> Nhận đầu vào (choice) ->
#   Kiểm tra tính hợp lệ của choice (Nếu lỗi -> Báo lỗi -> Quay lại menu) ->
#   Nếu hợp lệ -> Khớp lựa chọn (match-case):
#     + Case 1: Duyệt mảng bằng `enumerate` -> Hiển thị danh sách số thứ tự kèm mã.
#     + Case 2: Nhận mã mới -> Chuẩn hóa chuỗi -> `.append()` vào danh sách -> Hiển thị lại danh sách mới.
#     + Case 3: Nhận mã cần xóa -> Chuẩn hóa chuỗi -> Kiểm tra bằng `not in` -> 
#               Nếu không thấy thì báo lỗi / Nếu thấy thì `.remove()`.
#     + Case 4: Thoát chương trình (break).
order_list = ["GE001", "GE002", "GE003"]
while True:
    try:
        choice = int(input("""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Thêm đơn hàng mới
3. Xóa đơn hàng theo mã
4. Thoát chương trình
Mời bạn nhập lựa chọn:  """))

        if choice <= 0 or choice > 4:
            print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")
            continue 
        match choice:
            case 1:
                for number, product in enumerate(order_list):
                    print(f"{number + 1}. {product}")
            case 2:
                input_product = input("Nhập đơn hàng mới: ").strip().upper()
                order_list.append(input_product)
                print("Danh sách sản phẩm mới: ")
                for number, product in enumerate(order_list):
                    print(f"{number + 1}. {product}")
            case 3:
                remove_product = input("Nhập mã đơn hàng cần xóa: ").strip().upper()
                if remove_product not in order_list:
                    print("Không tìm thấy mã đơn hàng cần xóa.")
                else:
                    order_list.remove(remove_product)
            case 4:
                break




    except ValueError:
        print("\nMenu không có lựa chọn này! Vui lòng nhập từ 1 đến 4.")