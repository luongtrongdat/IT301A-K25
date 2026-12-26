# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Danh sách ban đầu (n = 9): [259, 99, 149, 389, 129, 99, 459, 75, 199].

| Lượt | min_index | List sau lượt |
|---|---|---|
| 0 | 7 | [75, 99, 149, 389, 129, 99, 459, 259, 199] |
| 1 | 1 | [75, 99, 149, 389, 129, 99, 459, 259, 199] |
| 2 | 5 | [75, 99, 99, 389, 129, 149, 459, 259, 199] |

Vì sao kết quả [75, 99, 99] đúng mà trang shop vẫn bị lỗi?
Sau 3 lượt, 3 phần tử nhỏ nhất đã được đưa lên đầu (prices[:3] == [75, 99, 99]), nên lát cắt trả về đúng. Tuy nhiên thuật toán hoán đổi trực tiếp trên chính prices, làm xáo trộn thứ tự đăng bán gốc của toàn bộ trang shop.

## 2. Lỗi đổi list gốc

- Dòng gây lỗi: prices[i], prices[min_index] = prices[min_index], prices[i] (và return prices[:k] trên mảng đã bị sửa).
- Cách sửa: Tạo bản sao arr = list(prices) trước khi chạy Selection sort, hoán đổi trên arr và trả về arr[:steps], giữ nguyên prices.

## 3. Lỗi với k âm

- Với k = -2, range(-2) rỗng nên vòng for chạy 0 lượt.
- prices[:-2] là lát cắt bỏ 2 phần tử cuối, nên trả về 7 phần tử đầu ([75, 99, 99, 389, 129, 149, 459]) thay vì [].
- k = 0 tình cờ đúng vì range(0) chạy 0 lượt và prices[:0] luôn là [].

## 4. Lỗi khi k lớn hơn số món

- Với list 4 món [120, 80, 95, 60] và k = 10, lỗi xảy ra ở lượt i = 4, tại dòng hoán đổi prices[i], prices[min_index] = prices[min_index], prices[i].
- Lý do: range(i + 1, 4) là range(5, 4) (rỗng), min_index giữ giá trị 4, rồi truy cập prices[4] vượt quá chỉ số hợp lệ 0..3 gây IndexError.

## 5. Số phép so sánh của k lượt

- Với k <= n, số phép so sánh là:
  $$(n - 1) + (n - 2) + \dots + (n - k) = kn - \frac{k(k + 1)}{2}$$
- Với n = 2.000, k = 5:
  $$1999 + 1998 + 1997 + 1996 + 1995 = 9.985 \text{ phép so sánh}$$
- Xếp cả list bằng Selection sort tốn $\frac{n(n-1)}{2} = 1.999.000$ phép so sánh (gấp khoảng 200 lần).

## 6. Khi nào chạy k lượt

- Nên chạy k lượt khi k nhỏ hơn nhiều so với n (ví dụ dải "Giá tốt" chỉ lấy 3–6 món trong hàng nghìn sản phẩm).
- Hai cách tốn như nhau khi k >= n - 1 (hoặc n <= 1), vì khi đó số lượt chạy gần bằng/bằng toàn bộ danh sách.

## 7. Bộ nhớ phụ

- Bộ nhớ phụ của bản sửa hiện tại là $O(n)$ do tạo bản sao arr = list(prices) (cộng thêm $O(k)$ cho kết quả trả về).
- Ý tưởng giữ list gốc không cần chép cả list: lưu danh sách chỉ số đã chọn (picked_indices) hoặc duyệt tìm min theo từng lượt có điều kiện bỏ qua các chỉ số đã lấy (tốn $O(k)$ bộ nhớ phụ, đổi lại thời gian có thể tăng nếu k lớn).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| prices = [], k = 3 | [] | [] |
| prices = [3, 1, 2], k = 0 | [] | [] |
| prices = [3, 1, 2], k = -2 | [] | [] |
| prices = [120, 80, 95, 60], k = 10 | [60, 80, 95, 120] | [60, 80, 95, 120] |
| prices = [259, 99, 149, 389, 129, 99, 459, 75, 199], k = 3 | [75, 99, 99] | [75, 99, 99] |