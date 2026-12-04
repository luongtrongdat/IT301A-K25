# Phân tích lỗi: báo cáo khách hàng chi tiêu cao

## 1. Mức trung bình tính bằng / và bằng //; hai lỗi làm KH03 bị chọn
- Với gian hàng 4 khách (1000000, 2000000, 1500000, 1500001 — tổng: 6000001):
  - Dùng phép chia /: 6000001 / 4 = 1500000,25
  - Dùng phép chia lấy nguyên //: 6000001 // 4 = 1500000
- Vì sao KH03 bị chọn:
  KH03 chi 1500000, nhỏ hơn mức trung bình thực tế 1500000,25, nhưng do // làm tròn xuống thành 1500000 và điều kiện lọc dùng >= thay vì >, nên 1500000 >= 1500000 là đúng và KH03 bị đưa vào danh sách nhận mã
- Hai lỗi cùng gây ra kết quả này:
  - Dùng phép chia nguyên // thay vì / (làm mất phần lẻ của trung bình)
  - Dùng toán tử so sánh >= thay vì > (làm khách chi đúng bằng mức trung bình cũng được chọn, và khi kết hợp với // thì cả khách chi thấp hơn trung bình thực một chút như KH03 cũng lọt vào)
## 2. Số lần cộng của mã hiện tại

f(n) = n * n = n^2 ; Big-O: O(n^2)

## 3. Hai vòng lặp nối tiếp

| Vòng | Việc làm | Số lần cộng |
|---|---|---|
| 1 | Duyệt qua danh sách khách hàng để cộng dồn spent vào total | n |
| 2 | Duyệt qua danh sách khách hàng để so sánh c["spent"] > average và thêm mã đạt điều kiện vào result | 0 |

Big-O sau khi sửa: O(n)

## 4. Gian hàng chưa có khách
- Lỗi gặp phải nếu không xử lý riêng: Khi customers rỗng (len(customers) == 0), biểu thức tính trung bình (total / len(customers)) sẽ gây lỗi ZeroDivisionError: division by zero.
- Cách xử lý: Kiểm tra điều kiện biên ngay đầu hàm: if not customers: return [], 0.

## 5. Tỉ lệ tăng khi n tăng 10 lần

| | 100 khách | 1.000 khách | Tăng |
|---|---|---|---|
| Mã cũ | 10000 | 1000000 | 100 lần |
| Mã mới | 100 | 1000 | 10 lần |

## 6. Ước lượng với 200.000 khách
- Mã cũ (n^2): 200000^2 = 40000000000 lần cộng
- Mã mới (n): 200000 lần cộng
- Giải thích vì sao báo cáo chạy cả đêm: Với 200000 khách, vòng lặp lồng nhau thực hiện tới 40 tỉ phép cộng, tốn thời gian xử lý rất lớn so với chỉ 200000 phép cộng khi tách thành hai vòng lặp nối tiếp

## 7. Tri ân khách chi lớn hơn 1,5 lần mức trung bình
- Dòng cần đổi: Đổi điều kiện lọc trong vòng lặp thứ hai từ if c["spent"] > average: thành if c["spent"] > 1.5 * average:
- Số lần cộng và Big-O có thay đổi không thay đổi — số lần cộng vẫn là n và độ phức tạp thời gian vẫn là O(n) vì chỉ thêm một phép nhân hằng số cho mỗi khách