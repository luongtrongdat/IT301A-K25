# Phân tích lỗi: lịch sử nghe nhạc

## 1. Sau bốn lệnh add_last, prev của ZM004 và của ZM002 là gì?
- Cả prev của node ZM004 lẫn prev của node ZM002 đều là None.
- Khi khởi tạo Node(value), self.prev mặc định là None, và trong nhánh else của add_last, mã hiện tại chỉ gán self.tail.next = node và self.tail = node mà không cập nhật node.prev.

## 2. Vì sao duyệt xuôi đủ bốn bài, duyệt ngược chỉ được một bài?
- to_text() duyệt xuôi từ self.head đi theo con trỏ next (ZM001 -> ZM002 -> ZM003 -> ZM004 -> None), mà self.tail.next = node đã nối đúng chiều xuôi nên duyệt đủ cả 4 bài.
- to_text_backward() duyệt ngược từ self.tail (ZM004) đi theo current.prev. Vì ZM004.prev đang là None, vòng lặp dừng ngay sau bước đầu tiên nên chỉ in ra ZM004 -> None.

## 3. Dòng lệnh cần thêm trong add_last: ở nhánh nào, trước hay sau self.tail = node, vì sao?
- Thêm dòng node.prev = self.tail ở nhánh else (khi danh sách không rỗng).
- Dòng này phải đặt trước self.tail = node, vì lúc đó self.tail vẫn đang trỏ tới node cũ đứng ngay trước node mới. Nếu đặt sau self.tail = node, self.tail đã bị ghi đè thành chính node, dẫn đến node.prev = node (tự trỏ vào chính nó) và mất liên kết tới node cũ.

## 4. Sau khi sửa add_last, dòng "Bài đứng trước bài cũ nhất" in ra gì? Vì sao?
- Dòng đó in ra <__main__.Node object at 0x...> (một đối tượng Node chứa "ZM001", không phải None).
- Khi gọi remove_first(), mã hiện tại chỉ gán self.head = self.head.next (tức self.head chuyển từ ZM001 sang ZM002), nhưng ZM002.prev vẫn đang trỏ ngược về node ZM001 cũ nên self.head.prev không phải None.

## 5. Lệnh cần thêm trong remove_first để head mới không còn liên kết về node đã bỏ
- Sau khi cập nhật self.head = self.head.next (và khi self.head is not None), cần thêm lệnh: self.head.prev = None

## 6. Lịch sử một bài: sau remove_first thì head, tail là gì? Sửa thế nào?
- Với lịch sử chỉ có 1 bài (ZM010), ban đầu self.head và self.tail cùng trỏ tới node ZM010. Khi chạy mã cũ, self.head = self.head.next khiến self.head trở thành None, nhưng self.tail vẫn trỏ tới node ZM010 đã bị xóa (<__main__.Node object at 0x...>).
- Cách sửa: khi xóa node cuối cùng còn lại (khi self.head is None), gán self.tail = None.

## 7. remove_first trên lịch sử trống: vì sao AttributeError? Kiểm tra gì, báo lỗi nào?
- Khi lịch sử trống, self.head là None, nên dòng code = self.head.value cố truy cập thuộc tính .value trên None và gây ra AttributeError: 'NoneType' object has no attribute 'value'.
- Cần kiểm tra if self.head is None: (hoặc if self.size == 0:) ở đầu remove_first và raise IndexError("lịch sử nghe đang trống").

## 8. Vì sao không báo lỗi mà kết quả vẫn sai? Phát hiện loại lỗi này bằng cách nào?
- Đây là lỗi logic / lỗi trạng thái cấu trúc dữ liệu (không vi phạm cú pháp hay ngoại lệ runtime của Python khi danh sách còn phần tử), nên chương trình vẫn chạy hết và in ra đầu ra sai nghiệp vụ.
- Cách phát hiện: viết unit test kiểm tra các bất biến (invariant) của danh sách liên kết đôi sau mỗi thao tác (duyệt cả hai chiều to_text() và to_text_backward(), kiểm tra head.prev, kiểm tra head và tail khi xóa hết hoặc danh sách rỗng) và chạy kiểm thử tự động (pytest).