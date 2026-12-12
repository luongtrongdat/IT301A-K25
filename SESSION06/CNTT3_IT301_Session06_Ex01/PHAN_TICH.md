# Phân tích và thiết kế: quầy thuốc Long Châu

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem quầy thuốc| Str| Danh sách thuốc| Không có bẫy|
| Nhập thuốc| Str| Thêm thuốc thành công| Bẫy 3 — Dữ liệu sai|
| Tra cứu thuốc | str | Vị trí , còn <n> hộp hoặc Không có thuốc này | Không có bẫy lỗi |
| Bán thuốc | str | Đã bán thành công | Lỗi: Không có thuốc; Lỗi: Số hộp phải là số nguyên dương; Lỗi: Không đủ hàng |
| Thoát | str | Đã đóng quầy. Chúc sức khỏe! và dừng vòng lặp | Menu sai (choice khác "1".."5"): Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |

## 2. Luồng chương trình
1. Khởi tạo shelf = make_shelf() gồm 3 thuốc mẫu (LC101, LC102, LC103), đặt lại copies = 0, checks = 0.
2. Lặp vô hạn cho đến khi chọn "5":
   - Gọi show_menu() và đọc choice = input("Chọn chức năng (1-5): ").strip().
   - Nếu choice == "1": gọi show_shelf(shelf).
   - Nếu choice == "2": đọc code, name, qty_text; gọi receive(shelf, code, name, qty_text) trong khối try...except ValueError, in thông báo tương ứng hoặc Lỗi
   - Nếu choice == "3": đọc code; ghi nhận before = shelf.checks, gọi idx = shelf.find(code), tính k = shelf.checks - before, in vị trí hoặc thông báo không tìm thấy kèm số lần so sánh k.
   - Nếu choice == "4": đọc code, qty_text; gọi sell(shelf, code, qty_text) trong khối try...except ValueError, in thông báo bán thành công hoặc Lỗi
   - Nếu choice == "5": in Đã đóng quầy. Chúc sức khỏe! và break.
   - Các trường hợp khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5..
## 3. Mảng động khi thêm 1 đến 9 thuốc

| Lần thêm | size | capacity | copies |
|---|---|---|---|
| 1 | 1 | 1 | 0 |
| 2 | 2 | 2 | 1 |
| 3 | 3 | 4 | 3 |
| 4 | 4 | 4 | 3 |
| 5 | 5 | 8 | 7 |
| 6 | 6 | 8 | 7 |
| 7 | 7 | 8 | 7 |
| 8 | 8 | 8 | 7 |
| 9 | 9 | 16 | 15 |

- Tổng số lần chép khi thêm n thuốc: Khoảng O(n) phần tử được sao chép dồn tích across toàn bộ quá trình (cụ thể là tổng các lũy thừa của 2 nhỏ hơn n, tối đa < 2n phép chép; với n = 9, tổng cộng là 1 + 2 + 4 + 8 = 15 lần chép)

## 4. Tìm theo mã và Big-O

| Thao tác | Big-O | Lý do |
|---|---|---|
| append (không đổi vùng) | O(1) | Chỉ gán trực tiếp vào _data[_size] và tăng _size lên 1 |
| append (có đổi vùng) | O(n) (tệ nhất/lần đổi vùng); O(1) khấu hao | Phải tạo mảng mới kích thước gấp đôi và chép n phần tử hiện có, nhưng chỉ xảy ra sau mỗi cấp số nhân |
| find | O(n) | Tìm kiếm tuyến tính từ đầu đến cuối danh sách chưa sắp xếp, tối đa n lần so sánh |
| items | O(n) | Duyệt qua size phần tử đầu để tạo danh sách kết quả mới |
