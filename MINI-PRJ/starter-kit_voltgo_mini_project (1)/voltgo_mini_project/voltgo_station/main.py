"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def _doc_kwh(chuoi_nhap):
    try:
        so_kwh = int(chuoi_nhap.strip())
    except ValueError:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    if so_kwh < 1 or so_kwh > 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    return so_kwh


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()

    print(MENU)
    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        try:
            if chon == "0":
                print("Tạm biệt!")
                break
            elif chon == "1":
                bs_nhap = input("Biển số: ")
                pin_nhap = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bs_nhap, pin_nhap)
                nhan = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
                print(f"Đã xếp {bs} vào {nhan}.")
            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")
            elif chon == "3":
                bs_nhap = input("Biển số: ")
                bs = chuan_hoa_bien_so(bs_nhap)
                if not tram.roi_hang(bs):
                    raise ValueError("Không tìm thấy xe trong hàng chờ")
                print(f"Xe {bs} đã rời hàng chờ.")
            elif chon == "4":
                so_ut, so_th = tram.so_xe_cho()
                print(f"Ưu tiên ({so_ut}): {noi(tram.hang_uu_tien.to_list())}")
                print(f"Thường ({so_th}): {noi(tram.hang_thuong.to_list())}")
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")
            elif chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))
                if not lich.huy_lich(bs):
                    raise ValueError("Không có lịch của xe này")
                print(f"Đã huỷ lịch của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
            elif chon == "9":
                kwh = _doc_kwh(input("Số kWh: "))
                tong_tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tong_tien)}")
            elif chon == "10":
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, t_list, t_linked, t_deque in do_goi_het([20000, 40000, 80000]):
                    print(f"{n} | {t_list} | {t_linked} | {t_deque}")
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as err:
            print(f"Lỗi: {err}")

        print()


if __name__ == "__main__":
    main()