# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Lương Trọng Đạt  Mã sinh viên: PTIT-HN-152

Quyết định: **giữ** (đúng ở mọi trường hợp biên, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test test_em_ em viết, kết quả của test đó với bản của AI (xanh hay đỏ, dòng thông báo của pytest) và với bản em đã sửa.

| Hàm | Trường hợp biên em thử | Test em viết | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| remove_all | Các node trùng nhau đứng liên tiếp và xóa trúng tail | test_em_remove_all_consecutive_and_tail | Đỏ (AssertionError do bỏ sót node kế tiếp khi prev = prev.next chạy vô điều kiện và board.tail không lùi về prev) | sửa | Dòng prev = prev.next nằm ngoài nhánh else và thiếu cập nhật board.tail = prev khi prev.next is board.tail; chuyển prev = prev.next vào else: và cập nhật board.tail | Xanh (passed) |
| count_with_prefix | Danh sách rỗng, không khớp tiền tố, khớp nhiều phần tử | test_count_with_prefix | Xanh (passed) | giữ | Không có lỗi logic ở các trường hợp chuẩn/rỗng; giữ nguyên cách duyệt từ head | Xanh (passed) |
| oldest | Bảng tin rỗng (head = None, tail = None) | test_em_oldest_empty | Đỏ (AttributeError: 'NoneType' object has no attribute 'value') | sửa | Dòng return board.tail.value truy cập .value khi board.tail là None; thêm if board.tail is None: return None | Xanh (passed) |

Kết quả cuối cùng của python -m pytest -q test_ai_bang_tin.py: 6 passed

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Bộ test ban đầu của AI chỉ kiểm tra các trường hợp thuận lợi (TB1 không đứng cạnh nhau và không nằm ở cuối, oldest trên danh sách có phần tử) mà bỏ qua các trường hợp biên như node trùng liên tiếp, xóa trúng tail, hoặc gọi oldest khi bảng tin rỗng.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Rà soát và hoàn thiện bang_tin.py, ai_bang_tin.py, test_ai_bang_tin.py và nhat_ky_phan_bien.md.
- Chỗ không đồng ý và bằng chứng: Không đồng ý với nhận định của AI rằng cả 3 hàm đã đúng ở mọi trường hợp vì remove_all và oldest thất bại ở test biên test_em_remove_all_consecutive_and_tail và test_em_oldest_empty.