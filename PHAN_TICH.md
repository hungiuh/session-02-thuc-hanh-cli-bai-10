# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 Xem top k | k nguyên dương | Danh sách hạng; ít hơn k thì hết danh sách | k sai |
| 2 Cập nhật điểm | Tên, điểm trận | Điểm mới và hạng mới | Tên không có; điểm ngoài -100..100 |
| 3 Tra cứu hạng | Tên | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | Tên không có |
| 4 Benchmark | sizes cố định | Bảng ms cũ/mới | Không có |
| 5 Thoát | Không có | `Đã khóa bảng xếp hạng. GG!` | Menu sai |

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| top_slow | Sao danh sách, lặp chọn điểm lớn nhất và pop | O(k*n) trong trường hợp top k; sort bằng lựa chọn lặp | O(n²) nếu k≈n |
| rank_slow | Gọi top_slow rồi duyệt toàn bảng tìm tên | Dựng n phần tử và tìm hạng | O(n²) |

## 3. Thiết kế bản mới; bằng điểm

`top_fast` dùng `sorted(players, key=lambda player: -player[1])`; Python stable nên phần tử bằng điểm giữ thứ tự trong danh sách đăng ký. `rank_fast` tìm điểm người chơi rồi duyệt một lượt: cộng hạng khi điểm cao hơn hoặc cùng điểm nhưng đăng ký trước.

## 4. Big-O và số đo

Phiên bản Python, máy đo:

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 4.486 | 0.052 |
| 1.000 | 19.083 | 0.237 |
| 2.000 | 99.022 | 0.235 |

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 35.979 ms |
| Đã xếp | 2.854 ms |
| Xếp ngược | 2.424 ms |
| Đã xếp, đảo 1% | 6.395 ms |

Tính ổn định và Timsort: tính ổn định bảo toàn thứ tự tương đối của phần tử có khóa bằng nhau. Với `top_fast`, ổn định của `sorted` bảo đảm người đăng ký trước xếp trước khi bằng điểm. Timsort tìm/run đã xếp và merge chúng; dữ liệu gần như đã xếp cần ít run/so sánh nên nhanh.

Nguồn đã đọc:

1. Python Docs: https://docs.python.org/3/library/functions.html#sorted
2. CPython: https://github.com/python/cpython/blob/main/Objects/listsort.txt
