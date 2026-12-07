# Phân tích và thiết kế: đơn giao trong ngày GHTK

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Không có | Danh sách đơn đánh số từ 1 và dòng Tổng đơn, thu hộ | Danh sách đơn đang trống |
| 2 | str | Đã thêm đơn thành công | Lỗi: Mã đơn không được để trống Lỗi: Mã đơn <MÃ> đã tồn tại Lỗi: Người nhận không được để trống Lỗi: Quận không được để trống Lỗi: Tiền thu hộ phải là số nguyên không âm |
| 3 | str | Tìm thấy đơn | Không tìm thấy đơn |
| 4 | str | Đếm đơn theo quận| Tên quận không tồn tại |
| Menu | str | Chạy chức năng 1–4 và thoát | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5 |

## 2. Luồng chương trình
Khởi tạo bản sao danh sách đơn từ SAMPLE_ORDERS và lặp menu (while True) cho đến khi chọn 5:
Chọn 1: Hiển thị danh sách đơn và tổng tiền thu hộ

Chọn 2: Nhập thông tin đơn hàng mới:
    - Mã đơn hàng (Kiểm tra không được để trống và đã tồn tại hay chưa)
    - Tên người nhận (Kiểm tra không được để trống)
    - Quận (Kiểm tra không được để trống)
    - Tiền thu hộ (Kiểm tra phải là số nguyên không âm)
Nếu hợp lệ thì thêm đơn vào cuối danh sách, ngược lại in thông báo lỗi

Chọn 3: Tra cứu đơn theo mã:
    - Nhập mã đơn cần tìm và chuẩn hóa (bỏ khoảng trắng thừa hai đầu, chuyển chữ in hoa)
    - Duyệt tìm kiếm tuần tự từ đầu đến cuối danh sách, đếm số lần so sánh mã
    - Nếu tìm thấy: in thông tin chi tiết đơn hàng và số mã đã so sánh
    - Nếu không tìm thấy: in thông báo không tìm thấy đơn kèm tổng số mã đã so sánh

Chọn 4: Đếm đơn theo quận:
    - Nhập tên quận và kiểm tra không được để trống (nếu rỗng hoặc toàn dấu cách thì báo lỗi)
    - Chuẩn hóa tên quận (bỏ khoảng trắng thừa, không phân biệt hoa thường)
    - Duyệt toàn bộ danh sách để đếm các đơn trùng tên quận và in ra tổng số đơn tìm được

Chọn 5: Thoát chương trình:
    - In thông báo lưu ca làm việc và lời chào tạm biệt
    - Dùng lệnh break để dừng vòng lặp và kết thúc chương trình
## 3. Số lần so sánh của tra cứu

| Trường hợp | 5 đơn mẫu | n đơn |
|---|---|---|
| Mã ở đầu | 1 | 1 |
| Mã ở cuối | 5 | n |
| Mã không có | 5 | n |

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem danh sách & tổng thu hộ | O(n) | Phải duyệt qua toàn bộ n đơn để in thông tin và cộng dồn tiền thu hộ |
| 2. Thêm đơn mới | O(n) | Phải duyệt tối đa n đơn hiện có để kiểm tra trùng mã trước khi thêm vào cuối (O(1)) |
| 3. Tra cứu đơn theo mã | O(n) | Tìm kiếm tuyến tính từ đầu đến cuối danh sách; trường hợp xấu nhất mất n lần so sánh |
| 4. Đếm đơn theo quận | O(n) | Phải duyệt qua tất cả n đơn để kiểm tra và đếm các đơn trùng tên quận |