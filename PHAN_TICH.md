Phân tích và thiết kế: lộ trình Ahamove

1. Input/Output của từng chức năng, trong trường hợp thường và trong từng bẫy.
=>
    * Dữ liệu dùng chung:
        + Lộ trình route là list tên điểm dừng (str) theo thứ tự đi. Với tài xế, điểm dừng đánh số từ 1; trong code chỉ số = vị trí - 1.
        + Dữ liệu mẫu make_route() (bản sao, có sẵn), n = 5:
        | Vị trí | Chỉ số | Điểm dừng |
        |---|---|---|
        | 1 | 0 | Kho Quận 1 |
        | 2 | 1 | Chợ Bến Thành |
        | 3 | 2 | Nhà thờ Đức Bà |
        | 4 | 3 | Landmark 81 |
        | 5 | 4 | Thảo Điền |
    * Hàm nghiệp vụ (lo_trinh.py, tự dịch/đổi chỗ bằng chỉ số, không insert, pop(i), reverse, [::-1], reversed, cắt lát):
        + insert_stop(route, pos: int, name: str) -> int số điểm dịch sang phải = n - pos + 1.
        + remove_stop(route, pos: int) -> (tên đã xóa, số điểm dịch sang trái = n - pos).
        + reverse_range(route, i, j) -> int số lần đổi chỗ trong đoạn route[i..j]; reverse_route(route) -> int = n // 2.
        + rotate_route(route, k: int) -> int số lần đổi chỗ (ba lần đảo đoạn).
        + Thứ tự kiểm tra của insert_stop: vị trí -> tên. Mọi lỗi đều báo trước khi sửa list, nên lỗi thì lộ trình giữ nguyên.
    * read_pos(prompt) (main.py): đọc chuỗi, bỏ khoảng trắng; "3", " 3 ", "-1" -> int; "abc", "1.5", "" -> ValueError("Vị trí phải là số nguyên").
    * Chức năng 1 - Xem lộ trình:
        + Thường: "1. Kho Quận 1 -> 2. Chợ Bến Thành -> 3. Nhà thờ Đức Bà -> 4. Landmark 81 -> 5. Thảo Điền"
        + Lộ trình rỗng (xóa hết): "Lộ trình trống."
    * Chức năng 2 - Chèn điểm dừng (nhắc "Vị trí chèn: ", "Tên điểm dừng: "):
        + Thường: (2, "Vincom Đồng Khởi") -> "Đã chèn vào vị trí 2 (dịch 4 điểm)." (dịch 4 điểm từ vị trí 2..5 sang phải).
        + Bẫy 1: chèn cuối (pos = n + 1) -> "(dịch 0 điểm)"; chèn đầu (pos = 1) -> "(dịch n điểm)".
        + Bẫy 5: vị trí 0, 9 khi n = 6 -> "Lỗi: Vị trí phải từ 1 đến 7"; "abc" -> "Lỗi: Vị trí phải là số nguyên"; tên "" hoặc "   " hoặc dài hơn 40 ký tự -> "Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự".
        + Tên " Vincom Đồng Khởi " được bỏ khoảng trắng hai đầu (check_name có sẵn).
    * Chức năng 3 - Xóa điểm dừng (nhắc "Vị trí xóa: "):
        + Thường: mẫu, vị trí 3 -> "Đã xóa Nhà thờ Đức Bà (dịch 2 điểm)."
        + Bẫy 1: xóa điểm cuối -> "(dịch 0 điểm)"; xóa điểm đầu -> "(dịch n - 1 điểm)".
        + Bẫy 5: vị trí 0 khi n = 6 -> "Lỗi: Vị trí phải từ 1 đến 6"; lộ trình rỗng -> "Lỗi: Vị trí phải từ 1 đến 0"; "abc" -> "Lỗi: Vị trí phải là số nguyên".
    * Chức năng 4 - Sắp lại lộ trình (menu phụ "1. Đảo ngược  2. Bắt đầu từ điểm thứ k", nhắc "Chọn cách sắp: "):
        + 1 - reverse_route: mẫu -> "Đã đảo ngược (2 lần đổi chỗ)."; 6 điểm -> 3 lần; rỗng/1 điểm -> 0 lần.
        + 2 - rotate_route (nhắc "Bắt đầu từ điểm: "): 6 điểm, k = 3 -> "Đã xoay (6 lần đổi chỗ)."
            - Bẫy 3: k = 1 -> giữ nguyên, "Đã xoay (0 lần đổi chỗ)."; k = n -> điểm cuối lên đầu (mẫu: Thảo Điền, Kho Quận 1, ...).
            - Bẫy 4: 200.000 điểm, k = 100.001 -> 200.000 lần đổi chỗ, ~11 ms.
            - Bẫy 5: k = 0 hoặc k > n -> "Lỗi: Vị trí phải từ 1 đến <n>"; "abc" -> "Lỗi: Vị trí phải là số nguyên".
        + Bẫy 5: chọn khác 1/2 -> "Lựa chọn không hợp lệ."
    * Chức năng 5 - Thoát: in "Chúc tài xế giao hàng thuận lợi!". Hết dữ liệu nhập (EOF) cũng thoát như vậy.
    * Bẫy 5 - menu chính: "x", "0", "" -> "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
