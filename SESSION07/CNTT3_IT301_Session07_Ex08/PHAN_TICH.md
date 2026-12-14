# Phân tích lỗi: nút "Bài trước" và "Bài tiếp theo"

## 1. current ở đâu sau play_first() và next_song()? prev_song() hiện tại dời theo liên kết nào?
- Sau play_first(), self.current trỏ tới node bài đầu (ZM001)
- Sau next_song() lần đầu, self.current chuyển sang node kế tiếp (ZM002)
- Trong mã hiện tại, prev_song() đang viết self.current = self.current.next, tức là dời theo liên kết next (sang bài sau) thay vì prev (về bài trước), nên từ ZM002 nó lại nhảy tới ZM003

## 2. Dòng lệnh cần sửa trong prev_song
- Sửa self.current = self.current.next thành self.current = self.current.prev (sau khi đã kiểm tra self.current is None và self.current.prev is None)

## 3. Lần bấm "Bài trước" thứ hai: current thành gì? Vì sao AttributeError?
- Ở lần bấm "Bài trước" thứ hai (khi đang ở ZM003 do lỗi ở bước trước), self.current.next là None, nên sau lệnh gán self.current = self.current.next, self.current trở thành None
- Dòng return "Đang phát: " + self.current.value báo AttributeError: 'NoneType' object has no attribute 'value' vì None không có thuộc tính .value

## 4. Vì sao phải kiểm tra biên trước khi dời current?
- Sau lỗi đó, trình phát mất dấu bài đang phát vì self.current đã bị ghi đè thành None
- Phải kiểm tra biên trước khi gán lại self.current để nếu không thể tiến/lùi được nữa thì self.current vẫn giữ nguyên node hiện tại và trả về thông báo biên tương ứng, tránh làm self.current thành None hoặc mất mốc bài đang nghe

## 5. Điều kiện "đang ở bài cuối", "đang ở bài đầu" chỉ dùng current
- Đang ở bài cuối (chỉ dùng current): self.current.next is None
- Đang ở bài đầu (chỉ dùng current): self.current.prev is None

## 6. Trình phát mới mở: current là gì? next_song() báo lỗi gì?
- Khi trình phát mới mở, self.current là None
- next_song() của mã hiện tại báo AttributeError: 'NoneType' object has no attribute 'next' ngay ở dòng self.current = self.current.next

## 7. play_first() khi danh sách chưa có bài: hiện tại làm gì, sửa thế nào?
- Khi danh sách chưa có bài (self.head là None), play_first() hiện tại gán self.current = None rồi chạy "Đang phát: " + self.current.value, gây ra AttributeError: 'NoneType' object has no attribute 'value'
- Cần kiểm tra if self.head is None: ở đầu play_first(): nếu rỗng thì trả về "Danh sách phát đang trống."; nếu không rỗng thì gán self.current = self.head và trả về "Đang phát: " + self.current.value

## 8. Số bước mỗi lần bấm nút; nếu là danh sách liên kết đơn thì nút "Bài trước" tốn bao nhiêu?
- Với danh sách liên kết đôi và con trỏ current, mỗi lần bấm next_song() hoặc prev_song() chỉ tốn O(1) (1 bước đi theo con trỏ next hoặc prev), bất kể danh sách có 3 bài hay 3.000 bài
- Nếu dùng danh sách liên kết đơn (chỉ có con trỏ next, không có prev), muốn tìm bài đứng trước current thì phải duyệt từ head đi tới node ngay trước current, tốn O(n) bước (tối đa khoảng n bước với n là số bài)

## Bảng trạng thái (nên điền)

| Thao tác | current trước | current sau | Thông báo trả về |
|---|---|---|---|
| play_first() | None | ZM001 | Đang phát: ZM001 |
| next_song() | ZM001 | ZM002 | Đang phát: ZM002 |
| prev_song() | ZM002 | ZM001 | Đang phát: ZM001 |
| prev_song() | ZM001 | ZM001 | Đã ở bài đầu, không thể lùi |
| next_song() ở ZM003 | ZM003 | ZM003 | Đã ở bài cuối, không thể chuyển tiếp |