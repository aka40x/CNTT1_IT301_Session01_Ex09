# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `text`: str | int từ 0 đến 23 | Thừa khoảng trắng: vẫn trả về giờ. Sai định dạng hoặc ngoài khoảng: `None` |
| `count_by_hour(times)` | `times`: list[str] | tuple (list 24 số int, số dòng lỗi) | Dòng lỗi: không đếm vào giờ nào, tăng số dòng lỗi. List rỗng: (24 số 0, 0) |
| `peak_hour_message(times)` | `times`: list[str] | str: khung giờ, số đơn, số dòng lỗi | Bằng nhau: chọn giờ sớm hơn. Giờ một chữ số: thêm số 0 (`08`, `00`). Không có đơn hợp lệ: "Chưa có đơn hàng hợp lệ. Bỏ qua X dòng lỗi." |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Một ngày chỉ có 24 khung giờ. Tìm giờ cao điểm chỉ cần biết số đơn của mỗi giờ, không cần biết từng đơn cụ thể. Mỗi đơn đọc xong chỉ cần cộng 1 vào ô của giờ đó rồi bỏ qua.

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

Số dòng lỗi: 3 (`24:10`, `07:60`, `9:05`)

## 3. Các bước kiểm tra trong parse_hour

1. Xóa khoảng trắng hai đầu.
2. Kiểm tra độ dài đúng 5 ký tự.
3. Kiểm tra ký tự thứ 3 (vị trí 2) là `:`.
4. Kiểm tra phần giờ và phần phút đều là chữ số.
5. Chuyển sang số bằng `int()`.
6. Kiểm tra giờ không quá 23, phút không quá 59.
7. Trả về giờ.

Phải kiểm tra độ dài và dấu `:` trước vì: truy cập `text[2]` trên chuỗi quá ngắn sẽ gây `IndexError`, và cắt chuỗi sai định dạng có thể cho kết quả sai (ví dụ `12-30` vẫn tách ra được hai số). Ngoài ra `int()` gặp chuỗi không phải số sẽ gây `ValueError` làm chương trình dừng.

## 4. Mã giả của peak_hour_message

```
counts, invalid_count = count_by_hour(times)
peak_hour = 0
với hour từ 1 đến 23:
    nếu counts[hour] > counts[peak_hour]:    // chỉ đổi khi LỚN HƠN, bằng nhau giữ giờ sớm hơn
        peak_hour = hour
nếu counts[peak_hour] == 0:
    trả về thông báo chưa có đơn hợp lệ và số dòng lỗi
trả về thông báo gồm khung giờ (2 chữ số), số đơn, số dòng lỗi
```

## 5. Độ phức tạp

n là số dòng. Mỗi chuỗi thời điểm được coi là có độ dài ngắn, bị chặn.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp: cách đó tốn thời gian O(n log n) và bộ nhớ phụ O(n). Cách 24 ô đếm chỉ tốn thời gian O(n) và bộ nhớ phụ O(1), không tăng theo số đơn.

## 6. Thêm khung giờ vắng nhất

Dùng lại 24 ô đếm, duyệt thêm một lượt:

- Khởi tạo `quiet_hour = None`.
- Với mỗi giờ từ 0 đến 23, bỏ qua ô bằng 0.
- Nếu `quiet_hour` là `None` hoặc `counts[hour] < counts[quiet_hour]` thì gán `quiet_hour = hour`.
- Dùng `<` để khi bằng nhau chọn giờ sớm hơn (giả định giống giờ cao điểm).
- Nếu `quiet_hour` vẫn là `None` thì chưa có đơn hợp lệ.

Độ phức tạp không đổi: thêm 24 bước cố định, thời gian vẫn O(n), bộ nhớ phụ vẫn O(1).