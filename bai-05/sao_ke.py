"""Nghiệp vụ sao kê tài khoản trên ứng dụng MB Bank.

Lịch sử giao dịch là list, cũ trước mới sau; mỗi giao dịch là [mã, nội dung, số tiền] (số tiền âm là tiền ra).
Sao kê hiển thị mới nhất trước.
"""
import sys
import timeit

SAMPLE = [
    ["MB001", "Lương tháng 10", 15000000], ["MB002", "Tiền điện", -650000], ["MB003", "Chuyển khoản cho mẹ", -2000000],
    ["MB004", "Hoàn tiền Shopee", 120000], ["MB005", "Tiền nhà", -4500000],
]


def make_txs():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return [t[:] for t in SAMPLE]


def make_big_txs(n):
    """Có sẵn. Lịch sử giả lập n giao dịch."""
    return [[f"MB{k + 1:06d}", "Giao dịch", (k % 7 - 3) * 10000] for k in range(n)]


def money(amount):
    """Có sẵn. -650000 -> "-650.000đ", 120000 -> "+120.000đ"."""
    return ("+" if amount > 0 else "-") + f"{abs(amount):,}".replace(",", ".") + "đ"


def statement_slow(txs):
    """Có sẵn. Bản cũ: list mọi giao dịch, mới nhất trước, dựng bằng insert(0, ...)."""
    result = []
    for tx in txs:
        result.insert(0, tx)
    return result


def add_tx(txs, content, amount_text):
    """Ghi giao dịch vào cuối, mã "MB" + số thứ tự 3 chữ số (ít nhất). Lỗi (lịch sử giữ nguyên):
    "Nội dung không được để trống", "Số tiền phải là số nguyên khác 0 (âm là tiền ra)"."""
    noi_dung = content.strip()
    if noi_dung == "":
        raise ValueError("Nội dung không được để trống")

    chuoi_tien = amount_text.strip()
    try:
        so_tien = int(chuoi_tien)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    if so_tien == 0:
        raise ValueError("Số tiền phải là số nguyên khác 0 (âm là tiền ra)")

    ma_gd = f"MB{len(txs) + 1:03d}"
    gd_moi = [ma_gd, noi_dung, so_tien]
    txs.append(gd_moi)
    return gd_moi


def latest_first(txs, k):
    """List k giao dịch gần nhất, mới nhất trước (k lớn hơn số giao dịch thì trả tất cả). Đọc theo chỉ số từ cuối, dùng append;
    không dùng insert, reverse, [::-1], reversed. Không làm đổi txs."""
    if k <= 0 or len(txs) == 0:
        return []

    ket_qua = []
    vi_tri_dung = len(txs) - k - 1
    if vi_tri_dung < -1:
        vi_tri_dung = -1

    for i in range(len(txs) - 1, vi_tri_dung, -1):
        ket_qua.append(txs[i])
    return ket_qua


def capacity_steps(n):
    """Thêm lần lượt n phần tử (số 0) vào một list rỗng; trả về list bộ (số phần tử, sys.getsizeof) tại lúc bắt đầu
    và mỗi khi getsizeof thay đổi (tức là list vừa chuyển sang vùng nhớ lớn hơn)."""
    ds = []
    cac_moc = [(0, sys.getsizeof(ds))]
    for _ in range(n):
        ds.append(0)
        dung_luong = sys.getsizeof(ds)
        if dung_luong != cac_moc[-1][1]:
            cac_moc.append((len(ds), dung_luong))
    return cac_moc


def benchmark(sizes, number=3):
    """Với từng n trong sizes, trên make_big_txs(n): đo bằng timeit một lần statement_slow và một lần latest_first(txs, n) (ms).
    Trả về list bộ (n, ms bản cũ, ms bản mới)."""
    ket_qua = []
    for n in sizes:
        du_lieu = make_big_txs(n)
        ms_cu = timeit.timeit(lambda: statement_slow(du_lieu), number=number) / number * 1000
        ms_moi = timeit.timeit(lambda: latest_first(du_lieu, n), number=number) / number * 1000
        ket_qua.append((n, ms_cu, ms_moi))
    return ket_qua