--------------------------------------------------------------
2. Luồng chương trình (mã giả).
=>
    route = make_route()
    lặp mãi:
        in menu chính
        choice = nhập "Chọn chức năng (1-5): "
        nếu choice = "5": in "Chúc tài xế giao hàng thuận lợi!", thoát vòng lặp
        nếu choice là "1".."4": gọi chức năng tương ứng
        ngược lại: in "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
        hàm báo ValueError -> in "Lỗi: <thông báo>" rồi quay lại menu (không dừng chương trình)

    insert_stop(route, pos, name):
        n = len(route)
        nếu pos < 1 hoặc pos > n + 1: lỗi "Vị trí phải từ 1 đến <n + 1>"
        name = check_name(name)
        route.append(None)                     # thêm ô trống ở cuối
        với i = n, n - 1, ..., pos:             # TỪ CUỐI VỀ
            route[i] = route[i - 1]; shifts += 1
        route[pos - 1] = name; trả shifts       # shifts = n - pos + 1

    remove_stop(route, pos):
        n = len(route)
        nếu pos < 1 hoặc pos > n: lỗi "Vị trí phải từ 1 đến <n>"
        removed = route[pos - 1]
        với i = pos - 1, ..., n - 2:            # TỪ TRƯỚC RA SAU
            route[i] = route[i + 1]; shifts += 1
        route.pop()                             # bỏ ô cuối, không dịch gì
        trả (removed, shifts)                   # shifts = n - pos

    reverse_range(route, i, j):
        khi i < j: đổi chỗ route[i], route[j]; swaps += 1; i += 1; j -= 1
        trả swaps

    rotate_route(route, k):
        nếu k < 1 hoặc k > n: lỗi "Vị trí phải từ 1 đến <n>"
        nếu k = 1: trả 0
        trả reverse_range(route, 0, k - 2) + reverse_range(route, k - 1, n - 1) + reverse_range(route, 0, n - 1)

    * Hàm nghiệp vụ trong lo_trinh.py chỉ nhận tham số, trả giá trị hoặc báo ValueError; mọi input()/print() nằm trong main.py.
    * Bẫy 2 - vì sao chiều dịch quan trọng (ví dụ [A, B, C, _], chèn X vào chỉ số 0):
        + Đúng (từ cuối về): [A, B, C, C] -> [A, B, B, C] -> [A, A, B, C] -> đặt X: [X, A, B, C].
        + Sai (từ trái sang): route[1] = route[0] -> [A, A, C, _]; route[2] = route[1] -> [A, A, A, _] ... B và C bị ghi đè mất.
        + Xóa thì ngược lại: phải dịch từ trước ra sau (route[i] = route[i + 1] với i tăng dần); đi từ cuối về sẽ chép phần tử cuối đè lên cả đoạn.
