# Phân tích lỗi: phát hiện đơn đặt trùng

## 1. Các cặp (i, j) cho kết quả "trùng" với 5 đơn mẫu

| i | j | Hai đơn | Lý do sai (so với chính nó / đếm hai lần / đúng) |
|---|---|---|---|
| 0 | 0 | DH3001 & DH3001 | So với chính nó |
| 0 | 2 | DH3001 & DH3003 | Đúng (cặp 1) |
| 1 | 1 | DH3002 & DH3002 | So với chính nó |
| 1 | 3 | DH3002 & DH3004 | Không trùng (binh.tran/SP02 vs chi.le/SP03 - không xuất hiện) |
| 2 | 0 | DH3003 & DH3001 | Đếm hai lần (đã đếm ở cặp (0, 2) ) |
| 2 | 2 | DH3003 & DH3003 | So với chính nó |
| 3 | 1 | DH3004 & DH3002 | Không trùng (không xuất hiện) |

## 2. Giá trị j bị bỏ sót và ví dụ
- Với range(n - 1) (khi n = 5, range(4) sinh ra 0, 1, 2, 3), biến j không bao giờ nhận giá trị n - 1 (tức chỉ số cuối 4)
- Ví dụ: Giả sử thay đơn cuối (index 4) của 5 đơn mẫu thành {"code": "DH3006", "buyer": "chi.le", "product": "SP03"} (trùng với đơn index 3 DH3004 của chi.le mua SP03). Cặp trùng thật (3, 4) giữa DH3004 và DH3006 sẽ bị bỏ sót vì j không bao giờ đạt tới 4 (và nếu i cũng dùng range(n - 1) thì i cũng không chạm tới phần tử cuối)

## 3. Phạm vi đúng của vòng trong
Đổi vòng ngoài thành for i in range(n): và vòng trong thành for j in range(i + 1, n):
- Không so một đơn với chính nó: vì j bắt đầu từ i + 1 nên luôn có j > i
- Mỗi cặp chỉ so một lần: chỉ xét các cặp (i, j) với i < j, nên (0, 2) được xét một lần và không bao giờ xét lại (2, 0)
- Không bỏ sót đơn cuối: vòng trong kết thúc ở n (tức j chạy tới n - 1), nên mọi cặp có phần tử ở vị trí cuối (n - 1) đều được so sánh khi i < n - 1

## 4. Số lượt vòng trong khi n = 5

| i | Các giá trị j | Số lượt |
|---|---|---|
| 0 | 1, 2, 3, 4 | 4 |
| 1 | 2, 3, 4 | 3 |
| 2 | 3, 4 | 2 |
| 3 | 4 | 1 |
| 4 | roongx | 0 |

Tổng: 10 ; công thức n(n - 1)/2 cho: 5 * 4 / 2 = 10

## 5. Vì sao là O(n²)
- Với n đơn, tổng số lần so sánh là:
  (n - 1) + (n - 2) + \dots + 1 = \frac{n(n - 1)}{2} = \frac{1}{2}n^2 - \frac{1}{2}n
- Hạng tử bậc cao nhất khi n lớn là \frac{1}{2}n^2. Theo quy ước Big-O, các hằng số nhân và hạng tử bậc thấp hơn được bỏ qua, nên độ phức tạp thời gian vẫn là O(n^2) chứ không phải O(n).
- Khi chuyển từ n * n sang n(n - 1) / 2, số phép so sánh giảm khoảng một nửa (hệ số giảm từ 1 xuống 0.5), nhưng tốc độ tăng trưởng theo n vẫn là bậc hai (n^2), do đó Big-O không đổi.

## 6. Tỉ lệ tăng khi n tăng 10 lần
- Với n = 100: số lần so sánh là \frac{100 \times 99}{2} = 4.950.
- Với n = 1.000: số lần so sánh là \frac{1.000 \times 999}{2} = 499.500.
- Khi n tăng 10 lần (từ 100 lên 1.000), số lần so sánh tăng:
  \frac{499.500}{4.950} = \frac{999}{99} \approx 100{,}91 \text{ lần (xấp xỉ 100 lần)}
- Khớp với phản ánh của nhóm hạ tầng: Vì thuật toán có độ phức tạp bậc hai O(n^2), khi quy mô dữ liệu tăng gấp 10 lần thì số bước xử lý tăng khoảng 10^2 = 100 lần.

## 7. Số lần so sánh với 100.000 đơn
Với n = 100.000:
\frac{100.000 \times 99.999}{2} = 4.999.950.000 \text{ lần so sánh (gần 5 tỉ lần so sánh)}
