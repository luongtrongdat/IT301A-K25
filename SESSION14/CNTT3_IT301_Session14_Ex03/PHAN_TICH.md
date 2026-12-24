# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Tạo đơn | str | Đã tạo đơn | Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0; Lỗi: Dòng thuốc sai dạng; Lỗi: Thuốc lặp trong đơn |
| Tra danh sách đơn | str | Các đơn: DT0001, DT0003 | Lỗi: Khách chưa có đơn |
| Tra thuốc mua nhiều nhất | str | Mua nhiều nhất: VITC (4) | Lỗi: Khách chưa có đơn |
| Hủy đơn | str | Đã hủy đơn của khách. | Lỗi: Không có đơn |
| Menu chính / phụ | str | In menu / thoát Đang lưu N đơn. Tạm biệt! | Lựa chọn không hợp lệ. (menu phụ); Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. (menu chính) |

## 2. Luồng chương trình
1. Khởi tạo sổ đơn mẫu book = make_book() (DT0001–DT0003, next = 4).
2. Lặp show_menu() và đọc choice:
   - 1: Đọc SĐT và dòng thuốc -> gọi add_order (validate trước khi tăng next) -> in mã đơn hoặc Lỗi: ....
   - 2: Đọc SĐT, chọn 1/2 -> gọi orders_of hoặc top_medicine -> in kết quả hoặc Lỗi: ....
   - 3: Đọc mã đơn -> gọi cancel_order -> cập nhật orders và by_phone -> in SĐT hoặc Lỗi: ....
   - 4: In số đơn còn lại và thoát vòng lặp.
   - Khác: In thông báo lựa chọn không hợp lệ.

## 3. Hai dict sau từng thao tác

| Thao tác | orders | by_phone |
|---|---|---|
| Khởi tạo make_book() | DT0001, DT0002, DT0003 (next=4) | 0912345678: [DT0001, DT0003], 0987654321: [DT0002] |
| Tạo DT0004 cho 0987654321 | Thêm DT0004 (next=5) | 0987654321: [DT0002, DT0004] |
| Đơn lỗi (PARA x99 / lặp thuốc) | Không đổi (next giữ nguyên) | Không đổi |
| Hủy DT0003 | Xóa DT0003 | 0912345678: [DT0001] |
| Hủy DT0001 | Xóa DT0001 | Xóa key 0912345678 |


## 4. Thời điểm tạo mã đơn; Big-O tra theo khách
- Vì sao tạo mã đơn sau khi kiểm tra xong dữ liệu: Nếu tăng book["next"] trước khi validate SĐT/dòng thuốc/thuốc lặp, các đơn lỗi sẽ làm mã đơn bị nhảy cóc (vi phạm tính liên tục ở Bẫy 3).
- Big-O tra theo khách: Dùng by_phone (dict của list) cho thời gian O(1) để lấy danh sách mã đơn của khách (thay vì duyệt toàn bộ N đơn của chuỗi nhà thuốc là O(N)).