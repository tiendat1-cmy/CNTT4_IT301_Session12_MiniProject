"""Phần 2 (AI-1): điều phối hai hàng chờ (ưu tiên, thường) của một trạm sạc."""

from collections import deque
from ctdl import LinkedQueue

NGUONG_UU_TIEN = 20  # pin dưới mức này (%) vào hàng ưu tiên
TOI_DA_UU_TIEN_LIEN_TIEP = 3  # sau 3 xe ưu tiên liên tiếp phải gọi 1 xe thường (nếu có)
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, viết hoa. Hợp lệ khi có dạng 2 chữ số, 1 chữ cái, dấu -,
    3 chữ số, dấu ., 2 chữ số (ví dụ 51K-123.45). Sai báo ValueError("Biển số không hợp lệ")."""
    bs = text.strip().upper()
    ok = (
        len(bs) == 10
        and bs[:2].isdigit()
        and bs[2].isalpha()
        and bs[2].isascii()
        and bs[3] == "-"
        and bs[4:7].isdigit()
        and bs[7] == "."
        and bs[8:].isdigit()
    )
    if not ok:
        raise ValueError("Biển số không hợp lệ")
    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0  # số xe ưu tiên vừa gọi liên tiếp
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)  # các xe vừa gọi, mới nhất ở cuối

    def _co_xe_trong_hang(self, hang, bien_so):
        current = hang.head
        while current is not None:
            if current.value == bien_so:
                return True
            current = current.next
        return False

    def xe_den(self, bien_so_text, pin_text):
        bs = chuan_hoa_bien_so(bien_so_text)

        # Kiểm tra pin là số nguyên 0-100
        if isinstance(pin_text, bool) or isinstance(pin_text, float):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        try:
            pin = int(pin_text.strip()) if isinstance(pin_text, str) else int(pin_text)
        except (ValueError, TypeError):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")
        if not (0 <= pin <= 100):
            raise ValueError("Pin phải là số nguyên từ 0 đến 100")

        # Kiểm tra trùng xe ở cả 2 hàng
        if self._co_xe_trong_hang(self.hang_uu_tien, bs) or self._co_xe_trong_hang(
            self.hang_thuong, bs
        ):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bs)
            return ("uu_tien", bs)
        self.hang_thuong.enqueue(bs)
        return ("thuong", bs)

    def goi_xe(self):
        if self.hang_uu_tien.size() == 0 and self.hang_thuong.size() == 0:
            return None

        uu_tien_co_xe = self.hang_uu_tien.size() > 0
        thuong_co_xe = self.hang_thuong.size() > 0

        if uu_tien_co_xe and (
            self._lien_tiep < TOI_DA_UU_TIEN_LIEN_TIEP or not thuong_co_xe
        ):
            bs = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1
        else:
            bs = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        self.gan_day.append(bs)
        return bs

    def roi_hang(self, bien_so_text):
        bs = chuan_hoa_bien_so(bien_so_text)
        if self.hang_uu_tien.roi_hang(bs):
            return True
        return self.hang_thuong.roi_hang(bs)

    def so_xe_cho(self):
        return (self.hang_uu_tien.size(), self.hang_thuong.size())
