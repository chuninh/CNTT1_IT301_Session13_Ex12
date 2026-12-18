
# Phân tích và thiết kế: lượt dùng mã khuyến mãi

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu)     | Trả về khi hợp lệ          | Trả về trong các bẫy |
|-------------------|----------------------------|----------------------------|----------------------|
| add_code          | code (str), max_uses (int) | Đã thêm mã XANH50 (2 lượt) | Mã đã tồn tại hoặc số lượt không hợp lệ |
| use               | customer (str), code (str) | Áp dụng mã và trừ 1 lượt   | Mã không tồn tại, khách đã dùng hoặc mã hết lượt |
| remaining         | code (str)                 | Số lượt còn lại (int)      | Trả về -1 nếu mã không tồn tại |

## 2. Chạy tay use của kịch bản

Ban đầu XANH50 có 2 lượt.

| Lệnh                    | Lượt còn lại XANH50 | Các cặp (khách, mã) đã dùng | Thông báo |
|-------------------------|--------------------:|-----------------------------|-----------|
| use("KH001", "XANH50")  | 1                   | (KH001, XANH50)             | Áp dụng thành công |
| use("kh001", " xanh50") | 1                   | (KH001, XANH50)             | KH001 đã dùng mã XANH50 |
| use("KH002", "XANH50")  | 0                   | KH001, KH002 với XANH50     | Áp dụng thành công |
| use("KH003", "XANH50")  | 0                   | Không đổi                   | Mã XANH50 đã hết lượt |
| use("KH003", "TET2026") | 0                   | Không đổi                   | Mã không tồn tại: TET2026 |

Đề ghi sáu lệnh use nhưng kịch bản chạy thử thực tế có năm lệnh use.

## 3. Thiết kế dữ liệu, khóa tuple

Sử dụng hai cấu trúc dữ liệu:

- Dict `codes`: lưu mã khuyến mãi và số lượt còn lại.
- Set `used`: lưu các cặp (khách hàng, mã khuyến mãi) đã dùng.

Ví dụ:

codes = {
    "XANH50": 2,
    "SANBAY": 10
}

used = {
    ("KH001", "XANH50"),
    ("KH002", "XANH50")
}

Tuple (customer, code) được dùng làm khóa vì cần kiểm tra một khách đã sử dụng đúng mã đó chưa.

Một khách có thể dùng mã khác, nhưng không thể dùng lại cùng một mã.

Dict và set giúp tra cứu trung bình O(1).

## 4. Thứ tự kiểm tra

Trong use cần kiểm tra theo thứ tự:

1. Mã có tồn tại không.
2. Khách đã dùng mã này chưa.
3. Mã còn lượt không.
4. Nếu hợp lệ thì trừ lượt và ghi nhận khách.

Thứ tự kiểm tra ảnh hưởng đến thông báo.

Ví dụ: KH001 đã dùng XANH50 và mã cũng đã hết lượt.

Nếu kiểm tra đã dùng trước thì thông báo:
KH001 đã dùng mã XANH50.

Nếu kiểm tra hết lượt trước thì thông báo:
Mã XANH50 đã hết lượt.

Theo đề bài phải ưu tiên kiểm tra khách đã dùng trước khi kiểm tra hết lượt.

## 5. Chi phí nếu dùng list

Nếu dùng list để lưu khách đã sử dụng, mỗi lần kiểm tra phải duyệt danh sách.

Với khoảng 60.000 khách đã dùng, một lần tìm kiếm có thể phải so sánh 60.000 phần tử.

Trung bình có thể mất khoảng 30.000 phép so sánh cho một yêu cầu.

Với 100.000 yêu cầu, có thể lên đến khoảng 3 tỷ phép so sánh.

Dùng set giúp kiểm tra trung bình O(1), nhanh hơn rất nhiều.

## 6. Bộ dữ liệu thử

| Đầu vào                     | Kết quả mong đợi                         | Kết quả chạy thật |
|-----------------------------|------------------------------------------|-------------------|
| Thêm XANH50 với 2 lượt      | Đã thêm mã XANH50 (2 lượt)               | Đúng |
| Thêm lại xanh50 với 5 lượt  | Mã đã tồn tại: XANH50                    | Đúng |
| Thêm SANBAY với 0 lượt      | Số lượt không hợp lệ: 0                  | Đúng |
| KH001 dùng XANH50 hai lần   | Lần đầu thành công, lần hai bị từ chối   | Đúng |
| Hai khách dùng mã 1 lượt    | Khách đầu thành công, khách sau hết lượt | Đúng |
| Khách dùng mã không tồn tại | Mã không tồn tại                         | Đúng |

## 7. Kịch bản ba khách dùng chung một mã

Thêm mã TET2026 có 2 lượt.

Thực hiện lần lượt:

| Lệnh                   | Kết quả mong đợi         | Lượt còn lại |
|------------------------|--------------------------|-------------:|
| KH001 dùng TET2026     | Áp dụng thành công       | 1 |
| KH002 dùng TET2026     | Áp dụng thành công       | 0 |
| KH001 dùng lại TET2026 | KH001 đã dùng mã TET2026 | 0 |
| KH003 dùng TET2026     | Mã TET2026 đã hết lượt   | 0 |

Kết quả cho thấy khách không thể dùng lại cùng mã và số lượt không bị âm.

## 8. Độ phức tạp

Gọi:
- c: số mã khuyến mãi.
- u: số cặp khách hàng và mã đã sử dụng.
- L: độ dài chuỗi đầu vào.

| Hàm           | Thời gian trung bình | Bộ nhớ phụ |
|---------------|----------------------|------------|
| normalize     | O(L)                 | O(L) |
| add_code      | O(L)                 | O(1) |
| use           | O(L)                 | O(1) |
| remaining     | O(L)                 | O(1) |
| Tổng hệ thống | O(c + u)             | O(c + u) |

Dict và set có thời gian thêm, tìm kiếm trung bình O(1).

Bộ nhớ phụ của hệ thống là O(c + u) vì phải lưu danh sách mã và các cặp khách hàng đã sử dụng.
