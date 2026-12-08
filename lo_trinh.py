"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    size = len(route)
    # Kiểm tra hết trước khi sửa list: lỗi thì lộ trình giữ nguyên
    if pos < 1 or pos > size + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {size + 1}")
    clean_name = check_name(name)
    target_index = pos - 1  # vị trí 1 ứng với chỉ số 0
    route.append(None)      # thêm một ô trống ở cuối (append ở cuối không dịch gì)
    shift_count = 0
    # Dịch TỪ CUỐI VỀ: route[i] nhận route[i - 1]; đi từ trái sang phải sẽ chép đè một phần tử lên cả đoạn sau
    for index in range(size, target_index, -1):
        route[index] = route[index - 1]
        shift_count += 1
    route[target_index] = clean_name
    return shift_count


def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    size = len(route)
    # Lộ trình rỗng: không có vị trí nào hợp lệ -> "Vị trí phải từ 1 đến 0"
    if pos < 1 or pos > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")
    target_index = pos - 1
    removed_name = route[target_index]
    shift_count = 0
    # Dịch TỪ TRƯỚC RA SAU: route[i] nhận route[i + 1]; đi ngược chiều sẽ chép đè phần tử cuối lên cả đoạn
    for index in range(target_index, size - 1):
        route[index] = route[index + 1]
        shift_count += 1
    route.pop()  # bỏ ô cuối (đã được chép lên trước), không dịch gì
    return removed_name, shift_count


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    left_index = i
    right_index = j
    swap_count = 0
    # Hai chỉ số đi từ hai đầu đoạn vào giữa; đoạn rỗng hoặc một phần tử thì không đổi chỗ lần nào
    while left_index < right_index:
        route[left_index], route[right_index] = route[right_index], route[left_index]
        swap_count += 1
        left_index += 1
        right_index -= 1
    return swap_count


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    # Cả list là đoạn [0 .. len - 1]; list rỗng cho đoạn [0 .. -1] -> 0 lần đổi chỗ
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    size = len(route)
    if k < 1 or k > size:
        raise ValueError(f"Vị trí phải từ 1 đến {size}")
    if k == 1:
        # Bắt đầu từ điểm 1: lộ trình giữ nguyên, không cần đổi chỗ
        return 0
    # Gọi A = k - 1 điểm đầu (chỉ số 0 .. k - 2), B = phần còn lại (k - 1 .. size - 1); cần B rồi A
    swap_count = reverse_range(route, 0, k - 2)          # đảo A
    swap_count += reverse_range(route, k - 1, size - 1)  # đảo B
    swap_count += reverse_range(route, 0, size - 1)      # đảo cả list: (A đảo, B đảo) đảo lại = B, A
    return swap_count
