# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| pop(0) | B, C, D, E, F dịch trái 1 ô | 5 | 6 - 0 = 6 (sai, thiếu - 1) |
| pop(5) | Không có phần tử sau chỉ số 5 | 0 | 6 - 5 = 1 (sai, thiếu - 1) |
| insert(0, x) | A, B, C, D, E, F dịch phải 1 ô | 6 | 6 - 0 - 1 = 5 (sai, thừa - 1) |
| insert(6, x) | Chèn cuối, không có phần tử dịch phải | 0 | 6 - 6 - 1 = -1 (sai, thừa - 1) |

## 2. pop(-1)

- Mã hiện tại không quy đổi chỉ số âm mà tính n - (-1) = 6 + 1 = 7 (với n = 6)
- Chỉ số -1 cần đổi thành chỉ số dương i + n = -1 + 6 = 5 trước khi áp công thức n - idx - 1 (6 - 5 - 1 = 0)

## 3. insert(99, x)
- Mã hiện tại chỉ kẹp i > n thành i = n (với n = 6 thì i = 6), rồi áp công thức sai n - i - 1 = 6 - 6 - 1 = -1 (nếu i < -n thì n - i còn thành số dương lớn)
- Sau khi kẹp chỉ số hợp lệ vào [0, n] (với 99 trên list độ dài 6 thì kẹp về 6), áp công thức n - idx cho 6 - 6 = 0

## 4. queue_cost: vì sao gấp đôi; công thức đóng
- Mã hiện tại tính k * shift_cost("pop", n, 0) coi như lần nào hàng cũng có đủ n người, trong khi sau mỗi lần phục vụ hàng ngắn đi 1 người nên số dịch giảm dần (n - 1, n - 2, ...), làm kết quả bị phóng đại gần gấp đôi
- Công thức đóng khi phục vụ hết hàng (k = n): \sum_{t=0}^{n-1} (n - t - 1) = \frac{n(n - 1)}{2}

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()
- Phục vụ bằng pop(0): tổng số tham chiếu dịch là \frac{200000 \times 199999}{2} = 19.999.900.000 tham chiếu; độ phức tạp thời gian là O(n^2) khi phục vụ hết n phần tử
- Đảo hàng một lần rồi pop(): đảo list n phần tử tốn O(n) bước (khoảng 200.000 phần tử), và mỗi lần pop() ở cuối tốn O(1) (0 lần dồn), nên tổng chi phí chỉ là O(n) — nhanh hơn rất nhiều so với O(n^2)

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| | | |
