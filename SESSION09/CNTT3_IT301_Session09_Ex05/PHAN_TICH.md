# Phân tích lỗi: chồng phiếu xuất kho cài bằng chuỗi nút

## 1. Chuỗi nút sau ba lần push; head sau lần pop đầu
Sau khi push lần lượt "PX01", "PX02", "PX03" vào đầu danh sách, chuỗi nút có dạng:
- Sau lần pop() đầu tiên của mã hiện tại: head vẫn trỏ tới nút ["PX03"] vì pop() chỉ đọc self.head.value và trả về ngay, không gán lại self.head sang nút kế tiếp và cũng không giảm self._size
- Vì sao lần pop() tiếp theo vẫn ra "PX03": Do con trỏ self.head không dịch chuyển, các lời gọi pop() hoặc peek() tiếp theo vẫn đọc đúng self.head.value của nút "PX03", trong khi _size giữ nguyên giá trị 3
## 2. Sửa pop; thứ tự các dòng
Trong pop(), sau khi kiểm tra rỗng (if self.head is None: raise IndexError("ngăn xếp rỗng")), cần thêm các dòng sau:
```Sửa pop: 
value = self.head.value
self.head = self.head.next
self._size -= 1
return value
```
- Thứ tự các dòng: Đọc và giữ value = self.head.value trước, chuyển self.head = self.head.next, giảm self._size -= 1, rồi mới return value
## 3. Nút PX03 cũ sau khi sửa
- Còn được tham chiếu từ đâu không: Không còn tham chiếu từ SlipStack
- Python làm gì với nó: Khi số đếm tham chiếu của nút ["PX03"] cũ về 0
## 4. peek trả None
- Vì sao trả None là sai đặc tả: Đặc tả yêu cầu khi ngăn xếp rỗng thì peek() phải ném IndexError("ngăn xếp rỗng") giống pop(), không trả về giá trị thường
- Tình huống None gây lỗi ở màn hình quầy: Nếu màn hình quầy in thẳng giá trị của peek() hoặc kiểm tra khác None để xác định có phiếu cần xử lý hay không, việc trả None sẽ làm màn hình hiện "Phiếu tiếp theo: None" hoặc hiểu nhầm có phiếu rỗng/lạ thay vì báo trạng thái ngăn xếp rỗng
## 5. Big-O; vì sao cần _size
- Độ phức tạp của SlipStack:
  - push(slip): O(1)
  - pop(): O(1)
  - peek(): O(1)
  - size(): O(1)
- Vì sao cần _size thay vì đếm nút: Nếu không duy trì _size, mỗi lần gọi size() phải duyệt từ head đến cuối chuỗi nút nên tốn O(n) với n phiếu. Lưu _size giúp lấy số lượng phiếu ngay trong O(1) dù chồng phiếu lớn
## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
