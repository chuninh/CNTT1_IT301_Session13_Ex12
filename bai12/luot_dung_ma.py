
# luot_dung_ma.py
"""Sổ lượt dùng mã khuyến mãi Xanh SM: mỗi mã có số lượt tối đa, mỗi khách chỉ dùng một mã một lần."""


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, chữ in hoa."""
    return text.strip().upper()


class PromoBook:
    def __init__(self):
        # Dict: mã khuyến mãi -> số lượt còn lại.
        self.codes = {}

        # Set: lưu các cặp (khách hàng, mã) đã sử dụng.
        self.used = set()

    def add_code(self, code, max_uses):
        """Thêm mã với số lượt tối đa; trả dòng thông báo."""
        code = normalize(code)

        if max_uses < 1:
            return f"Số lượt không hợp lệ: {max_uses}"

        if code in self.codes:
            return f"Mã đã tồn tại: {code}"

        self.codes[code] = max_uses
        return f"Đã thêm mã {code} ({max_uses} lượt)"

    def use(self, customer, code):
        """Khách dùng mã; chỉ trừ lượt khi áp dụng thành công."""
        customer = normalize(customer)
        code = normalize(code)

        # Kiểm tra mã có tồn tại không.
        if code not in self.codes:
            return f"Mã không tồn tại: {code}"

        # Kiểm tra khách đã dùng mã này chưa.
        key = (customer, code)

        if key in self.used:
            return f"{customer} đã dùng mã {code}"

        # Kiểm tra mã còn lượt không.
        if self.codes[code] <= 0:
            return f"Mã {code} đã hết lượt"

        # Chỉ cập nhật dữ liệu khi áp dụng thành công.
        self.codes[code] -= 1
        self.used.add(key)

        return f"Áp dụng {code} cho {customer} (còn {self.codes[code]} lượt)"

    def remaining(self, code):
        """Trả số lượt còn lại; mã không có thì trả -1."""
        code = normalize(code)
        return self.codes.get(code, -1)


if __name__ == "__main__":
    book = PromoBook()

    print(book.add_code("XANH50", 2))
    print(book.add_code("xanh50 ", 5))
    print(book.add_code("SANBAY", 0))

    print(book.use("KH001", "XANH50"))
    print(book.use("kh001", " xanh50"))
    print(book.use("KH002", "XANH50"))
    print(book.use("KH003", "XANH50"))
    print(book.use("KH003", "TET2026"))

    print(
        "Còn lại:",
        book.remaining("XANH50"),
        book.remaining("TET2026")
    )
