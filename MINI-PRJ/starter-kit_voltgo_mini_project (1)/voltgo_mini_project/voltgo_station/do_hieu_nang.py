"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
from collections import deque
import timeit
from ctdl import LinkedQueue


def _do_ms(tac_vu):
    giay = timeit.timeit(tac_vu, number=1)
    return round(giay * 1000, 1)


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        mang = list(range(n))
        hang_lien_ket = LinkedQueue()
        for so in range(n):
            hang_lien_ket.enqueue(so)
        hang_deque = deque(range(n))

        def lay_het_list():
            while mang:
                mang.pop(0)

        def lay_het_linked():
            while not hang_lien_ket.is_empty():
                hang_lien_ket.dequeue()

        def lay_het_deque():
            while hang_deque:
                hang_deque.popleft()

        ket_qua.append((
            n,
            _do_ms(lay_het_list),
            _do_ms(lay_het_linked),
            _do_ms(lay_het_deque),
        ))
    return ket_qua