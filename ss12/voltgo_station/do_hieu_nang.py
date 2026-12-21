import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    ket_qua = []
    for n in cac_n:
        # 1. Dựng sẵn 3 cấu trúc n phần tử
        ds = list(range(n))
        lq = LinkedQueue()
        for i in range(n):
            lq.enqueue(i)
        dq = deque(range(n))

        # 2. Hàm lấy hết từng cấu trúc
        def het_list():
            while ds:
                ds.pop(0)

        def het_linked():
            while lq.size() > 0:
                lq.dequeue()

        def het_deque():
            while dq:
                dq.popleft()

        # 3. Đo bằng timeit (number=1), đổi giây -> ms và làm tròn 1 chữ số
        ms_list = round(timeit.timeit(het_list, number=1) * 1000, 1)
        ms_linked = round(timeit.timeit(het_linked, number=1) * 1000, 1)
        ms_deque = round(timeit.timeit(het_deque, number=1) * 1000, 1)

        ket_qua.append((n, ms_list, ms_linked, ms_deque))

    return ket_qua
