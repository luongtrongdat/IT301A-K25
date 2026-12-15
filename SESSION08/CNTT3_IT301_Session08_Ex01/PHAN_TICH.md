# Phân tích và thiết kế: hàng chờ Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem hàng chờ | STR | <chuỗi to_text()> và Đang chờ khách | Hàng rỗng: None và Đang chờ: 0 khách |
| 2. Lấy số | STR | Đã cấp số | Vẫn cấp số mới (issued + 1) ngay cả khi hàng rỗng hoặc vừa có người bỏ về |
| 3. Gọi khách tiếp theo | STR | Mời khách số n đến quầy. | Hàng trống: Không còn khách trong hàng chờ. (bắt IndexError từ remove_first) |
| 4. Tra vị trí | STR |  đang ở vị trí <k>, còn <k-1> khách phía trước. | Sai dạng: Lỗi: Số thứ tự phải có dạng VP và 3 chữ số; Không có trong hàng: Lỗi: Không có số <VPxxx> trong hàng chờ |
| 5. Khách bỏ về | STR | Khách số đã rời hàng chờ. | Sai dạng: Lỗi: Số thứ tự phải có dạng VP và 3 chữ số; Không có trong hàng: Lỗi: Không có số trong hàng chờ |
| 6. Thoát | STR | Bưu cục đóng cửa. Hẹn gặp lại! | Lựa chọn khác 1-6: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6. |

## 2. Luồng chương trình

1. Khởi tạo line = make_line() (đã có VP001 -> VP002 -> VP003 -> VP004 -> None, issued = 4).
2. Vào vòng lặp while True:
   - Gọi show_menu() và đọc choice = input("Chọn chức năng (1-6): ").strip().
   - Nếu choice == "1": in line.to_text() và Đang chờ: {line.count()} khách.
   - Nếu choice == "2": tính ahead = line.count(), gọi ticket = take_ticket(line), in Đã cấp số {ticket}. Phía trước có {ahead} khách..
   - Nếu choice == "3": gọi call_next(line) trong khối try...except IndexError; nếu có khách thì in Mời khách số {ticket} đến quầy., nếu rỗng thì in Không còn khách trong hàng chờ..
   - Nếu choice == "4": nhập raw = input("Số thứ tự: "), gọi pos = position(line, raw) trong khối try...except ValueError; in vị trí và số khách phía trước hoặc in Lỗi: <err>.
   - Nếu choice == "5": nhập raw = input("Số thứ tự: "), gọi code = leave(line, raw) trong khối try...except ValueError; in Khách số {code} đã rời hàng chờ. hoặc in Lỗi: <err>.
   - Nếu choice == "6": in Bưu cục đóng cửa. Hẹn gặp lại! và break.
   - Ngược lại: in Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6..

## 3. Sơ đồ head, tail sau từng thao tác

- Khởi tạo (make_line()):
  head -> [VP001] -> [VP002] -> [VP003] -> [VP004] -> None (tail trỏ [VP004], issued = 4)
- Gọi khách (call_next -> lấy VP001):
  head -> [VP002] -> [VP003] -> [VP004] -> None (tail trỏ [VP004], issued = 4)
- Lấy số (take_ticket -> cấp VP005):
  head -> [VP002] -> [VP003] -> [VP004] -> [VP005] -> None (tail trỏ [VP005], issued = 5)
- Khách cuối bỏ về (leave("VP005")):
  head -> [VP002] -> [VP003] -> [VP004] -> None (tail lùi về [VP004], issued = 5)
- Lấy số sau khi khách cuối bỏ về (take_ticket -> cấp VP006):
  head -> [VP002] -> [VP003] -> [VP004] -> [VP006] -> None (tail trỏ [VP006], issued = 6)
- Gọi hết khách (VP002, VP003, VP004, VP006):
  head = None, tail = None (issued = 6)
- Lấy số khi hàng đang rỗng (take_ticket -> cấp VP007):
  head -> [VP007] -> None (head và tail cùng trỏ [VP007], issued = 7)

## 4. Trường hợp biên

| Phương thức | Trường hợp | Trước | Sau / kết quả |
|---|---|---|---|
| remove_first | Rỗng | head = None, tail = None | Báo IndexError("danh sách rỗng, không có phần tử để lấy"); giữ head = None, tail = None |
| remove_first | Một node | head = tail = [A] | Trả về "A", head = None, tail = None |
| remove_first | Nhiều node | head = [A] -> [B], tail = [B] | Trả về "A", head = [B], tail = [B] |
| remove | Rỗng | head = None, tail = None | Trả về False, giữ nguyên danh sách rỗng |
| remove | Không có | head = [A] -> [B], tail = [B] | Tìm "X" trả về False, cấu trúc không đổi |
| remove | Một node (trúng) | head = tail = [A] | Xóa "A", trả về True, head = None, tail = None |
| remove | Trúng head | head = [A] -> [B], tail = [B] | Xóa "A", trả về True, head = [B], tail = [B] |
| remove | Trúng tail | head = [A] -> [B] -> [C], tail = [C] | Xóa "C", trả về True, tail lùi về [B] ([B].next = None) |

## 5. Big-O

| Phương thức | Big-O | Lý do |
|---|---|---|
| add_last | O(1) | Truy cập trực tiếp self.tail để nối node mới và cập nhật self.tail |
| remove_first | O(1) | Truy cập trực tiếp self.head, dịch self.head sang node kế tiếp (và cập nhật self.tail = None nếu rỗng) |
| count | O(n) | Phải duyệt tuần tự từ head đến hết danh sách (n node) |
| find | O(n) | Trường hợp xấu nhất duyệt hết n node từ head để tìm giá trị |
| remove | O(n) | Phải duyệt từ head để tìm node cần xóa và giữ con trỏ prev để cập nhật liên kết / tail |