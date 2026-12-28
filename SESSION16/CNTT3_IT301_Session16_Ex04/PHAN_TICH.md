# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem thứ tự lên máy bay | Không có | Danh sách . Không đổi danh sách gốc. | Danh sách rỗng: Không còn khách chờ |
| Check-in hành khách | str | Đã check-in | - Mã sai: Lỗi: Mã vé phải có dạng VJ và 4 chữ số, Trùng mã: Lỗi: Hành khách đã check-in, Nhóm sai: Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường, Ghế sai: Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F, Trùng ghế: Lỗi: Ghế đã có người |
| Mời khách lên máy bay | str | Mời lên máy bay | k không hợp lệ / vượt quá số chờ: Lỗi: Số khách phải từ 1 đến <n> |
| Thoát | str | Còn n khách chờ. Tạm biệt! | Menu sai: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

## 2. Luồng chương trình
1. Khởi tạo passengers = make_passengers().
2. Vòng lặp while True:
   - In menu chính, đọc choice.
   - "1": gọi boarding_order(passengers) trên bản chép, in danh sách đánh số từ 1 (hoặc Không còn khách chờ).
   - "2": nhập mã vé, nhóm, ghế → gọi check_in() trong try...except ValueError.
   - "3": nhập số khách → gọi board() trong try...except ValueError.
   - "4": in Còn <n> khách chờ. Tạm biệt!, thoát vòng lặp.
   - Khác: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4..
## 3. Khóa so sánh ba tiêu chí
Dùng tuple khóa (group_rank(group), -row, letter):
- group_rank: 0 (Hỗ trợ đặc biệt), 1 (SkyBoss), 2 (Thường) — tăng dần.
- -row: đảo dấu hàng ghế (1..40) để khi so sánh tăng dần, hàng lớn (cuối máy bay, ví dụ 31) đứng trước hàng nhỏ (12).
- letter: "A".."F" — tăng dần (31A trước 31F).
## 4. Insertion sort: giải thuật, lưu đồ, chạy tay
