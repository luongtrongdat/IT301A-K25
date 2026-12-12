# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem lộ trình | str | 1. <điểm 1> -> 2. <điểm 2> -> ... | Lộ trình rỗng: in chuỗi rỗng, không lỗi |
| Chèn điểm dừng | str | Đã chèn vào vị trí thành công | Vị trí không phải số nguyên: Lỗi: Vị trí phải là số nguyên; vị trí ngoài 1..n+1: Lỗi: Vị trí phải từ 1 đến <n+1>; tên rỗng/quá 40 ký tự: Lỗi: Tên điểm dừng phải có từ 1 đến 40 ký tự |
| Xóa điểm dừng | str | Đã xóa thành công | Vị trí không phải số nguyên: Lỗi: Vị trí phải là số nguyên; lộ trình rỗng hoặc vị trí ngoài 1..n: Lỗi: Vị trí phải từ 1 đến <n> |
| Sắp lại lộ trình | str | Chọn "1": Đã đảo ngược ; Chọn "2": Đã xoay | Menu phụ sai: Lựa chọn không hợp lệ.; k sai kiểu: Lỗi: Vị trí phải là số nguyên; k ngoài 1..n: Lỗi: Vị trí phải từ 1 đến <n> |
| Thoát | str | Chúc tài xế giao hàng thuận lợi! và dừng chương trình | Menu chính sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
1. Khởi tạo route = make_route() gồm 5 điểm dừng mẫu.
2. Vòng lặp chính hiển thị menu 1..5 và đọc lựa chọn:
   - "1": in lộ trình hiện tại bằng format_route(route).
   - "2": đọc pos qua read_pos và name, gọi insert_stop(route, pos, name). Nếu có ValueError, in Lỗi: <thông báo>, ngược lại in Đã chèn vào vị trí
   - "3": đọc pos qua read_pos, gọi remove_stop(route, pos). Nếu có ValueError, in Lỗi: <thông báo>, ngược lại in Đã xóa
   - "4": hiển thị menu phụ (1 đảo ngược, 2 xoay từ điểm k):
     - "1": gọi reverse_route(route) và in Đã đảo ngược
     - "2": đọc k qua read_pos, gọi rotate_route(route, k), bắt ValueError nếu lỗi hoặc in Đã xoay
     - Khác: in Lựa chọn không hợp lệ..
   - "5": in Chúc tài xế giao hàng thuận lợi! và thoát vòng lặp.
   - Khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..
## 3. Số điểm phải dịch

| Thao tác | Vị trí 1 | Giữa | Cuối | Big-O |
|---|---|---|---|---|
| Chèn | n điểm | khoảng \frac{n}{2} điểm | 0 điểm | O(n) (tệ nhất/trung bình khi dịch); O(1) nếu chèn cuối không tính mở rộng mảng |
| Xóa | n - 1 điểm | khoảng \frac{n}{2} điểm | 0 điểm | O(n) (tệ nhất/trung bình); O(1) khi xóa đúng phần tử cuối |

## 4. Xoay bằng ba lần đảo

| Bước | Lộ trình sau bước |
|---|---|
| Đảo đoạn đầu ([0..1]) | ["Chợ Bến Thành", "Kho Quận 1", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"] |
| Đảo đoạn sau ([2..4]) | ["Chợ Bến Thành", "Kho Quận 1", "Thảo Điền", "Landmark 81", "Nhà thờ Đức Bà"] |
| Đảo cả list ([0..4]) | ["Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền", "Kho Quận 1", "Chợ Bến Thành"] |
Số lần đổi chỗ, bộ nhớ phụ:
