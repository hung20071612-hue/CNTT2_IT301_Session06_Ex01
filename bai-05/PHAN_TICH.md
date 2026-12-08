# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê gần nhất | Số giao dịch `k` (`int` nhập dạng `str`) | In `k` giao dịch mới nhất trước theo dạng `<mã> \| <nội dung> \| <+/-tiền>` | `k <= 0` hoặc không phải số nguyên -> `Lỗi: Số giao dịch phải là số nguyên dương`; `k` lớn hơn số giao dịch -> in tất cả; lịch sử rỗng -> không in gì |
| 2. Ghi giao dịch | Nội dung (`str`), số tiền (`int` khác 0 nhập dạng `str`, có thể có `+` hoặc `-`) | Thêm vào cuối lịch sử với mã `MB006`... và in `Đã ghi <mã>: <+/-tiền>.` | Nội dung trống/toàn khoảng trắng -> `Lỗi: Nội dung không được để trống`; tiền là `0`, `-0`, số thực, chữ hoặc chỉ có dấu -> `Lỗi: Số tiền phải là số nguyên khác 0 (âm là tiền ra)` |
| 3. Quan sát dung lượng list | Số phần tử `n` (`int` từ 1 đến 100 nhập dạng `str`) | Bảng `số phần tử \| getsizeof (byte)` tại lúc bắt đầu và mỗi khi dung lượng đổi | `n` ngoài 1–100 hoặc không phải số nguyên -> `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100` |
| 4. Đo bản cũ và bản mới | Chọn `4` (`str`) | Bảng `n \| insert(0) (ms) \| đọc từ cuối (ms)` cho `n = 20000, 40000, 80000` | Chạy nhanh, không lỗi |
| 5. Thoát | Chọn `5` (`str`) | `Cảm ơn quý khách đã sử dụng MB Bank!` | Nhập ngoài 1–5 -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

Khởi tạo `txs = make_txs()`. Lặp vô hạn để in menu 5 chức năng và đọc lựa chọn của người dùng:
- Chọn `1`: đọc `k`, kiểm tra số nguyên dương, gọi `latest_first(txs, k)` rồi in từng giao dịch mới nhất trước.
- Chọn `2`: đọc nội dung và số tiền, gọi `add_tx(txs, noi_dung, so_tien)` để kiểm tra và ghi giao dịch mới, hoặc bắt lỗi `ValueError` để in `Lỗi: <thông báo>`.
- Chọn `3`: đọc `n`, kiểm tra số nguyên từ `1` đến `100`, gọi `capacity_steps(n)` và in bảng từng mốc dung lượng.
- Chọn `4`: gọi `benchmark(SIZES)` và in bảng thời gian chạy của hai cách.
- Chọn `5`: in `Cảm ơn quý khách đã sử dụng MB Bank!` và thoát vòng lặp; nhập khác 1–5 thì báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. insert(0) và đọc từ cuối

Khi `statement_slow` dựng sao kê $n$ giao dịch bằng `insert(0, tx)`, mỗi lần chèn giao dịch thứ $k$ vào đầu danh sách thì toàn bộ $k$ phần tử đang có đều phải dịch sang phải 1 vị trí, nên tổng số lượt dịch tham chiếu là $0 + 1 + \dots + (n - 1) = \frac{n(n - 1)}{2}$ lượt (độ phức tạp thời gian $O(n^2)$). Trong khi đó, `latest_first` đọc theo chỉ số lùi từ cuối danh sách và dùng `append` nên không dịch phần tử nào, đạt thời gian $O(n)$.

Phiên bản Python, máy đo: Python 3.10.16

| n | insert(0) (ms) | Đọc từ cuối (ms) |
|---|---|---|
| 20.000 | 86.46 | 3.82 |
| 40.000 | 357.09 | 5.94 |
| 80.000 | 1395.58 | 15.84 |

Khi $n$ tăng gấp đôi (từ 20.000 lên 40.000 rồi 80.000), thời gian chạy của `insert(0)` tăng xấp xỉ **4 lần** mỗi nấc ($O(n^2)$), còn thời gian đọc từ cuối chỉ tăng khoảng **2 lần** mỗi nấc ($O(n)$).

## 4. Mốc dung lượng list (n = 40)

| Số phần tử | getsizeof (byte) | Tăng thêm |
|---|---|---|
| 0 | 56 | — |
| 1 | 88 | +32 byte (thêm 4 chỗ) |
| 5 | 120 | +32 byte (thêm 4 chỗ) |
| 9 | 184 | +64 byte (thêm 8 chỗ) |
| 17 | 248 | +64 byte (thêm 8 chỗ) |
| 25 | 312 | +64 byte (thêm 8 chỗ) |
| 33 | 376 | +64 byte (thêm 8 chỗ) |

Vì sao append tính trung bình vẫn nhanh: Mỗi lần hết chỗ, `list` của Python không xin thêm từng ô lẻ mà cấp phát dư ra một khoảng bộ nhớ lớn hơn theo tỉ lệ (khoảng 12.5% cộng thêm vài ô), sau đó chép toàn bộ tham chiếu sang vùng nhớ mới. Nhờ khoảng trống dự trữ đó, rất nhiều lần `append` tiếp theo chỉ việc ghi thẳng vào ô trống có sẵn với chi phí $O(1)$ thực sự, nên chia đều cho $n$ lần thêm thì chi phí trung bình (khấu hao) của mỗi lần `append` vẫn là $O(1)$.