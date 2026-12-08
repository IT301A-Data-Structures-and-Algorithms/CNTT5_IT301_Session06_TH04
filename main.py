"""Chương trình menu dòng lệnh lộ trình tài xế Ahamove. Chạy: python main.py"""
from lo_trinh import make_route, insert_stop, remove_stop, reverse_route, rotate_route


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - LỘ TRÌNH HÔM NAY =====")
    print("1. Xem lộ trình")
    print("2. Chèn điểm dừng")
    print("3. Xóa điểm dừng")
    print("4. Sắp lại lộ trình")
    print("5. Thoát")


def read_pos(prompt):
    """Đọc vị trí là số nguyên; không phải số nguyên báo ValueError("Vị trí phải là số nguyên")."""
    text = input(prompt).strip()
    # Cho phép dấu trừ ở đầu (số âm là số nguyên, hàm nghiệp vụ sẽ báo ngoài khoảng); phần còn lại chỉ gồm chữ số 0-9
    digits = text[1:] if text.startswith("-") else text
    if digits == "" or not digits.isascii() or not digits.isdigit():
        raise ValueError("Vị trí phải là số nguyên")
    return int(text)


def show_route(route):
    # Chức năng 1: "1. Kho Quận 1 -> 2. Chợ Bến Thành -> ..."
    if len(route) == 0:
        print("Lộ trình trống.")
        return
    parts = [f"{number}. {name}" for number, name in enumerate(route, start=1)]
    print(" -> ".join(parts))


def add_stop(route):
    # Chức năng 2: đọc vị trí rồi tên; insert_stop kiểm tra khoảng vị trí và tên
    pos = read_pos("Vị trí chèn: ")
    name = input("Tên điểm dừng: ")
    shift_count = insert_stop(route, pos, name)
    print(f"Đã chèn vào vị trí {pos} (dịch {shift_count} điểm).")


def delete_stop(route):
    # Chức năng 3: đọc vị trí cần xóa
    pos = read_pos("Vị trí xóa: ")
    removed_name, shift_count = remove_stop(route, pos)
    print(f"Đã xóa {removed_name} (dịch {shift_count} điểm).")


def arrange_menu(route):
    # Chức năng 4, menu phụ: 1 đảo ngược, 2 bắt đầu từ điểm thứ k
    print("1. Đảo ngược  2. Bắt đầu từ điểm thứ k")
    choice = input("Chọn cách sắp: ").strip()
    if choice == "1":
        swap_count = reverse_route(route)
        print(f"Đã đảo ngược ({swap_count} lần đổi chỗ).")
    elif choice == "2":
        start = read_pos("Bắt đầu từ điểm: ")
        swap_count = rotate_route(route, start)
        print(f"Đã xoay ({swap_count} lần đổi chỗ).")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    route = make_route()
    # Bảng chọn chức năng 1-4; chức năng 5 (thoát) xử lý riêng
    actions = {
        "1": show_route,
        "2": add_stop,
        "3": delete_stop,
        "4": arrange_menu,
    }
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                print("Chúc tài xế giao hàng thuận lợi!")
                break
            if choice in actions:
                actions[choice](route)
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except EOFError:
            # Hết dữ liệu nhập (ví dụ chạy tự động) thì thoát, không báo lỗi
            print()
            print("Chúc tài xế giao hàng thuận lợi!")
            break
        except ValueError as error:
            # Lỗi dữ liệu: vị trí ngoài khoảng / không phải số nguyên, tên trống
            print(f"Lỗi: {error}")
        except Exception as error:
            # Lỗi bất ngờ ở một thao tác không được làm dừng cả chương trình
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()
