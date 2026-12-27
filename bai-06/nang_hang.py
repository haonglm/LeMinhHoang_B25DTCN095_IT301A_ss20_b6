"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    if not isinstance(text, str):
        raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")
    cleaned = " ".join(text.strip().split()).lower()
    for tier in TIERS:
        if tier.lower() == cleaned:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def _check_code(code):
    if not isinstance(code, str):
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    cleaned = code.strip().upper()
    if len(cleaned) != 6 or not cleaned.startswith("VN") or not cleaned[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")
    return cleaned


def _check_points(points_text):
    if not isinstance(points_text, str):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    cleaned = points_text.strip()
    if not cleaned.isdigit():
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    points = int(cleaned)
    if points < 0 or points > 10000000:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    return points


def _check_time(time_text):
    if not isinstance(time_text, str):
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    cleaned = time_text.strip()
    if len(cleaned) != 5 or cleaned[2] != ":":
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hh, mm = cleaned[:2], cleaned[3:]
    if not hh.isdigit() or not mm.isdigit():
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    hour, minute = int(hh), int(mm)
    if hour < 0 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ check-in phải có dạng HH:MM")
    return cleaned


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    norm_code = _check_code(code)
    for existing_code, _, _, _, _ in waitlist:
        if existing_code.upper() == norm_code:
            raise ValueError(f"Hành khách đã trong danh sách chờ: {norm_code}")
    if not isinstance(name, str) or name.strip() == "":
        raise ValueError("Tên hành khách không được để trống")
    norm_name = name.strip()
    norm_tier = check_tier(tier_text)
    norm_points = _check_points(points_text)
    norm_time = _check_time(time_text)
    waitlist.append((norm_code, norm_name, norm_tier, norm_points, norm_time))
    return norm_code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(waitlist, key=lambda r: (TIER_RANK[r[2]], -r[3], r[4], r[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    if not waitlist:
        raise ValueError("Danh sách chờ đang trống")
    n = len(waitlist)
    if not isinstance(seats_text, str):
        raise ValueError(f"Số ghế phải từ 1 đến {n}")
    cleaned = seats_text.strip()
    if not cleaned.isdigit():
        raise ValueError(f"Số ghế phải từ 1 đến {n}")
    k = int(cleaned)
    if k < 1 or k > n:
        raise ValueError(f"Số ghế phải từ 1 đến {n}")

    upgraded = priority_list(waitlist)[:k]
    upgraded_codes = {row[0] for row in upgraded}
    waitlist[:] = [row for row in waitlist if row[0] not in upgraded_codes]
    return upgraded