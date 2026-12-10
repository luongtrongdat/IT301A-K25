# Phân tích lỗi: hàng chờ đặt xe tại sân bay

## 1. Chạy tay kịch bản với mã hiện tại

| Thao tác | Nội dung hàng sau thao tác | Kết quả trả về |
|---|---|---|
| join YC01 | ["YC01"] | None |
| join YC02 | ["YC01", "YC02"] | None |
| join YC03 | ["YC01", "YC02", "YC03"] | None |
| join YC04 | ["YC01", "YC02", "YC03", "YC04"] | None

Thao tác làm sai thứ tự: serve() đang gọi self._items.pop(), lấy phần tử ở cuối danh sách (LIFO — người đặt sau cùng được phục vụ trước) thay vì lấy phần tử ở đầu danh sách (FIFO — người đặt trước được phục vụ trước)

## 2. serve đúng; Big-O; hàng 300 và 200.000 người
- Sửa: trả None nếu rỗng, ngược lại trả self._items.pop(0)
- pop(0) trên list có độ phức tạp O(n) do phải dồn n - 1 phần tử sang trái
- Hàng 300 người: mỗi lần serve() dồn tối đa ~299 phần tử, chạy nhanh lẻ tẻ nhưng tốn O(m \cdot n) nếu lặp m lần
- Hàng 200.000 người: mỗi lần pop(0) dồn tới ~200.000 phần tử, phục vụ nhiều lượt sẽ tốn O(n^2) và dễ nghẽn xử lý
## 3. position: vì sao nhỏ hơn một; mã không có
- index(code) đếm từ 0 còn số thứ tự đếm từ 1 nên nhỏ hơn 1 đơn vị (cần + 1)
- Không có mã sẽ báo ValueError, cần kiểm tra code not in self._items để trả None
## 4. cancel
- remove(code) báo ValueError khi không có mã (chưa vào, đã hủy, hoặc đã phục vụ)
- Kiểm tra if code not in self._items: return False trước khi remove(code)
## 5. Số phần tử phải xét trong trường hợp xấu nhất
- position(code): tối đa n phần tử (mã ở cuối hoặc không có)
- cancel(code): tối đa n phần tử khi tìm (cộng thêm tối đa n - 1 phần tử khi dồn nếu xóa đầu)
## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
