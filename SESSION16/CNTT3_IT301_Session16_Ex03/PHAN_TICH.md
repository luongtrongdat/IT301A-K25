# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output


| Chức năng        | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ               | Thông báo trong các bẫy                                                                                                                                                                                                                                                                                                          |
| ------------------ | ----------------------- | ------------------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Xem suất chiếu   | Lựa chọn menu phụ    | Danh sách suất theo định dạng         | Menu phụ khác                                                                                                                                                                                                                                                                                                                      |
| Thêm suất chiếu | str                     | Đã thêm suất                           | Mã trống/trùng: Lỗi: Mã suất trống hoặc đã có, Tên phim trống: Lỗi: Tên phim không được để trống, Giờ sai (07:59, 24:00, 9:15, 09:60, 09-15, chữ): Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59, Ghế không phải số nguyên 0–200: Lỗi: Số ghế phải là số nguyên từ 0 đến 200 |
| Đặt vé          | str                     | Đặt vé thành công                     | Mã không tồn tại: Lỗi: Không có suất, Số vé không phải 1–10: Lỗi: Số vé phải từ 1 đến 10, Đặt quá số ghế còn lại: Lỗi: Suất chỉ còn n ghế                                                                                                                                                            |
| Thoát             | str                     | Tạm biệt! và kết thúc chương trình | Nhập khác "1"–"4": Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.                                                                                                                                                                                                                                                 |

## 2. Luồng chương trình (cả menu phụ)
1. Khởi tạo shows = make_shows().
2. Bắt đầu vòng lặp while True:
   - In menu chính (show_menu()).
   - Đọc choice.
   - Nếu choice == "1":
     - In menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống), đọc sub_choice.
     - Nếu sub_choice == "1": gọi sort_shows(shows, "gio"), in từng suất và số lượt.
     - Nếu sub_choice == "2": gọi sort_shows(shows, "ghe"), in từng suất và số lượt.
     - Ngược lại: in thông báo menu phụ không hợp lệ.
   - Nếu choice == "2": nhập mã, tên phim, giờ, số ghế → gọi add_show() trong try...except ValueError.
   - Nếu choice == "3": nhập mã, số vé → gọi book() trong try...except ValueError.
   - Nếu choice == "4": in Tạm biệt!, break.
   - Ngược lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4..

## 3. Hàm so sánh cho hai cách xếp
Định nghĩa comes_before(a, b, mode) trả về True nếu suất a phải đứng trước suất b:
- Theo giờ (mode == "gio"):
  - Nếu a[2] != b[2] (giờ khác nhau): a[2] < b[2] (giờ sớm hơn đứng trước; do định dạng HH:MM đủ 2 chữ số nên so sánh chuỗi tương đương so sánh thời gian).
  - Nếu a[2] == b[2] (cùng giờ): a[0].upper() < b[0].upper() (mã tăng dần).
- Theo ghế trống (mode == "ghe"):
  - Nếu a[3] != b[3] (số ghế khác nhau): a[3] > b[3] (nhiều ghế hơn đứng trước).
  - Nếu a[3] == b[3] (cùng ghế): a[0].upper() < b[0].upper() (mã tăng dần).
## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay
