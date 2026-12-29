# Phân tích lỗi: gộp lịch nhiều bến

## 1. Chạy tay mã hiện tại với ba bến

Với schedules = [mien_dong, mien_tay, an_suong], ban đầu len(schedules) = 3, range(1, 3 - 1) là range(1, 2) (chỉ có k = 1).
Trước vòng lặp: result = schedules[0] = ['05:30', '09:15', '22:00'].

| k | Hai list đem trộn | result sau vòng |
|---|---|---|
| 1 | result (['05:30', '09:15', '22:00']) và schedules[1] (['06:00', '13:00']) | ['05:30', '06:00', '09:15', '13:00', '22:00'] |

Bến không bao giờ được trộn: Bến cuối cùng trong danh sách (an_suong, chỉ số 2).
Vì sao: Trong Python, range(start, stop) dừng trước stop. Dùng range(1, len(schedules) - 1) làm chỉ số k dừng ở len(schedules) - 2, nên bỏ sót phần tử cuối cùng có chỉ số len(schedules) - 1.

## 2. Các giá trị k theo số bến

Với range(1, len(schedules) - 1):
- 1 bến (len = 1): range(1, 0) → không có giá trị k nào (rỗng).
- 2 bến (len = 2): range(1, 1) → không có giá trị k nào (rỗng).
- 3 bến (len = 3): range(1, 2) → k = 1.
- 4 bến (len = 4): range(1, 3) → k = 1, 2.

## 3. Lỗi làm đổi lịch gốc

- Khi chỉ có 1 bến: Vòng lặp không chạy lần nào. Hàm trả về trực tiếp result = schedules[0]. Phép gán này không tạo bản sao mà chỉ tạo một tham chiếu mới cùng trỏ tới list gốc only. Do đó, khi bảng điện tử thực hiện board.append("21:00"), list gốc only cũng bị thay đổi theo.
- Khi có từ 2 bến trở lên (sau khi sửa vòng lặp): Vòng lặp gọi hàm merge(result, schedules[k]). Vì merge luôn tạo và trả về một list hoàn toàn mới (result = []), nên result được gán sang list mới đó và không còn trỏ chung tới list gốc của bến nào nữa.

## 4. Lỗi ngày nghỉ lễ và giá trị khởi đầu đúng