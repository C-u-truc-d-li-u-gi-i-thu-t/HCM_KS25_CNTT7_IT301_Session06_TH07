# Phân tích và thiết kế: minigame Shopee

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp biên / thông báo lỗi |
|---|---|---|---|
| Ghi lượt | Mã người dùng dạng chuỗi, sau khi bỏ khoảng trắng phải là số từ 0 đến 999999 | Thêm mã vào cuối danh sách lượt; in mã đủ 6 chữ số và tổng số lượt | Mã rỗng, có chữ, âm hoặc lớn hơn 999999: `Lỗi: Mã người dùng phải là số từ 0 đến 999999`. Mã 0, 3 và 999999 hợp lệ; `000003` được chuyển thành số 3. |
| Danh sách người chơi | Chọn giải pháp 1 hoặc 2 | In số người chơi và tối đa 10 mã đầu tiên, theo thứ tự xuất hiện lần đầu, mã đủ 6 chữ số | Lịch sử rỗng trả list rỗng và in `0 người chơi:`. Chọn giải pháp sai: `Lựa chọn không hợp lệ.` |
| Đếm lượt | Mã người dùng | In số lượt mã đó xuất hiện | Mã sai định dạng hoặc ngoài khoảng: `Lỗi: Mã người dùng phải là số từ 0 đến 999999`; người không có lượt nhận kết quả 0. |
| Đo | Không nhập; dùng n = 2.000, 4.000, 8.000 | In thời gian của hai giải pháp bằng ms | Kích thước lấy từ hằng `SIZES`. |
| Thoát | Chọn 5 | In `Đã khóa minigame. Tạm biệt!` rồi kết thúc | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo bản sao dữ liệu mẫu bằng `make_turns()`.
2. Lặp menu chính cho đến khi chọn thoát.
3. Mỗi chức năng đọc input ở `main.py`; các hàm nghiệp vụ chỉ xử lý dữ liệu và trả kết quả hoặc ném `ValueError`.
4. Chức năng danh sách hỏi chọn giải pháp, gọi hàm tương ứng, rồi định dạng 10 mã đầu tiên.
5. Lỗi nhập được bắt và in theo thông báo yêu cầu; chương trình tiếp tục hiện menu.

## 3. Hai giải pháp

Dữ liệu mẫu theo lượt là `[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]`. Kết quả của cả hai cách là `[100245, 532001, 777777, 3, 888120]`; thứ tự là thứ tự gặp đầu tiên.

### Giải pháp 1: dò danh sách kết quả

Với mỗi lượt, kiểm tra bằng `user_id not in players`; chỉ thêm mã nếu chưa có. Trong trường hợp xấu nhất có `n` mã khác nhau, phép dò lần thứ i xét i mã đã lưu, tổng cộng `0 + 1 + ... + (n-1) = n(n-1)/2` phần tử (xấp xỉ n²/2). Thời gian `O(n²)`, bộ nhớ kết quả `O(u)`, với u là số người chơi duy nhất.

Mã giả:

```text
players = list rỗng
với từng user_id trong turns:
    nếu user_id chưa có trong players:
        thêm user_id vào players
trả players
```

### Giải pháp 2: bảng đánh dấu theo miền mã

Mã người dùng luôn thuộc miền 0..999999. Tạo `bytearray` có một ô cho mỗi mã; ô 0 nghĩa là chưa gặp, ô 1 nghĩa là đã gặp. Quét lượt một lần, thêm mã khi ô tương ứng chưa được đánh dấu. Cách này giữ thứ tự đầu tiên, không dùng `dict`/`set` và không sửa danh sách lượt. Thời gian `O(n + MAX_ID)`, bao gồm khởi tạo bảng; với giới hạn mã cố định, thao tác quét là tuyến tính theo số lượt. Bộ nhớ phụ là khoảng 1 MB cộng với danh sách người chơi.

Mã giả:

```text
seen = bytearray(MAX_ID + 1) khởi tạo bằng 0
players = list rỗng
với từng user_id trong turns:
    nếu seen[user_id] bằng 0:
        đánh dấu seen[user_id] = 1
        thêm user_id vào players
trả players
```

## 4. So sánh

Đo trên Python 3.12.4, Windows 64-bit. Mỗi kích thước đo một lần; thời gian thực tế có thể dao động theo tải hệ thống.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ | `O(n²)` khi nhiều mã khác nhau; số đo bên dưới | `O(n + MAX_ID)`; số đo bên dưới, đáp ứng 300.000 lượt dưới 1 giây |
| Bộ nhớ phụ | `O(u)` cho kết quả | Khoảng 1.000.057 byte cho `bytearray(1.000.000)` theo `sys.getsizeof`, cộng `O(u)` cho kết quả |
| Độ dễ đọc | Rất trực quan: kiểm tra mã có trong kết quả chưa | Cần hiểu bảng đánh dấu và miền mã cố định |
| Dễ bảo trì | Đơn giản, ít giả định về dữ liệu | Cần cập nhật kích thước bảng nếu giới hạn mã đổi |
| Phù hợp đợt 12.12 | Không phù hợp khi số lượt lớn vì thời gian tăng bình phương | Phù hợp: quét một lượt, tốc độ nhanh với 300.000 lượt |

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---:|---:|---:|
| 2.000 | 6.29 | 2.91 |
| 4.000 | 22.04 | 3.02 |
| 8.000 | 82.07 | 0.72 |

Chọn giải pháp 2 cho dữ liệu vận hành vì tốc độ tuyến tính theo số lượt và đáp ứng giới hạn 300.000 lượt trong 1 giây. Đổi lại, giải pháp dành trước khoảng 1 MB để đánh dấu toàn bộ miền mã người dùng.