--------------------------------------------------------------
3. Bảng số điểm phải dịch khi chèn, xóa với n điểm.
=>
    | Thao tác | Vị trí 1 (đầu) | Giữa (pos ≈ n/2) | Cuối | Công thức | Big-O |
    |---|---|---|---|---|---|
    | Chèn | n | ≈ n/2 | 0 (pos = n + 1) | n - pos + 1 | O(n) xấu nhất và trung bình; O(1) ở cuối |
    | Xóa | n - 1 | ≈ n/2 | 0 (pos = n) | n - pos | O(n) xấu nhất và trung bình; O(1) ở cuối |
    * Kiểm chứng với mẫu n = 5: chèn vị trí 1/3/5/6 dịch 5/3/1/0 điểm; xóa vị trí 1/3/5 dịch 4/2/0 điểm (chạy thật khớp).
    * Đo thật trên 200.000 điểm (Python 3.14.7, Windows 11): chèn đầu dịch 200.000 điểm, ~7,4 ms; chèn cuối dịch 0, ~0,3 ms; xóa đầu dịch 199.999 điểm, ~6,5 ms.
    * Một lần chèn/xóa ở đầu là O(n) - chấp nhận được khi làm một lần, nhưng nếu lặp lại n lần (ví dụ chèn lần lượt n điểm vào đầu) sẽ thành O(n²). Vì vậy append/pop ở cuối là rẻ nhất.
--------------------------------------------------------------
4. Chạy tay rotate_route trên 5 điểm mẫu với k = 3.
=>
    * A = 2 điểm trước điểm 3 (chỉ số 0..1), B = điểm 3 trở đi (chỉ số 2..4). Kết quả cần: B rồi A.
    | Bước | Lời gọi | Đổi chỗ | Lộ trình sau bước |
    |---|---|---|---|
    | Ban đầu | - | - | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
    | Đảo đoạn đầu (A) | reverse_range(route, 0, 1) | [0] <-> [1]: 1 lần | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
    | Đảo đoạn sau (B) | reverse_range(route, 2, 4) | [2] <-> [4]: 1 lần ([3] ở giữa đứng yên) | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
    | Đảo cả list | reverse_range(route, 0, 4) | [0] <-> [4], [1] <-> [3]: 2 lần | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |
    * Tổng 1 + 1 + 2 = 4 lần đổi chỗ; kết quả bắt đầu từ Nhà thờ Đức Bà, hai điểm đầu xuống cuối giữ đúng thứ tự (khớp kiem_tra.py).
    * Vì sao ba lần đảo cho đúng kết quả?
        + Ký hiệu X^R là X đảo ngược. Đảo cả list (P Q) cho (P Q)^R = Q^R P^R: hai khối đổi chỗ cho nhau, đồng thời mỗi khối bị đảo bên trong.
        + Nếu đảo thẳng (A B) thì được B^R A^R - đúng vị trí khối nhưng sai thứ tự bên trong. Nên ta đảo trước từng khối: (A^R B^R), rồi đảo cả list: (A^R B^R)^R = (B^R)^R (A^R)^R = B A.
        + Ví dụ trên: A = [Kho, Chợ], B = [Nhà thờ, Landmark, Thảo Điền] -> B A = [Nhà thờ, Landmark, Thảo Điền, Kho, Chợ].
        + Bẫy 3: k = 1 thì A rỗng, B = cả list: (B^R)^R = B -> giữ nguyên (code trả 0 luôn, không đổi chỗ thừa). k = n thì B = [điểm cuối]: điểm cuối lên đầu.
    * Số lần đổi chỗ theo n: ⌊(k-1)/2⌋ + ⌊(n-k+1)/2⌋ + ⌊n/2⌋, luôn bằng n hoặc n - 1 (k ≥ 2). Mỗi phần tử được đổi chỗ khoảng 2 lần -> O(n) thời gian.
    | n, k | 5, 3 | 6, 3 | 10, 6 | 200.000, 100.001 |
    |---|---|---|---|---|
    | Số lần đổi chỗ (chạy thật) | 4 | 6 | 9 | 200.000 (~11 ms) |
    * Bộ nhớ phụ so với cách cắt lát:
        + Cắt lát: route[:] = route[k-1:] + route[:k-1] tạo 2 list con rồi 1 list ghép, cùng lúc giữ thêm ≈ 2n tham chiếu -> O(n) bộ nhớ phụ (200.000 điểm ≈ 2 × 1,6 MB con trỏ).
        + Ba lần đảo: chỉ vài biến chỉ số (left, right, swap_count) -> O(1) bộ nhớ phụ, không tạo list mới. Thời gian cả hai đều O(n).
