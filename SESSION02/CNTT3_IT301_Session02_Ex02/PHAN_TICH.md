# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ                | Thông báo trong các bẫy        |
| :-------- | :------------------ | :------------------------ --------------| :----------------------------- |
| 1         | Không có            | Danh sách đầu sách đánh số từ 1 và Tổng | Kho sách đang trống            |
| 2         | Str                 | Đã cộng thêm sách thành công            | Lỗi: Số lượng phải là số nguyên dương, giá bán phải là số nguyên dương, mã sách không được để trống, mã sách đã có trong kho, tên sách không được để trống |
| 3         | Str                 | Đã bán                                  | Lỗi: Mã sách không có trong kho, số lượng phải là số nguyên dương, không đủ sách cuốn |
| 4         | Không có            | Top 3 sách tồn nhiều nhất               | Kho sách đang trống            |
| Menu      | Str                 | Chạy chức năng 1–4, hẹn gặp lại và thoát| Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5|

## 2. Luồng chương trình

Khởi tạo bản sao kho từ SAMPLE_BOOKS bằng make_books() và lặp while True:

+ Chọn 1 — Xem kho sách :
  - Nếu books rỗng: in Kho sách đang trống..
  - Ngược lại: duyệt in từng đầu sách kèm số thứ tự (1..n) và gọi stock_summary(books) để in dòng tổng kết.
+ Chọn 2 — Nhập sách :
  - Nhập mã sách, chuẩn hóa và tìm bằng find_book.
  - Nếu mã đã có: hiển thị tên sách cùng số tồn hiện tại, nhập số lượng thêm và gọi add_stock().
  - Nếu mã chưa có: nhập tên sách, giá bán, số lượng nhập và gọi add_book() để kiểm tra hợp lệ rồi thêm vào cuối kho.
  - Nếu dữ liệu sai: bắt ValueError và in thông báo
+ Chọn 3 — Bán sách:
  - Nhập mã sách và số lượng bán.
  - Gọi sell_book(books, code, qty_text) để kiểm tra tồn tại, số lượng nguyên dương và đủ tồn kho; trừ tồn và in số cuốn còn lại (hoặc bắt ValueError in thông báo)
+ Chọn 4 — Top 3 sách tồn nhiều nhất:
  - Nếu books rỗng: in Kho sách đang trống..
  - Ngược lại: gọi top_stock(books, 3) và in danh sách top 3 kèm số thứ tự.
+ Chọn 5 — Thoát:
  - In Đã đóng sổ kho. Hẹn gặp lại! và dùng break thoát vòng lặp.
+ Lựa chọn khác:
  - In Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. và quay lại hỏi menu.

## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

- Lý do không sắp xếp trực tiếp trên books: Dùng .sort() tại chỗ sẽ làm xáo trộn thứ tự ban đầu của các đầu sách trong kho, vi phạm yêu cầu giữ nguyên thứ tự kho sau khi xem top.
- Bộ nhớ phụ: Hàm sorted(books, ...) tạo ra một danh sách mới chứa tham chiếu tới toàn bộ n đầu sách trước khi cắt lấy k phần tử đầu ([:k]), do đó tốn thêm bộ nhớ phụ là O(n) theo số đầu sách n.

## 4. Big-O

| Chức năng              | Big-O thời gian | Lý do                                                                                       |
| :----------------------| :-------------- | :------------------------------------------------------------------------------------------ |
| 1. Xem kho sách        | O(n)            | Duyệt qua toàn bộ n đầu sách một lần để hiển thị thông tin và cộng dồn số cuốn, giá trị tồn |
| 2. Nhập sách           | O(n)            | Duyệt tối đa n đầu sách để kiểm tra mã tồn tại; thao tác append vào cuối danh sách mất O(1) |
| 3. Bán sách            | O(n)            | Duyệt tối đa n đầu sách để tìm mã trước khi kiểm tra số lượng và cập nhật tồn kho (O(1))    |
| 4. Top 3 tồn nhiều nhất| O(n \log n)     | Sắp xếp danh sách n đầu sách bằng thuật toán Timsort (sorted) rồi lấy lát cắt [:k]          |