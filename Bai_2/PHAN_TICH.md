# Đề xuất và phân tích giải pháp: bảng giờ toàn mạng

## 1. Input / Output

| Hàm                  | Đầu vào (kiểu dữ liệu)                                | Trả về khi hợp lệ                                            | Trả về trong các bẫy                                                 |
| -------------------- | ----------------------------------------------------- | ------------------------------------------------------------ | -------------------------------------------------------------------- |
| `merge_schedules_v1` | `schedules`: list chứa các list tuple `(giờ, mã bến)` | List mới chứa tất cả chuyến đã sắp xếp theo giờ              | Không có bến hoặc không có chuyến thì trả về `[]`                    |
| `merge_schedules_v2` | `schedules`: list chứa các list tuple `(giờ, mã bến)` | List mới chứa tất cả chuyến đã sắp xếp theo giờ              | Không có bến hoặc không có chuyến thì trả về `[]`                    |
| `network_board`      | `schedules`: list chứa các list tuple `(giờ, mã bến)` | Chuỗi thông báo tổng số chuyến, chuyến sớm nhất và muộn nhất | Không có bến: `"Không có bến"`; không có chuyến: `"Không có chuyến"` |

## 2. Giải pháp 1: ý tưởng, minh họa, giải thuật từng bước

### Ý tưởng

Giải pháp 1 sử dụng phương pháp gộp lần lượt từng lịch bến. Lấy lịch của bến đầu tiên làm kết quả ban đầu, sau đó lần lượt sử dụng hàm `merge()` để gộp lịch của các bến tiếp theo vào kết quả.

Mỗi lần gộp đều tạo ra một danh sách mới đã được sắp xếp theo giờ khởi hành.

### Minh họa

Có 3 bến:

- Bến 1: `05:30 MĐ`, `09:15 MĐ`
- Bến 2: `05:30 MT`, `13:00 MT`
- Bến 3: `07:00 AS`, `22:00 AS`

Lần gộp thứ nhất:

```text
merge(Bến 1, Bến 2)

05:30 MĐ
05:30 MT
09:15 MĐ
13:00 MT
```

Lần gộp thứ hai:

```text
merge(Kết quả lần 1, Bến 3)

05:30 MĐ
05:30 MT
07:00 AS
09:15 MĐ
13:00 MT
22:00 AS
```

### Giải thuật từng bước

- B1: Kiểm tra danh sách `schedules`. Nếu không có bến thì trả về danh sách rỗng.
- B2: Sao chép lịch của bến đầu tiên vào biến `result`.
- B3: Duyệt các bến còn lại từ vị trí thứ hai.
- B4: Gọi `merge(result, schedules[i])` để gộp hai danh sách đã sắp xếp.
- B5: Gán kết quả gộp vào biến `result`.
- B6: Sau khi duyệt hết các bến, trả về `result`.

### Độ phức tạp

Với `k` bến, mỗi bến có `m` chuyến:

Số phần tử được tạo qua các lần gọi `merge()`:

```text
m × (2 + 3 + 4 + ... + k)
```

Công thức:

\[
m\left(\frac{k(k+1)}{2}-1\right)
\]

Độ phức tạp thời gian:

\[
O(mk^2)
\]

## 3. Giải pháp 2: ý tưởng, minh họa, giải thuật từng bước

### Ý tưởng

Giải pháp 2 sử dụng phương pháp gộp từng cặp lịch theo nhiều vòng. Thay vì gộp lần lượt vào một danh sách ngày càng lớn, giải pháp này chia các lịch thành từng cặp liền kề rồi gộp chúng lại.

Nếu số lượng lịch trong một vòng là số lẻ, lịch cuối cùng được giữ lại để tham gia vòng tiếp theo.

### Minh họa

Có 3 bến:

- Bến 1: `05:30 MĐ`, `09:15 MĐ`
- Bến 2: `05:30 MT`, `13:00 MT`
- Bến 3: `07:00 AS`, `22:00 AS`

Vòng 1:

```text
Gộp Bến 1 và Bến 2:

05:30 MĐ
05:30 MT
09:15 MĐ
13:00 MT

Bến 3 được giữ lại vì không có cặp.
```

Vòng 2:

```text
Gộp kết quả vòng 1 và Bến 3:

05:30 MĐ
05:30 MT
07:00 AS
09:15 MĐ
13:00 MT
22:00 AS
```

### Giải thuật từng bước

- B1: Kiểm tra `schedules`. Nếu không có bến thì trả về danh sách rỗng.
- B2: Sao chép lịch của từng bến vào danh sách `current`.
- B3: Kiểm tra số lượng lịch trong `current`. Nếu còn nhiều hơn một lịch thì tiếp tục gộp.
- B4: Tạo danh sách `merged` để lưu kết quả của vòng hiện tại.
- B5: Duyệt từng cặp lịch liền kề và gọi `merge()` để gộp.
- B6: Nếu số lượng lịch là số lẻ thì giữ lại lịch cuối cùng.
- B7: Gán `merged` cho `current` để chuyển sang vòng tiếp theo.
- B8: Khi chỉ còn một lịch, trả về lịch đó.

### Độ phức tạp

Mỗi vòng gộp xử lý tối đa `k × m` chuyến. Số vòng gộp xấp xỉ `log₂(k)`.

Độ phức tạp thời gian:

\[
O(km\log k)
\]

## 4. Số phần tử được chép và số đo

Với `m = 200` chuyến mỗi bến:

- Giải pháp 1: tổng số phần tử được tạo qua các lần gọi `merge()` là:

\[
200\left(\frac{k(k+1)}{2}-1\right)
\]

- Giải pháp 2: với số bến là lũy thừa của 2, mỗi chuyến được gộp qua `log₂(k)` vòng:

