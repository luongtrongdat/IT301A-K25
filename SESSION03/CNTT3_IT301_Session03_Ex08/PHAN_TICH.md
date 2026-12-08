# Phân tích lỗi: mã giới thiệu bạn bè

## 1. Chạy tay valid_chars("@B") và valid_chars("A@")

| Lời gọi | Chuỗi | Giá trị trả về |
|---------|-------|----------------|
| 1       | "@B"  | True           |
| 2       | "B"   | True           |
| 3       | ""    | True           |

Hàm hiện tại đang kiểm tra: Dùng toán tử or, hàm đang kiểm tra xem có ít nhất một ký tự thuộc LETTERS + DIGITS hay không, thay vì mọi ký tự đều hợp lệ
Phần ghép đúng: Đổi or thành and: return code[0] in LETTERS + DIGITS and valid_chars(code[1:])

## 2. Cơ sở của valid_chars
- Cơ sở code == "" trả về True có đúng không? Đúng. Chuỗi rỗng không có ký tự nào vi phạm điều kiện chữ in hoa hoặc chữ số, đồng thời làm phần tử trung hòa cho phép and đệ quy trả về True khi tất cả ký tự phía trước đều hợp lệ
- Nếu cơ sở trả về False: Khi chuỗi hợp lệ chạy hết các ký tự và chạm "", phép and với False sẽ ép toàn bộ kết quả thành False, khiến mọi mã đều bị đánh giá là không hợp lệ
## 3. Chạy tay count_digit_chars("MOMO100")
- count_digit_chars("MOMO100") \rightarrow 'M' không phải chữ số \rightarrow gọi count_digit_chars("OMO100")
- count_digit_chars("OMO100") \rightarrow 'O' không phải chữ số \rightarrow gọi count_digit_chars("MO100")
- count_digit_chars("MO100") \rightarrow 'M' không phải chữ số \rightarrow gọi count_digit_chars("O100")
- count_digit_chars("O100") \rightarrow 'O' không phải chữ số \rightarrow gọi count_digit_chars("100")
- count_digit_chars("100") \rightarrow '1' có trong "123456789" \rightarrow 1 + count_digit_chars("00")
- count_digit_chars("00") \rightarrow '0' không có trong "123456789" \rightarrow gọi count_digit_chars("0")
- count_digit_chars("0") \rightarrow '0' không có trong "123456789" \rightarrow gọi count_digit_chars("")
- count_digit_chars("") \rightarrow trả về 0
## 4. Điều kiện độ dài; độ dài biên
- Lỗi trong is_valid_code: Viết len(code) > 6 thay vì len(code) >= 6, làm loại bỏ các mã có độ dài đúng bằng 6 ký tự.
- Sửa điều kiện: Đổi len(code) > 6 thành len(code) >= 6.
- Các độ dài biên cần thử: 5 (không hợp lệ), 6 (hợp lệ), 10 (hợp lệ), 11 (không hợp lệ).
## 5. is_valid_code("") và thứ tự điều kiện
- Vì sao is_valid_code("") không báo IndexError: Nhờ cơ chế đánh giá ngắn mạch (short-circuit) của toán tử and: khi code == "", điều kiện đầu tiên len(code) >= 6 trả về False nên Python dừng ngay lập tức và không đánh giá tiếp code[0] in LETTERS
- Nếu đổi thứ tự các điều kiện: Nếu đưa code[0] in LETTERS lên trước điều kiện kiểm tra độ dài (len(code) >= 6), khi truyền chuỗi rỗng "" vào sẽ lập tức phát sinh IndexError: string index out of range
## 6. Bảng thử

| Mã           | Mã hiện tại  | Mong đợi     | Quy định liên quan                                                  |
|--------------|--------------|--------------|---------------------------------------------------------------------|
| `"MOMO2024"` | hợp lệ       | hợp lệ       | Quy định 1, 2, 3, 4 (dài 8, đầu chữ hoa, ký tự hợp lệ, có 4 chữ số) |
| `"MOMO@24"`  | hợp lệ       | không hợp lệ | Quy định 3 (chứa ký tự `@` không hợp lệ)                            |
| `"MOMO10"`   | không hợp lệ | hợp lệ       | Quy định 1 (độ dài 6 tính cả cận dưới) & 2, 3, 4                    |
| `"AB1234"`   | không hợp lệ | hợp lệ       | Quy định 1 (độ dài 6 tính cả cận dưới) & 2, 3, 4                    |
| `"MOMO100"`  | không hợp lệ | hợp lệ       | Quy định 4 (có 3 chữ số gồm chữ số `0`) & 1, 2, 3                   |
| `"1MOMO23"`  | không hợp lệ | không hợp lệ | Quy định 2 (bắt đầu bằng chữ số `'1'`, không phải chữ in hoa)       |
| `"MOMOVN"`   | không hợp lệ | không hợp lệ | Quy định 4 (không có chữ số nào, 0 < 2)                             |