--------------------------------------------------------------
5. Bộ dữ liệu thử: kết quả mong đợi (tính tay trước) và kết quả chạy thật.
=>
    | # | Bẫy | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
    |---|---|---|---|---|
    | 1 | Thường | insert_stop(mẫu, 2, " Vincom Đồng Khởi ") | 4; route[1] = "Vincom Đồng Khởi" | 4, giống mong đợi |
    | 2 | Bẫy 1 | chèn vị trí n + 1 = 7 (n = 6) | 0, điểm mới ở cuối | 0 |
    | 3 | Bẫy 1 | chèn vị trí 1 (n = 7) | 7 | 7 |
    | 4 | Bẫy 5 | insert_stop(n = 8, 10 hoặc 0, "X") | "Vị trí phải từ 1 đến 9" | giống mong đợi |
    | 5 | Bẫy 5 | insert_stop(_, 1, "   ") | "Tên điểm dừng phải có từ 1 đến 40 ký tự" | giống mong đợi |
    | 6 | Thường | remove_stop(mẫu, 3) | ("Nhà thờ Đức Bà", 2) | giống mong đợi |
    | 7 | Bẫy 1 | xóa điểm cuối | dịch 0 | 0 |
    | 8 | Bẫy 5 | remove_stop([], 1) | "Vị trí phải từ 1 đến 0" | giống mong đợi |
    | 9 | Thường | reverse_route(mẫu) | 2 lần, list đảo ngược | 2 |
    | 10 | Thường | reverse_range([1..6], 1, 4) | 2 lần, [1, 5, 4, 3, 2, 6] | giống mong đợi |
    | 11 | Thường | rotate_route(mẫu, 3) | Nhà thờ, Landmark, Thảo Điền, Kho, Chợ | giống mong đợi |
    | 12 | Bẫy 3 | rotate_route(mẫu, 1) / (mẫu, 5) | giữ nguyên / Thảo Điền lên đầu | giống mong đợi |
    | 13 | Bẫy 4 | rotate_route(0..199.999, 100.001) | r[0] = 100.000, r[-1] = 99.999, 200.000 lần, < 2 giây | giống mong đợi, ~11 ms |
    | 14 | Bẫy 5 | rotate_route(mẫu, 6) | "Vị trí phải từ 1 đến 5" | giống mong đợi |
    | 15 | Bẫy 5 | read_pos: "abc" | "Vị trí phải là số nguyên" | giống mong đợi |
    | 16 | Bẫy 5 | menu phụ "5" / menu chính "x" | "Lựa chọn không hợp lệ." / "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." | giống mong đợi |
--------------------------------------------------------------
6. Độ phức tạp (n = số điểm dừng).
=>
    | Hàm | Thời gian | Bộ nhớ phụ |
    |---|---|---|
    | `insert_stop` | O(n - pos + 1): O(n) ở đầu, O(1) ở cuối | O(1) (thêm đúng 1 ô) |
    | `remove_stop` | O(n - pos): O(n) ở đầu, O(1) ở cuối | O(1) |
    | `reverse_range(i, j)` | O(j - i), ⌊(j - i + 1)/2⌋ lần đổi chỗ | O(1) |
    | `reverse_route` | O(n), ⌊n/2⌋ lần đổi chỗ | O(1) |
    | `rotate_route` | O(n), ≤ n lần đổi chỗ | O(1) |
--------------------------------------------------------------
7. Kết quả chạy.
=>
    * `python kiem_tra.py`:
```
ĐẠT      | chèn điểm dừng, đếm số điểm dịch
ĐẠT      | xóa điểm dừng, đếm số điểm dịch
ĐẠT      | đảo ngược bằng hai chỉ số
ĐẠT      | xoay lộ trình tại chỗ
ĐẠT      | xoay 200.000 điểm
ĐẠT      | chạy thử main.py với các thao tác mẫu
Kết quả: 6/6 mục đạt
```
