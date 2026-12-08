"""Chương trình menu dòng lệnh sao kê MB Bank. Chạy: python main.py"""
import sys
from sao_ke import make_txs, money, add_tx, latest_first, capacity_steps, benchmark

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== MB BANK - SAO KÊ TÀI KHOẢN =====")
    print("1. Xem sao kê gần nhất")
    print("2. Ghi giao dịch")
    print("3. Quan sát dung lượng list")
    print("4. Đo bản cũ và bản mới")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    txs = make_txs()
    while True:
        show_menu()
        chon = input("Chọn chức năng (1-5): ").strip()
        if chon == "1":
            nhap_k = input("Số giao dịch: ").strip()
            if not nhap_k.isdigit() or int(nhap_k) <= 0:
                print("Lỗi: Số giao dịch phải là số nguyên dương")
                continue
            ds_sao_ke = latest_first(txs, int(nhap_k))
            for gd in ds_sao_ke:
                print(f"{gd[0]} | {gd[1]} | {money(gd[2])}")
        elif chon == "2":
            noi_dung = input("Nội dung: ")
            so_tien = input("Số tiền (âm là tiền ra): ")
            try:
                gd = add_tx(txs, noi_dung, so_tien)
                print(f"Đã ghi {gd[0]}: {money(gd[2])}.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif chon == "3":
            nhap_n = input("Số phần tử (1-100): ").strip()
            if not nhap_n.isdigit() or not (1 <= int(nhap_n) <= 100):
                print("Lỗi: Số phần tử phải là số nguyên từ 1 đến 100")
                continue
            print("số phần tử | getsizeof (byte)")
            for so_pt, dung_luong in capacity_steps(int(nhap_n)):
                print(f"{so_pt} | {dung_luong}")
        elif chon == "4":
            print("n | insert(0) (ms) | đọc từ cuối (ms)")
            for n, ms_cu, ms_moi in benchmark(SIZES):
                print(f"{n} | {ms_cu:.2f} | {ms_moi:.2f}")
        elif chon == "5":
            print("Cảm ơn quý khách đã sử dụng MB Bank!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()