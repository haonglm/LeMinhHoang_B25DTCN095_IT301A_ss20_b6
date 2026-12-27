# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| `1. Xem danh sách ưu tiên` | Không nhập thêm | In từng dòng `<stt>. <mã> <tên> \| <hạng> \| <điểm> điểm \| <giờ>` theo thứ tự ưu tiên | Danh sách trống -> `Danh sách chờ đang trống`; không sửa `waitlist` gốc |
| `2. Thêm hành khách chờ` | `str` (`code`, `name`, `tier_text`, `points_text`, `time_text`) | `Đã thêm <mã>` (thêm vào cuối `waitlist`, kiểm tra lỗi theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ) | Mã sai -> `Lỗi: Mã hành khách phải có dạng VN và 4 chữ số`; mã trùng -> `Lỗi: Hành khách đã trong danh sách chờ: <mã>`; tên trống -> `Lỗi: Tên hành khách không được để trống`; hạng sai -> `Lỗi: Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường`; điểm sai -> `Lỗi: Điểm tích lũy phải là số nguyên từ 0 đến 10000000`; giờ sai -> `Lỗi: Giờ check-in phải có dạng HH:MM` |
| `3. Cấp ghế Thương gia` | `str` (`seats_text` là số nguyên `1..n`) | In `Được nâng hạng:`, danh sách `k` người được cấp, và `Còn <n> hành khách chờ`; xóa `k` người khỏi `waitlist`, người còn lại giữ thứ tự đăng ký | Danh sách trống -> `Lỗi: Danh sách chờ đang trống`; số ghế sai hoặc ngoài khoảng -> `Lỗi: Số ghế phải từ 1 đến <n>` |
| `4. Thoát` | `str` (`"4"`) | `Tạm biệt!` rồi thoát vòng lặp | Chọn sai menu -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

---

## 2. Luồng chương trình

1. Khởi tạo `waitlist = make_waitlist()` (7 hành khách mẫu) và lặp menu chính `1..4` trong `main()`.
2. Với lựa chọn `1`: gọi `priority_list(waitlist)` (tạo list mới, không sửa `waitlist`); nếu rỗng in `Danh sách chờ đang trống`, ngược lại gọi `show_rows(rows)`.
3. Với lựa chọn `2`: đọc 5 chuỗi thông tin, gọi `add_passenger(...)` trong khối `try/except ValueError` để kiểm tra đúng thứ tự và thêm vào cuối danh sách chờ.
4. Với lựa chọn `3`: đọc `seats_text`, gọi `upgrade(waitlist, seats_text)` trong `try/except ValueError` để lấy `k` người đầu danh sách ưu tiên, xóa họ khỏi `waitlist` (giữ thứ tự đăng ký của người còn lại), in kết quả và số người chờ còn lại.
5. Với lựa chọn `4`: in `Tạm biệt!` và thoát vòng lặp; nhập khác `1..4` in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

---

## 3. Khóa tuple, chạy tay

Hàm `priority_list` dùng một lần `sorted()` với khóa tuple:

```python
key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0])
```

Python so sánh hai tuple từ trái sang phải:

- `TIER_RANK[r[2]]`: hạng thẻ tăng dần theo độ ưu tiên (Bạch kim: 0, Vàng: 1, Titan: 2, Bạc: 3, Thường: 4).
- `-r[3]`: đổi dấu điểm tích lũy để điểm cao hơn có giá trị nhỏ hơn và đứng trước.
- `r[4]`: giờ check-in `"HH:MM"` tăng dần (sớm trước).
- `r[0]`: mã hành khách tăng dần (mã nhỏ trước).

### Chạy tay trên 7 hành khách mẫu (`make_waitlist()`):

| Mã | Tên | Hạng | Điểm | Giờ | Khóa tuple | Hạng ưu tiên |
|---|---|---|---:|---|---|---:|
| VN1003 | Chi | Bạch kim | 150000 | 07:20 | `(0, -150000, "07:20", "VN1003")` | 1 |
| VN1007 | Khánh | Vàng | 120000 | 07:05 | `(1, -120000, "07:05", "VN1007")` | 2 |
| VN1004 | Dũng | Vàng | 88000 | 06:30 | `(1, -88000, "06:30", "VN1004")` | 3 |
| VN1002 | Bình | Vàng | 88000 | 06:55 | `(1, -88000, "06:55", "VN1002")` | 4 |
| VN1005 | Giang | Titan | 61000 | 06:10 | `(2, -61000, "06:10", "VN1005")` | 5 |
| VN1001 | An | Bạc | 52000 | 06:40 | `(3, -52000, "06:40", "VN1001")` | 6 |
| VN1006 | Hà | Thường | 0 | 06:05 | `(4, 0, "06:05", "VN1006")` | 7 |

---

## 4. Hai cách làm sai và kết quả sai

### Cách sai 1 — So tên hạng thẻ như chuỗi (không dùng `TIER_RANK`)

Python so sánh theo bảng mã Unicode của ký tự, nên "Bạc" đứng trên "Bạch kim" và "Thường" đứng trên "Vàng".

Trên 7 hành khách mẫu, thứ tự sai thành:

```text
VN1001 (Bạc)
-> VN1003 (Bạch kim)
-> VN1006 (Thường)
-> VN1005 (Titan)
-> VN1007 (Vàng)
-> VN1004 (Vàng)
-> VN1002 (Vàng)
```

### Cách sai 2 — Dùng khóa `(hạng, điểm, giờ)` kèm `reverse=True`

`reverse=True` đảo ngược mọi thành phần trong tuple, làm cả hạng thẻ (nếu dùng `TIER_RANK`) lẫn giờ check-in bị đảo ngược: Thường bị đẩy lên đầu, và trong cùng hạng Vàng cùng 88000 điểm thì VN1002 (06:55) lại đứng trước VN1004 (06:30).

---

## 5. Big-O

**`TIER_RANK[r[2]]`:**

Tra cứu trên dict (bảng băm) có độ phức tạp trung bình `O(1)`, không phụ thuộc số lượng hạng hay hành khách.

**`priority_list(waitlist)`:**

Một lần `sorted()` (Timsort) với khóa tuple trên `n` hành khách:

- Thời gian: `O(n log n)`.
- Bộ nhớ phụ: `O(n)` (do trả list mới và lưu mảng khóa).

**`upgrade(waitlist, seats_text)`:**

- Gọi `priority_list`: `O(n log n)`.
- Tạo set `upgraded_codes` chứa `k` mã: `O(k)`.
- Lọc lại `waitlist` bằng set tra cứu `O(1)`: `O(n)`.

**Tổng cộng:**

- Thời gian: `O(n log n)`.
- Bộ nhớ phụ: `O(n)`.