"""
Input:
choice_input: Chuỗi lựa chọn menu chính
sub_choice_input: Chuỗi lựa chọn menu con ở chức năng 2
input_id, input_status: Mã đơn và trạng thái nhập vào
edit_pos_str, delete_pos_str: Vị trí đơn hàng cần sửa hoặc xóa nhập từ bàn phím
Output: Danh sách đơn hàng hiện tại, thông tin đơn hàng bị xóa, bảng thống kê số lượng

Luồng chương trình:
Bước 1: Sử dụng vòng lặp while hiển thị menu. Nhập choice_input, kiểm tra bằng trước khi ép kiểu sang số nguyên choice
Bước 2: Phân nhánh xử lý bằng match choice
Case 1: Kiểm tra danh sách đơn hàng. Nếu rỗng thì báo trống, ngược lại thì in danh sách
Case 2: Sử dụng vòng lặp while hiển thị menu con cập nhật. Nhập sub_choice_input, kiểm tra trước rồi ép kiểu sang sub_choice. 
Phân nhánh bằng match sub_choice
    Case 1: Nhập mã đơn và trạng thái. Chuẩn hóa rồi ghép chuỗi theo định dạng rồi thêm vào cuối danh sách 
    Case 2: Nhập edit_pos_str. Kiểm tra nếu không hợp lệ báo vị trí không hợp lệ. 
    Nếu là số, kiểm tra tính hợp lệ trong phạm vi danh sách
    nếu hợp lệ thì cho nhập mã và trạng thái mới, chuẩn hóa rồi gán đè vào vị trí index = vị trí - 1. 
    Ngược lại báo Không tồn tại đơn hàng ở vị trí này
    Case 3: Nhập delete_pos_str. Kiểm tra trước nếu hợp lệ, dùng pop(index) để xóa, in đơn hàng bị xóa 
    nếu không hợp lệ báo lỗi phù hợp.
    Case 4: Dùng lệnh break để thoát menu con, quay về menu chính.
    Case _: Báo lựa chọn không hợp lệ.
Case 3: Khởi tạo 4 biến đếm bằng 0. Duyệt qua danh sách, tách chuỗi để lấy phần trạng thái, dùng câu lệnh điều kiện
để tăng biến đếm tương ứng. In bảng thống kê đầy đủ kể cả khi danh sách rỗng.
Case 4: In thông báo và dùng lệnh break để kết thúc chương trình.
Case _: Báo lỗi trực tiếp nếu nhập số nằm ngoài khoảng từ 1 đến 4.
"""

order_list = ["GE001 - PENDING", "GE002 - DELIVERING", "GE003 - CANCELLED"]

while True:
    print(f"""
===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====
1. Hiển thị danh sách đơn hàng
2. Cập nhật danh sách đơn hàng
3. Thống kê đơn hàng theo trạng thái
4. Thoát chương trình
""")
    
    choice_input = input("Nhập lựa chọn của bạn (1-4): ").strip()
    
    if not choice_input.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue
        
    choice = int(choice_input)
    
    match choice:
        case 1:
            if len(order_list) == 0:
                print("Danh sách đơn hàng hiện đang trống.")
            else:
                print("Danh sách đơn hàng hiện tại:")
                for index, order in enumerate(order_list, 1):
                    print(f"{index}. {order}")
                    
        case 2:
            while True:
                print(f"""
----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----
1. Thêm đơn hàng mới
2. Sửa đơn hàng theo vị trí
3. Xóa đơn hàng theo vị trí
4. Quay lại menu chính
""")
                sub_choice_input = input("Nhập lựa chọn của bạn (1-4): ").strip()
                
                if not sub_choice_input.isdigit():
                    print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                    continue
                    
                sub_choice = int(sub_choice_input)
                
                match sub_choice:
                    case 1:
                        input_id = input("Nhập mã đơn hàng: ").strip().upper()
                        input_status = input("Nhập trạng thái đơn hàng: ").strip().upper()
                        new_order = f"{input_id} - {input_status}"
                        order_list.append(new_order)
                        print("Thêm đơn hàng thành công.")
                        
                    case 2:
                        edit_pos_str = input("Nhập vị trí cần sửa: ").strip()
                        if not edit_pos_str.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue
                            
                        edit_pos = int(edit_pos_str)
                        if edit_pos < 1 or edit_pos > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            new_id = input("Nhập mã đơn hàng mới: ").strip().upper()
                            new_status = input("Nhập trạng thái mới: ").strip().upper()
                            order_list[edit_pos - 1] = f"{new_id} - {new_status}"
                            print("Cập nhật đơn hàng thành công.")
                            
                    case 3:
                        delete_pos_str = input("Nhập vị trí cần xóa: ").strip()
                        if not delete_pos_str.isdigit():
                            print("Vị trí không hợp lệ!")
                            continue
                            
                        delete_pos = int(delete_pos_str)
                        if delete_pos < 1 or delete_pos > len(order_list):
                            print("Không tồn tại đơn hàng ở vị trí này!")
                        else:
                            removed_order = order_list.pop(delete_pos - 1)
                            print(f"Đã xóa đơn hàng: {removed_order}")
                            
                    case 4:
                        break
                        
                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
                        
        case 3:
            count_pending = 0
            count_delivering = 0
            count_completed = 0
            count_cancelled = 0
            
            for order in order_list:
                parts = order.split(" - ")
                if len(parts) == 2:
                    status = parts[1]
                    match status:
                        case "PENDING":
                            count_pending += 1
                        case "DELIVERING":
                            count_delivering += 1
                        case "COMPLETED":
                            count_completed += 1
                        case "CANCELLED":
                            count_cancelled += 1
                            
            print("\n===== THỐNG KÊ ĐƠN HÀNG =====")
            print(f"PENDING: {count_pending}")
            print(f"DELIVERING: {count_delivering}")
            print(f"COMPLETED: {count_completed}")
            print(f"CANCELLED: {count_cancelled}")
            print(f"Tổng số đơn hàng: {len(order_list)}")
            
        case 4:
            print("Thoát chương trình")
            break
            
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")