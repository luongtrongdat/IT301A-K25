# Phân tích lỗi: trò chơi "Mã may mắn"

## 1. Chạy tay reverse_code("ABC")

| Lời gọi             | Gọi tiếp                 | Giá trị trả về     |
|---------------------|--------------------------|--------------------|
| reverse_code("ABC") | "A" + reverse_code("BC") | "A" + "BC" = "ABC" |
| reverse_code("BC")  | "B" + reverse_code("C")  | "B" + "C" = "BC"   |
| reverse_code("C")   | "C" + reverse_code("")   | "C" + "" = "C"     |
| reverse_code("")    | Trường hợp cơ sở         | ""                 |

Cách sửa phần ghép: Đưa code[0] ra cuối sau khi đảo phần còn lại: return reverse_code(code[1:]) + code[0].

## 2. Chạy tay is_symmetric("7887")
| Lời gọi | Chuỗi  | Ghi chú                                                                     |
|---------|--------|-----------------------------------------------------------------------------|
| 1       | "7887" | len == 4 != 1; '7' == '7' -> gọi is_symmetric("88")                         |
| 2       | "88"   | len == 2 != 1; '8' == '8' -> gọi is_symmetric("")                           |
| 3       | ""     | len == 0 != 1 -> truy cập code[0] gây IndexError: string index out of range |

## 3. Vì sao "121" vẫn đúng; mã độ dài lẻ thử thêm
- Vì sao "121" vẫn đúng: Mỗi lần cắt code[1:-1] giảm 2 ký tự, chuỗi độ dài lẻ rút dần về đúng 1 ký tự ("121" -> "2"), chạm len(code) == 1 và trả về True
- Thử thêm mã độ dài lẻ không đối xứng: "123" trả về False ngay ở bước đầu ('1' != '3'), "12341" qua bước đầu ('1' == '1') rồi trả về False ở "234" ('2' != '4')
## 4. Cơ sở mới; kiểm tra với "", "11", "12"
- Cơ sở mới: if len(code) <= 1: return True để bao phủ cả chuỗi rỗng và chuỗi 1 ký tự
- Kiểm tra lại:
  - is_symmetric("") -> True (len == 0 <= 1)
  - is_symmetric("11") -> True ('1' == '1' -> is_symmetric("") -> True)
  - is_symmetric("12") -> False ('1' != '2')
## 5. Ba câu hỏi kiểm tra sau khi sửa
- 1. Cơ sở trả đúng chưa?
- 2. Phần ghép từ bài toán nhỏ hơn đúng chưa?
- 3. Mỗi lần gọi có tiến về cơ sở không?
## 6. Số lời gọi với mã dài k ký tự; mã 5.000 ký tự
- Với mã dài k ký tự:
  - reverse_code: thực hiện k + 1 lời gọi (từ k về 0)
  - is_symmetric: tối đa \lfloor k / 2 \rfloor + 1 lời gọi khi đối xứng
- Với mã dài 5.000 ký tự: reverse_code có 5.001 lời gọi và is_symmetric có 2.501 lời gọi; cả hai đều vượt giới hạn độ sâu đệ quy mặc định của Python (1.000) nên sẽ báo RecursionError: maximum recursion depth exceeded