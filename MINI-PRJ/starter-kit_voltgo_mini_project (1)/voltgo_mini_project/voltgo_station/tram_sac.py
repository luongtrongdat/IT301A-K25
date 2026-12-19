"""Phần 2 (AI-1): điều phối hàng chờ trạm sạc VoltGo."""
from collections import deque
import re
from ctdl import LinkedQueue

_MAU_BIEN_SO = re.compile(r"^\d{2}[A-Z]-\d{3}\.\d{2}$")


def chuan_hoa_bien_so(bien_so_text):
    """Có sẵn. Chuẩn hoá và kiểm tra định dạng biển số."""
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bs = bien_so_text.strip().upper()
    if not _MAU_BIEN_SO.match(bs):
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._dem_uu_tien = 0

    def _co_trong_hang(self, bien_so):
        return (
            bien_so in self.hang_uu_tien.to_list()
            or bien_so in self.hang_thuong.to_list()
        )

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng ưu tiên (pin < 20) hoặc hàng thường (pin >= 20)."""
        bs = chuan_hoa_bien_so(bien_so_text)
        try:
            if isinstance(pin_text, bool):
                raise ValueError
            pin = int(str(pin_text).strip())
        except ValueError:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if pin < 0 or pin > 100:
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        if self._co_trong_hang(bs):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < 20:
            self.hang_uu_tien.enqueue(bs)
            return ("uu_tien", bs)

        self.hang_thuong.enqueue(bs)
        return ("thuong", bs)

    def goi_xe(self):
        """Gọi xe vào trụ sạc: ưu tiên trước, tối đa 3 xe ưu tiên liên tiếp nếu hàng thường có xe."""
        co_ut = not self.hang_uu_tien.is_empty()
        co_th = not self.hang_thuong.is_empty()

        if not co_ut and not co_th:
            return None

        if co_ut and (self._dem_uu_tien < 3 or not co_th):
            xe = self.hang_uu_tien.dequeue()
            self._dem_uu_tien += 1
        else:
            xe = self.hang_thuong.dequeue()
            self._dem_uu_tien = 0

        self.gan_day.append(xe)
        return xe

    def roi_hang(self, bien_so_text):
        """Xe rời hàng chờ: tìm ở hàng ưu tiên trước, không có thì tìm ở hàng thường."""
        bs = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bs):
            return True
        return self.hang_thuong.roi_hang(bs)

    def so_xe_cho(self):
        """Trả về bộ (số xe ưu tiên, số xe thường)."""
        return (self.hang_uu_tien.size(), self.hang_thuong.size())