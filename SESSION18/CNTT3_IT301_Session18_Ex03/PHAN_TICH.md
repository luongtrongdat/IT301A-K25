# Phân tích và thiết kế: lịch suất chiếu CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch theo tiêu chí | Tiêu chí (`str`: `"1"`, `"2"`, `"3"`) | Danh sách các suất theo thứ tự tiêu chí (không đổi `shows`) | `Lỗi: Tiêu chí phải là 1, 2 hoặc 3` (bẫy tiêu chí sai; lịch gốc vẫn giữ nguyên) |
| 2. Đặt vé | Mã suất (`str`, không phân biệt hoa/thường), số vé (`str` số nguyên dương) | `Đã đặt vé suất <mã>, còn <n> ghế` | `Lỗi: Không có suất <mã>`; `Lỗi: Suất <mã> đã hết vé`; `Lỗi: Số vé phải từ 1 đến <ghế trống>` |
| 3. Xem suất còn vé | Không có | Danh sách suất có `ghế trống > 0`, xếp theo tiêu chí 1 | Suất `0 ghế` (ví dụ `S04`, hoặc `S05`/`S06` sau khi đặt hết) không xuất hiện |
| 4. Thoát | `"4"` | `Tạm biệt!` và kết thúc vòng lặp | Nhập khác `1-4`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `shows = make_shows()`.
2. Lặp vô hạn: in menu chính, đọc `choice = input(...).strip()`.
3. Nếu `choice == "1"`: in menu phụ, đọc tiêu chí, gọi `sort_shows(shows, criterion)`. Bắt `ValueError` -> in `Lỗi: <thông báo>`; hợp lệ -> `show_rows(rows)`.
4. Nếu `choice == "2"`: đọc mã suất và số vé, gọi `book(shows, code, seats)`. Bắt `ValueError` -> in `Lỗi: <thông báo>`; hợp lệ -> in `Đã đặt vé suất <mã>, còn <n> ghế`.
5. Nếu `choice == "3"`: gọi `still_open(shows)` và `show_rows(rows)`.
6. Nếu `choice == "4"`: in `Tạm biệt!` và `break`.
7. Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Khóa tuple của ba tiêu chí, chạy tay tiêu chí 2

Python so sánh hai tuple theo từng phần tử từ trái sang phải (so sánh từ điển): gặp cặp phần tử khác nhau thì quyết định thứ tự ngay, chỉ khi bằng nhau mới xét tiếp phần tử kế tiếp.

- **Tiêu chí 1**: `(s[2], s[3])` — `(giờ, phòng)` tăng dần.
- **Tiêu chí 2**: `(-s[4], s[2], s[3])` — `(-ghế_trống, giờ, phòng)` để ghế trống giảm dần, cùng ghế thì giờ tăng, cùng giờ thì phòng tăng.
- **Tiêu chí 3**: `(s[1], s[2])` — `(tên_phim, giờ)` tăng dần.

**Chạy tay tiêu chí 2 trên 6 suất mẫu:**

| Mã | Phim | Giờ | Phòng | Ghế trống | Khóa `(-s[4], s[2], s[3])` |
|---|---|---|---|---|---|
| `S02` | Doraemon | 09:15 | 1 | 120 | `(-120, "09:15", 1)` |
| `S05` | Doraemon | 14:00 | 2 | 80 | `(-80, "14:00", 2)` |
| `S03` | Lật Mặt 8 | 09:15 | 2 | 42 | `(-42, "09:15", 2)` |
| `S06` | Mai | 19:30 | 1 | 42 | `(-42, "19:30", 1)` |
| `S01` | Lật Mặt 8 | 19:30 | 3 | 42 | `(-42, "19:30", 3)` |
| `S04` | Mai | 21:50 | 1 | 0 | `(0, "21:50", 1)` |

Thứ tự kết quả: `S02 -> S05 -> S03 -> S06 -> S01 -> S04`.

## 4. Vì sao reverse=True sai

Nếu dùng khóa `(s[4], s[2], s[3])` với `reverse=True`, Python đảo ngược toàn bộ thứ tự so sánh tuple — không chỉ `ghế trống` mà cả `giờ` và `phòng`. Ở nhóm cùng `42` ghế (`S01`, `S03`, `S06`), kết quả sai sẽ là:
`S01 (19:30, P3) -> S06 (19:30, P1) -> S03 (09:15, P2)` (giờ muộn lên trước giờ sớm, phòng lớn lên trước phòng nhỏ).

## 5. Big-O, sorted và list.sort()

- **Độ phức tạp của `sort_shows`**: `O(n log n)` thời gian (Timsort trên `n` phần tử, tính khóa `O(1)` mỗi phần tử) và `O(n)` bộ nhớ phụ cho danh sách mới cùng mảng khóa tạm. Với `n = 20.000`, thao tác hoàn tất rất nhanh (dưới 2 giây).
- **`sorted(iterable, key=...)` trả về `list` mới**: không sửa danh sách gốc, nhận mọi iterable, phù hợp với yêu cầu giữ nguyên lịch gốc.
- **`list.sort()` sắp xếp tại chỗ và trả về `None`**: quy ước của Python để nhấn mạnh đối tượng đã bị biến đổi trực tiếp, tránh nhầm lẫn như thể nó trả về bản sao mới.