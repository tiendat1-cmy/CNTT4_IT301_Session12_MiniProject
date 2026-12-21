# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- Họ tên: Nguyễn Tiến Đạt
- Lớp: B25DTCN304
- Link repository: (dán link github)
- Môi trường đo (CPU, hệ điều hành) và phiên bản Python: Windows, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng                                | Cấu trúc sử dụng              | Thao tác chính và Big-O          | Lý do lựa chọn                                                                 | Phương án đã loại và lý do                                                   |
| ---------------------------------------- | ----------------------------- | -------------------------------- | ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------- |
| Hàng xe chờ (FR-01, FR-05)               | LinkedQueue (hai hàng riêng)  | enqueue O(1), dequeue O(1)       | Xe đến trước được phục vụ trước (FIFO), thêm ở đuôi và lấy ở đầu đều nhanh     | list, vì `pop(0)` phải dồn lại toàn bộ phần tử phía sau nên tốn O(n)         |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | 2 LinkedQueue và một biến đếm | kiểm tra biến đếm + dequeue O(1) | Cài đặt đơn giản: gọi đủ 3 xe ưu tiên thì gọi 1 xe thường rồi đặt lại biến đếm | Một deque dùng chung, vì phải chèn xe vào giữa hàng, tốn O(n) và khó quản lý |
| Xe rời hàng chờ (FR-07)                  | LinkedQueue.roi_hang          | duyệt danh sách, O(n)            | Dừng ở node hiện tại, kiểm tra node kế tiếp rồi nối bỏ qua node đó             | heap, vì việc xóa một phần tử ở giữa rất rắc rối                             |
| Lịch sạc có Hoàn tác / Làm lại (FR-03)   | list và 2 LinkedStack         | push/pop O(1), ds_lich O(n)      | Cơ chế LIFO của stack khớp với undo/redo                                       | Sao chép toàn bộ list sau mỗi thao tác, rất tốn bộ nhớ                       |
| Danh sách 5 xe vừa được gọi (FR-06)      | deque(maxlen=5)               | append O(1)                      | Khi đầy, deque tự loại phần tử cũ nhất nên không phải viết thêm code           | list, vì phải tự kiểm tra `len` rồi `pop(0)`                                 |
| Tính tiền theo bậc (FR-08)               | Đệ quy trên `bang_gia`        | O(k), k là số bậc giá            | Đề bài yêu cầu dùng đệ quy, không cho dùng vòng lặp                            | Vòng `for`, vì trái với yêu cầu của đề                                       |

## 2. Độ phức tạp của các phương thức

| Phương thức                     | Big-O (trường hợp xấu nhất) | Giải thích (một câu)                                                 |
| ------------------------------- | --------------------------- | -------------------------------------------------------------------- |
| LinkedQueue.enqueue             | O(1)                        | Đã giữ sẵn con trỏ tail nên chỉ cần nối thêm node vào cuối.          |
| LinkedQueue.dequeue             | O(1)                        | Chỉ cần bỏ node ở head, không phải duyệt qua các node khác.          |
| LinkedQueue.roi_hang            | O(n)                        | Trường hợp xấu nhất phải đi qua cả n node mới tìm thấy xe cần xóa.   |
| LichSac.huy_lich                | O(n)                        | Phải tìm phần tử trong list rồi xóa, các phần tử sau bị dịch chuyển. |
| LichSac.hoan_tac (thao tác hủy) | O(n)                        | Lấy từ stack chỉ O(1), nhưng chèn lại vào list thì mất O(n).         |
| TramSac.xe_den                  | O(n)                        | Phải duyệt cả hai hàng để kiểm tra biển số có bị trùng hay không.    |
| TramSac.goi_xe                  | O(1)                        | Chỉ gồm kiểm tra kích thước, cập nhật biến đếm, dequeue và append.   |

## 3. Kết quả đo hiệu năng (chức năng 10, đo trên máy cá nhân)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 35.8 | 6.0 | 1.5
40000 | 159.3 | 22.8 | 5.0
80000 | 685.1 | 28.5 | 4.3
```

Nhận xét: Khi n tăng gấp đôi, thời gian của `list.pop(0)` tăng khoảng 4 lần, đúng với độ phức tạp tổng thể O(n²) khi lấy n phần tử ra khỏi đầu list. Ngược lại, LinkedQueue và deque chỉ tăng khoảng 2 lần, phù hợp với O(n) cho cả n lần thao tác. Vì vậy VoltGo nên dùng LinkedQueue hoặc deque; deque nhỉnh hơn một chút vì được cài đặt bằng C.

## 4. Phân tích mã do AI sinh ra (ai_thong_ke.py)

| Hàm              | Đúng/Sai so với yêu cầu | Big-O | Giải thích                                                                                                               |
| ---------------- | ----------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------ |
| ai_tong_kwh      | Đúng                    | O(n)  | Chỉ cộng dồn qua một lượt duyệt, có thể dùng được.                                                                       |
| ai_bo_phien_xong | Sai                     | O(n²) | Vừa duyệt vừa `remove` làm thay đổi list gốc, đồng thời bỏ sót phần tử khi có hai phiên đã xong nằm liền kề nhau.        |
| ai_dem_luot      | Đúng nhưng chậm         | O(n²) | Gọi `count` và tạo list ngay trong vòng lặp nên bị lặp lại nhiều lần; nên chuyển sang dùng dict để đếm, giảm xuống O(n). |
