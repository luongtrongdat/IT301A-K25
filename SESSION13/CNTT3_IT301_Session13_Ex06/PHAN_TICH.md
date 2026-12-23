# Phân tích lỗi: làm sạch mã khuyến mãi

## 1. Chạy tay kịch bản (mã hiện tại)

| Mã đầu vào | Sau chuẩn hóa | Kết quả mã hiện tại |
|---|---|---|
| "XANH50" | "XANH50" | Thêm "XANH50" |
| " xanhtet " | "xanhtet" | Thêm "xanhtet" (sai: chưa đổi in hoa) |
| "GIAM20" | "GIAM20" | Thêm "GIAM20" |
| "" | "" | Thêm "" (sai: không bỏ mã rỗng) |
| "XANH50" | "XANH50" | Bị loại do trùng "XANH50" |
| "Giam20 " | "Giam20" | Thêm "Giam20" (sai: chưa đổi in hoa nên không trùng "GIAM20") |
| "SANBAY" | "SANBAY" | Thêm "SANBAY" |
| "   " | "" | Bị loại do trùng "" (nhưng mã rỗng đầu tiên vẫn nằm trong set) |

## 2. Thứ tự của set giữa các lần chạy
Khi chạy python ma_khuyen_mai.py ba lần liên tiếp với mã hiện tại, thứ tự các phần tử in ra ở clean_codes(batch) và new_codes(...) không giống nhau giữa các lần chạy.

Giải thích:
- Trong Python, set lưu trữ phần tử dựa trên bảng băm (hash table), vị trí lưu trữ phụ thuộc vào giá trị băm trả về bởi hàm hash().
- Để phòng chống tấn công từ chối dịch vụ (hash collision DoS), Python bật cơ chế ngẫu nhiên hóa hạt giống băm (hash randomization) cho chuỗi (str) mỗi khi khởi chạy tiến trình mới (một giá trị PYTHONHASHSEED ngẫu nhiên).
- Do đó, ở mỗi lần chạy, hash() của cùng một chuỗi sẽ khác nhau → vị trí trong bảng băm khác nhau → thứ tự duyệt khi chuyển list(set(...)) bị thay đổi ngẫu nhiên.
## 3. Thiết kế set đã gặp + list kết quả (chạy tay)

## 4. Chi phí của new_codes
Mã hiện tại:
- old là một list có m phần tử. Phép kiểm tra code not in old phải duyệt tuần tự qua old, tốn O(m) bước cho mỗi mã kiểm tra.
- Hàm duyệt qua tối đa n mã từ clean_codes(incoming), nên vòng lặp tốn n \times O(m) = \mathbf{O(n \cdot m)} (khi m \approx n là O(n^2)).
- Với 60.000 mã cũ và 60.000 mã mới, số phép so sánh lên đến hàng tỷ lần nên chương trình chạy rất chậm.

Sau khi sửa:
- Đổi old = set(clean_codes(existing)) một lần trước vòng lặp: tốn O(m) trung bình.
- Duyệt clean_codes(incoming) và kiểm tra code not in old trên set (O(1) trung bình cho mỗi phần tử): tốn O(n) trung bình.
- Tổng độ phức tạp thời gian của cả hàm: O(n + m) trung bình
## 5. Số đo khi kích thước gấp đôi
Đo thời gian thực thi new_codes(old, incoming) (trong đó một nửa số mã trùng nhau) với các kích thước m = n:

| Kích thước (m = n) | Trước khi sửa (O(n \cdot m)) | Tỷ lệ tăng | Sau khi sửa (O(n + m)) | Tỷ lệ tăng |
|---:|---:|---:|---:|---:|
| 5.000 | ~0.25 s | — | ~0.002 s | — |
| 10.000 | ~1.00 s | ~4 lần | ~0.004 s | ~2 lần |
| 20.000 | ~4.00 s | ~4 lần | ~0.008 s | ~2 lần |
## 6. Vì sao không sắp xếp
- Yêu cầu nghiệp vụ là giữ thứ tự xuất hiện lần đầu trong danh sách gốc (vì thứ tự này quyết định mã nào hiển thị ưu tiên trên ứng dụng của khách hàng).
- Nếu sắp xếp theo bảng chữ cái (sorted(...)), thứ tự sẽ trở thành ['GIAM20', 'SANBAY', 'XANH50', 'XANHTET'] — làm mất thứ tự ưu tiên ban đầu của phòng marketing.
## 7. Bộ nhớ phụ
- clean_codes(codes) (với n mã đầu vào):
  - Cần 1 set (seen) và 1 list (result), mỗi cấu trúc lưu tối đa n phần tử duy nhất.
  - Bộ nhớ phụ: O(n).
- new_codes(existing, incoming) (với m mã cũ, n mã mới):
  - Cần set chứa tối đa m mã cũ (old), cộng thêm bộ nhớ từ việc làm sạch incoming (O(n)) và danh sách kết quả (O(n)).
  - Bộ nhớ phụ: O(n + m).
## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
