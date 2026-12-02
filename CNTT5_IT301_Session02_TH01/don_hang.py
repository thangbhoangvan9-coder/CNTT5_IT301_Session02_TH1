"""Nghiệp vụ danh sách đơn giao trong ngày của bưu cục Giao Hàng Tiết Kiệm (GHTK).

Mỗi đơn là một list: [mã đơn, người nhận, quận, tiền thu hộ (đồng)].
"""

SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách đơn mẫu (sửa bản sao không làm đổi SAMPLE_ORDERS)."""
    return [order[:] for order in SAMPLE_ORDERS]


def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_order(order):
    """Có sẵn. Một dòng mô tả đơn: "GH1001 | Nguyễn Văn An | Cầu Giấy | 350.000đ"."""
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"


def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    count = len(orders)
    total = sum(order[3] for order in orders)
    return count, total


def find_order(orders, code):
    """Tìm đơn theo mã (không phân biệt hoa thường, bỏ khoảng trắng hai đầu).
    Trả về bộ (đơn tìm thấy hoặc None, số lần so sánh mã)."""
    target = code.strip().upper()
    steps = 0
    for order in orders:
        steps += 1
        if order[0] == target:
            return order, steps
    return None, steps


def add_order(orders, code, name, district, cod_text):
    """Thêm đơn vào cuối danh sách và trả về đơn mới. Dữ liệu sai báo ValueError (danh sách giữ nguyên):
    "Mã đơn không được để trống", "Mã đơn <MÃ> đã tồn tại", "Người nhận không được để trống",
    "Quận không được để trống", "Tiền thu hộ phải là số nguyên không âm"."""
    # Chuẩn hóa đầu vào
    code_clean = code.strip().upper()
    name_clean = name.strip()
    district_clean = district.strip()
    
    # Kiểm tra mã trống
    if not code_clean:
        raise ValueError("Mã đơn không được để trống")
    
    # Kiểm tra mã đã tồn tại
    for order in orders:
        if order[0] == code_clean:
            raise ValueError(f"Mã đơn {code_clean} đã tồn tại")
    
    # Kiểm tra người nhận trống
    if not name_clean:
        raise ValueError("Người nhận không được để trống")
    
    # Kiểm tra quận trống
    if not district_clean:
        raise ValueError("Quận không được để trống")
    
    # Kiểm tra tiền thu hộ
    try:
        cod = int(cod_text)
        if cod < 0:
            raise ValueError
    except (ValueError, TypeError):
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")
    
    # Tạo đơn mới và thêm vào cuối
    new_order = [code_clean, name_clean, district_clean, cod]
    orders.append(new_order)
    return new_order


def count_by_district(orders, district):
    """Số đơn của một quận (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    target = district.strip().upper()
    count = 0
    for order in orders:
        if order[2].upper() == target:
            count += 1
    return count