\[
200 \times k \times \log_2(k)
\]

| k bến | Giải pháp 1 (đếm) | Giải pháp 2 (đếm) | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
| ----: | ----------------: | ----------------: | ---------------: | ---------------: |
|    16 |            27.000 |            12.800 |   [điền kết quả] |   [điền kết quả] |
|    64 |           415.800 |            76.800 |   [điền kết quả] |   [điền kết quả] |
|   256 |         6.579.000 |           409.600 |   [điền kết quả] |   [điền kết quả] |
|   512 |        26.265.400 |           921.600 |   [điền kết quả] |   [điền kết quả] |

_Lưu ý: Số phần tử trên là số phần tử được đưa vào danh sách kết quả qua các lần gọi `merge()`. Không tính thao tác sao chép danh sách ban đầu hoặc thao tác giữ lại nhóm lẻ._

**Phiên bản Python, máy đo:**

- Python: 3.14.5
- Hệ điều hành: Windows 11
- CPU: [điền tên CPU]
- Thời gian đo: [điền kết quả thực tế sau khi chạy `timeit`]

## 5. Quy định cùng giờ

Hàm `merge()` được cung cấp có điều kiện:

```python
if left[i][0] <= right[j][0]:
```

Khi hai chuyến có cùng giờ, phần tử ở danh sách `left` được đưa vào kết quả trước.

Cả hai giải pháp đều giữ nguyên thứ tự bến ban đầu:

- Giải pháp 1 gộp kết quả của các bến trước với bến tiếp theo.
- Giải pháp 2 chỉ gộp các nhóm bến liền kề, giữ nguyên thứ tự nhóm từ trái sang phải.

Ví dụ, khi Bến 1 và Bến 2 có chuyến cùng giờ, chuyến của Bến 1 được xếp trước chuyến của Bến 2.

Trong giải pháp 2, không được tùy ý gộp Bến 1 với Bến 3 trước Bến 2 vì có thể làm mất quy tắc thứ tự bến khi giờ khởi hành bằng nhau.

## 6. So sánh theo 5 tiêu chí

| Tiêu chí           | Giải pháp 1                                    | Giải pháp 2                            |
| ------------------ | ---------------------------------------------- | -------------------------------------- |
| Thời gian (Big-O)  | `O(mk²)`                                       | `O(km log k)`                          |
| Bộ nhớ phụ (Big-O) | `O(km)`                                        | `O(km)`                                |
| Kết quả đo         | Số phần tử phải gộp tăng nhanh khi số bến tăng | Số phần tử phải gộp ít hơn đáng kể     |
| Dễ đọc, dễ bảo trì | Dễ hiểu, vòng lặp đơn giản                     | Có thêm bước chia cặp và xử lý nhóm lẻ |
| Phù hợp bối cảnh   | Phù hợp mạng lưới ít bến                       | Phù hợp mạng lưới có hàng trăm bến     |

## 7. Lựa chọn và lý do

Chọn giải pháp 2 (`merge_schedules_v2`) để sử dụng trong hàm `network_board()`.

Lý do:

- Có độ phức tạp thời gian thấp hơn giải pháp 1.
- Giảm đáng kể số phần tử phải gộp khi số lượng bến tăng.
- Giữ được thứ tự các bến khi có chuyến trùng giờ.
- Phù hợp với yêu cầu xử lý 512 bến, mỗi bến có 200 chuyến.
- Không làm thay đổi dữ liệu lịch ban đầu.

Nếu nối tất cả lịch thành một danh sách rồi tự cài đặt Merge Sort, độ phức tạp sẽ là `O(N log N)`, với `N = k × m`. Cách này cũng có thể đạt hiệu quả tốt, nhưng cần thêm bước nối danh sách và cài đặt thuật toán sắp xếp tổng thể. Giải pháp 2 tận dụng trực tiếp hàm `merge()` đã được cung cấp và giữ được thứ tự ưu tiên giữa các bến.

## 8. Chạy tay ba bến

Dữ liệu đầu vào:

```python
schedules = [
    [("05:30", "MĐ"), ("09:15", "MĐ")],
    [("05:30", "MT"), ("13:00", "MT")],
    [("07:00", "AS"), ("22:00", "AS")]
]
```

### Giải pháp 1

Lần gọi thứ nhất:

```python
merge(schedules[0], schedules[1])
```

Kết quả:

```python
[
    ("05:30", "MĐ"),
    ("05:30", "MT"),
    ("09:15", "MĐ"),
    ("13:00", "MT")
]
```

Lần gọi thứ hai:

```python
merge(result, schedules[2])
```

Kết quả cuối cùng:

```python
[
    ("05:30", "MĐ"),
    ("05:30", "MT"),
    ("07:00", "AS"),
    ("09:15", "MĐ"),
    ("13:00", "MT"),
    ("22:00", "AS")
]
```

### Giải pháp 2

Vòng 1:

```python
merge(schedules[0], schedules[1])
```

Kết quả:

```python
[
    ("05:30", "MĐ"),
    ("05:30", "MT"),
    ("09:15", "MĐ"),
    ("13:00", "MT")
]
```

Bến thứ ba được giữ lại vì số lượng lịch là số lẻ.

Vòng 2:

```python
merge(result, schedules[2])
```

Kết quả cuối cùng:

```python
[
    ("05:30", "MĐ"),
    ("05:30", "MT"),
    ("07:00", "AS"),
    ("09:15", "MĐ"),
    ("13:00", "MT"),
    ("22:00", "AS")
]
```

Hai giải pháp cho kết quả giống nhau và đều giữ đúng thứ tự ưu tiên của các bến khi có chuyến trùng giờ.
