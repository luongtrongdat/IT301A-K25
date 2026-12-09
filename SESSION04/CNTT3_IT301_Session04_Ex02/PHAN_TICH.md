# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Nhập tiền gửi và lãi suất | Tiền gửi (int), lãi suất(str)| Đã lưu: gửi <tiền>, lãi | Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000 hoặc Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân |
| Số dư sau n tháng | int | Sau <n> tháng: <tiền> | Chưa có dữ liệu: Chưa nhập tiền gửi và lãi suất, nhập sai: Lỗi: Số tháng phải là số nguyên từ 1 đến 600 |
| Số tháng để đạt mục tiêu | int | Cần <k> tháng để đạt <tiền> | Chưa có dữ liệu: Chưa nhập tiền gửi và lãi suất , lãi 1 tháng = 0: Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu; quá 600 tháng: Lỗi: Cần hơn 600 tháng để đạt mục tiêu |
| Bảng số dư cuối mỗi năm | int | Mỗi năm 1 dòng | Chưa có dữ liệu: Chưa nhập tiền gửi và lãi suất, nhập sai: Lỗi: Số năm phải là số nguyên từ 1 đến 50 |
| Thoát | str | Cảm ơn quý khách đã sử dụng dịch vụ Techcombank! | Chọn sai menu: Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5|

## 2. Luồng chương trình
1. Khởi tạo saved_account = None và lặp vô hạn cho đến khi người dùng chọn 5
2. In menu chính bằng show_menu() và nhận lựa chọn từ bàn phím
3. Nếu lựa chọn là 5: in lời cảm ơn và thoát vòng lặp
4. Nếu lựa chọn không thuộc {"1", "2", "3", "4"}: in thông báo lựa chọn không hợp lệ và quay lại đầu vòng lặp
5. Nếu chọn 1: gọi parse_money và parse_rate; nếu hợp lệ thì lưu (principal, rate_bp) vào saved_account và in xác nhận, nếu lỗi ValueError thì in Lỗi: <thông báo>
6. Nếu chọn 2, 3, 4: kiểm tra saved_account; nếu None thì in Chưa nhập tiền gửi và lãi suất (chức năng 1). và quay lại menu
7. Thực thi nghiệp vụ tương ứng (balance_after, months_to_reach, yearly_table) trong khối try...except ValueError để bắt và in Lỗi: <thông báo> mà không làm dừng chương trình
## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| balance_after | | | |
| months_to_reach | | | |
| yearly_table | | | |

## 4. Độ sâu đệ quy và giới hạn 600 tháng
- months_to_reach có tối đa 601 tầng gọi đệ quy (từ months = 0 đến months = 600)
- Giới hạn MAX_MONTHS = 600 giúp hàm dừng sớm trước khi tích lũy quá nhiều khung gọi đệ quy (mặc định giới hạn đệ quy của Python thường khoảng 1000), tránh RecursionError và tránh chạy lâu khi số dư tăng rất chậm so với mục tiêu lớn