# Phân tích lỗi: chồng thùng hàng trên kệ

## 1. Chạy tay kịch bản (mã hiện tại)
| Thao tác | _items sau thao tác | Trả về |
|---|---|---|
| shelf = BoxStack() | [] | None |
| shelf.push("TH01") | ["TH01"] | None |
| shelf.push("TH02") | ["TH01", "TH02"] | None |
| shelf.push("TH03") | ["TH01", "TH02", "TH03"] | None |
| shelf.peek() | ["TH01", "TH02", "TH03"] | "TH01" |
| shelf.pop() | ["TH02", "TH03"] | "TH01" |
| shelf.size() | ["TH02", "TH03"] | 2 |
| shelf.peek() | ["TH02", "TH03"] | "TH02" |
| shelf.pop() | ["TH03"] | "TH02" |
| shelf.pop() | [] | "TH03" |
| shelf.is_empty() | [] | True |
| shelf.peek() | [] | Ném IndexError("list index out of range") |

## 2. Đỉnh ở đầu hay cuối list; push và pop
- Đỉnh ở đầu hay cuối list: Mã hiện tại đặt đỉnh ở đầu list (_items[0]) vì pop(0) lấy từ đầu và peek() đọc _items[0], trong khi push dùng append để đẩy vào cuối list.
- push và pop có cùng một đầu không: Không. push làm ở cuối list còn pop làm ở đầu list.
- Vì sao đó là điều kiện để có "vào sau, ra trước" (LIFO): Quy tắc LIFO yêu cầu phần tử vào sau cùng (nằm ở đỉnh) phải được lấy ra trước tiên. Khi push thực hiện ở một đầu và pop ở đầu kia, phần tử vào trước sẽ bị đẩy dần ra đầu lấy (thành cơ chế FIFO). Do đó, push và pop (cùng peek) phải thao tác ở cùng một đầu đỉnh; trên list của Python, đặt đỉnh ở cuối list giúp cả append() và pop() đều là O(1).

## 3. Số tham chiếu dịch; Big-O trước và sau khi sửa
Với chồng có n thùng:
- Trước khi sửa (pop(0) trên list):
  - Mỗi lần gọi pop() xóa phần tử đầu nên n - 1 tham chiếu phía sau phải dịch sang trái 1 bước \rightarrow O(n) cho một lần pop().
  - Lấy hết chồng n thùng (lặp pop() đến khi rỗng): tổng số tham chiếu dịch là (n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n-1)}{2} \rightarrow O(n^2) cho cả quá trình lấy hết chồng (với n = 100.000 là gần 5 \times 10^9 phép dịch nên rất chậm).
- Sau khi sửa (đỉnh ở cuối list, dùng append() và pop()):
  - Mỗi lần gọi pop() lấy trực tiếp phần tử cuối nên dịch 0 tham chiếu \rightarrow O(1) (amortized).
  - Lấy hết chồng n thùng: dịch 0 tham chiếu \rightarrow O(n) cho toàn bộ thao tác lấy hết chồng (dưới 0,5\text{ giây} cho 100.000 thùng).

## 4. peek trên chồng rỗng
- Nguyên nhân: peek() hiện chỉ có return self._items[0] mà không kiểm tra chồng rỗng. Khi _items rỗng ([]), truy cập chỉ mục 0 làm Python tự ném IndexError: list index out of range thay vì "ngăn xếp rỗng".
- Sửa theo đặc tả: Kiểm tra self.is_empty() trước và trả về phần tử cuối list:
  python
  if self.is_empty():
      raise IndexError("ngăn xếp rỗng")
  return self._items[-1]
  
## 5. Các thứ tự lấy ra có thể với 3 thùng
1. TH03, TH02, TH01: push(TH01) -> push(TH02) -> push(TH03) -> pop() -> pop() -> pop()
2. TH02, TH03, TH01: push(TH01) -> push(TH02) -> pop() -> push(TH03) -> pop() -> pop()
3. TH02, TH01, TH03: push(TH01) -> push(TH02) -> pop() -> pop() -> push(TH03) -> pop()
4. TH01, TH03, TH02: push(TH01) -> pop() -> push(TH02) -> push(TH03) -> pop() -> pop()
5. TH01, TH02, TH03: push(TH01) -> pop() -> push(TH02) -> pop() -> push(TH03) -> pop()

## 6. Bộ dữ liệu thử
| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Chồng rỗng: s = BoxStack(), gọi s.is_empty(), s.size(), s.peek(), s.pop() | is_empty() -> True, size() -> 0; peek() và pop() đều báo IndexError("ngăn xếp rỗng") | Đạt: True, 0, IndexError("ngăn xếp rỗng") |
| Chồng 1 thùng: push("TH01"), gọi peek(), size(), pop(), is_empty() | peek() -> "TH01", size() -> 1, pop() -> "TH01", sau đó is_empty() -> True | Đạt: "TH01", 1, "TH01", True |
| Push sau khi đã pop: push("TH01"), push("TH02"), pop(), push("TH03"), peek(), pop() | pop() đầu trả "TH02"; sau push("TH03"), peek() trả "TH03" và pop() trả "TH03" | Đạt: "TH02", "TH03", "TH03" |
| Peek liên tiếp hai lần: push("TH01"), push("TH02"), gọi s.peek() hai lần, kiểm tra s.size() | Cả hai lần peek() đều trả "TH02" và không đổi kích thước (size() vẫn là 2) | Đạt: "TH02", "TH02", size() == 2 |