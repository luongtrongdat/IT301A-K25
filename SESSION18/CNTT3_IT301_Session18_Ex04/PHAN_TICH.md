# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không có | `<stt>. <tên>: <n> bưu phẩm` | Bưu cục rỗng vẫn in `0 bưu phẩm`; không sửa dữ liệu |
| 2. Nhận bưu phẩm | Bưu cục (`str`), mã (`str`), giờ (`str`) | `Đã nhận <mã> tại bưu cục <tên>` | Theo thứ tự: `Lỗi: Bưu cục phải từ 1 đến <k>`; `Lỗi: Mã bưu phẩm phải có dạng VP và 4 chữ số`; `Lỗi: Mã bưu phẩm đã có: <mã>`; `Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; `Lỗi: Giờ nhận không được sớm hơn bưu phẩm cuối của bưu cục (<giờ>)` |
| 3. Xem bảng kê chung | Không có | Danh sách đã trộn + `Tổng <n> bưu phẩm, <c> phép so sánh` | Không bưu cục hoặc toàn rỗng: rỗng, `0 phép so sánh`; 1 bưu cục: list mới |
| 4. Xem bưu phẩm trong khung giờ | Giờ đầu (`str`), giờ cuối (`str`) | Danh sách trong `[start, end]` | `Lỗi: Giờ phải có dạng HH:MM từ 06:00 đến 21:00`; `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc`; `Không có bưu phẩm trong khung giờ này` |
| 5. Thoát | `"5"` | `Tạm biệt!` | Nhập khác `1-5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `offices = make_offices()`.
2. Lặp vô hạn: in menu chính, đọc `choice = input(...).strip()`.
3. `1`: liệt kê từng bưu cục và số lượng bưu phẩm.
4. `2`: nhập bưu cục, mã, giờ; gọi `add_parcel`. Lỗi `ValueError` -> in `Lỗi: <thông báo>`; thành công -> in `Đã nhận <mã> tại bưu cục <tên>`.
5. `3`: gọi `merge_all(offices)`, in các dòng bằng `show_rows` và dòng tổng kết.
6. `4`: nhập giờ đầu/cuối, gọi `in_window`. Lỗi `ValueError` -> in `Lỗi: <thông báo>`; rỗng -> in thông báo không có; ngược lại -> `show_rows`.
7. `5`: in `Tạm biệt!` và thoát. Khác -> in thông báo lựa chọn không hợp lệ.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

- **Giải thuật `merge_all`**:
  1. `result = []`, `total = 0`, `has_merged = False`.
  2. Duyệt từng `(_, parcels)` trong `offices`: bỏ qua nếu rỗng; nếu `!has_merged` thì chép `list(parcels)` và đặt `has_merged = True`; ngược lại gọi `result, cmp = merge_two(result, parcels)` và cộng `total += cmp`.
  3. Trả `(result, total)`.
- **Lưu đồ (dạng văn bản)**:
  `[Start] -> [result=[], total=0] -> (còn bưu cục?) --Có--> (rỗng?) --Không--> (lần đầu? --Có--> chép list; --Không--> merge_two & cộng cmp) -> (còn bưu cục?)`
  `(còn bưu cục?) --Không--> [Trả result, total] -> [End]`
- **Chạy tay trên dữ liệu mẫu**:
  - Sau bưu cục 1 (Cầu Giấy, 3): `[VP1001, VP1004, VP1007]`, `0` phép so sánh.
  - Sau bưu cục 2 (Hà Đông, 2): `[VP1001, VP1002, VP1004, VP1005, VP1007]`, `4` phép so sánh.
  - Sau bưu cục 3 (Long Biên, 3): `[VP1003, VP1001, VP1002, VP1004, VP1006, VP1005, VP1007, VP1008]`, tổng `11` phép so sánh.

## 4. Quy định cùng giờ

Trộn tuần tự từ trái sang phải giữ đúng thứ tự bưu cục trong `offices`. Trong `merge_two(left, right)`, điều kiện `left[i][0] <= right[j][0]` ưu tiên phần tử của `left` khi bằng giờ, nên bưu phẩm thuộc bưu cục đứng trước luôn xuất hiện trước.

## 5. Chi phí khi có k bưu cục

- Với `k` bưu cục, mỗi bưu cục `m` bưu phẩm, trộn lần lượt có tổng kích thước các lần trộn là `m + 2m + 3m + ... + (k-1)m = k(k-1)m/2` (cỡ `k^2 * m / 2`), thời gian `O(k^2 * m)`.
- **Cách trộn ít tốn hơn**: trộn theo cặp chia đôi (tournament / divide-and-conquer merge) hoặc dùng min-heap `k` phần tử đầu, giảm chi phí xuống `O(k * m * log k)`.