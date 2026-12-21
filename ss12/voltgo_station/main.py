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


def lay_ds(hang):
    """Lấy danh sách biển số từ LinkedQueue (từ head đến tail)."""
    kq = []
    current = hang.head
    while current is not None:
        kq.append(current.value)
        current = current.next
    return kq


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()

    print(MENU)
    print()

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()

        try:
            if chon == "0":
                print("Tạm biệt!")
                break

            elif chon == "1":
                bien_so_text = input("Biển số: ")
                pin_text = input("Phần trăm pin: ")
                loai, bs = tram.xe_den(bien_so_text, pin_text)
                ten_hang = "ưu tiên" if loai == "uu_tien" else "thường"
                print(f"Đã xếp {bs} vào hàng {ten_hang}.")

            elif chon == "2":
                bs = tram.goi_xe()
                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif chon == "3":
                bien_so_text = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so_text)
                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    raise ValueError("Không tìm thấy xe trong hàng chờ")

            elif chon == "4":
                so_ut, so_th = tram.so_xe_cho()
                print(f"Ưu tiên ({so_ut}): {noi(lay_ds(tram.hang_uu_tien))}")
                print(f"Thường ({so_th}): {noi(lay_ds(tram.hang_thuong))}")
                print(f"Vừa gọi: {noi(list(tram.gan_day))}")

            elif chon == "5":
                bien_so_text = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so_text)
                lich.dat_lich(bs)
                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "6":
                bien_so_text = input("Biển số: ")
                bs = chuan_hoa_bien_so(bien_so_text)
                kq = lich.huy_lich(bs)
                if kq is False:
                    print("Lỗi: Không có lịch của xe này")
                else:
                    print(f"Đã huỷ lịch của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "7":
                bs = lich.hoan_tac()
                if bs is None or bs is False:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "8":
                bs = lich.lam_lai()
                if bs is None or bs is False:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif chon == "9":
                raw_kwh = input("Số kWh: ").strip()
                try:
                    kwh = int(raw_kwh)
                except ValueError:
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                if not (1 <= kwh <= 200):
                    raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
                tien = tien_sac(kwh)
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien)}đ")

            elif chon == "10":
                cac_n = [20000, 40000, 80000]
                ket_qua = do_goi_het(cac_n)
                print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                for n, ms_list, ms_linked, ms_deque in ket_qua:
                    print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")

            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")

        except ValueError as e:
            print(f"Lỗi: {e}")
        except Exception as e:
            print(f"Lỗi: {e}")

        print()


if __name__ == "__main__":
    main()
