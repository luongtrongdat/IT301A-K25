# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng          | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                       | Thông báo trong các bẫy              |
|--------------------|---------------------|------------------------------------------------|--------------------------------------|
| Xem lịch sử và điểm| Không có            | Hiện thị danh sách hóa đơn, tổng tiền, hạng thẻ| Bẫy 1 — Lịch sử rỗng, một hóa đơn    |
| Thêm hóa đơn       | Str                 | Đã thêm hóa đơn thành công                     | Bẫy 3 — Số tiền, ngưỡng sai          |
| Đếm hóa đơn lớn    | Str                 | Có hóa đơn từ ngưỡng trở lên                   | Bẫy 3 — Số tiền, ngưỡng sai          |
| Hóa đơn lớn nhất   | Không có            | Hóa đơn lớn nhất:                              | Bẫy 1 — Lịch sử rỗng, một hóa đơn    |
| Thoát              | Str                 | Cảm ơn quý khách. Hẹn gặp lại!                 | Bẫy 4 — Menu sai                     |

## 2. Luồng chương trình
1. Khởi tạo danh sách hóa đơn ban đầu từ make_bills()
2. Chạy vòng lặp và chọn chức năng:
    - Chọn 1: Nếu danh sách rỗng thì in thông báo rỗng
        + Ngược lại duyệt in từng hóa đơn kèm STT, tính tổng điểm và hạng
    - Chọn 2: Nhập số tiền 
        + Hợp lệ thì in hóa đơn vừa thêm và điểm mới
        + Lỗi thì in thông báo lỗi
    - Chọn 3: Nhập chuỗi ngưỡng
        + Sai định lượng thì thông báo lỗi
        + Đúng thì in ra số lượng
    - Chọn 4: Trả về None thì báo rỗng
        + Ngược lại in hóa đơn lớn nhất
    - Chọn 5: In lời chào tạm biệt và dùng break để thoát vòng lặp, kết thúc chương trình
    - Khác: In thông báo lựa chọn không hợp lệ và lặp lại vòng lặp
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | | | |
| count_big | | | |
| largest | | | |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):

## 4. Hội viên có 5.000 hóa đơn
