"""Danh bạ điện thoại: có cuộc gọi đến thì hiện tên người gọi. So sánh tìm trên list và tra dict."""


def tim_tuyen_tinh(danh_ba, so_dien_thoai):
    """Duyệt từng người trong list. Tốt nhất 1 lần so, xấu nhất n lần: O(n)."""
    for nguoi in danh_ba:
        if nguoi["phone"] == so_dien_thoai:
            return nguoi
    return None


def chuyen_sang_dict(danh_ba):
    """Chuyển list các dict thành dict có khóa là số điện thoại. O(n), chỉ làm một lần."""
    danh_ba_moi = {}
    for nguoi in danh_ba:
        danh_ba_moi[nguoi["phone"]] = nguoi
    return danh_ba_moi


def tinh_o(khoa, so_o=8):
    """Hàm băm dùng trong bài học: từ khóa tính ra số ô."""
    h = 0
    for ch in khoa:
        h = h * 31 + ord(ch)
    return h % so_o


def thong_bao(nguoi, so_dien_thoai):
    """Có trong danh bạ thì hiện tên, không có thì hiện số."""
    if nguoi is None:
        return f"Số lạ {so_dien_thoai} đang gọi đến"
    return f"{nguoi['name']} đang gọi đến"


if __name__ == "__main__":
    # Dữ liệu lấy từ database về thường có dạng list các dict như thế này.
    danh_ba = [
        {"name": "An", "phone": "0901000001"},
        {"name": "Bình", "phone": "0901000002"},
        {"name": "Chi", "phone": "0901000003"},
    ]
    so_goi_den = "0901000002"

    print("Cách 1, duyệt list:", thong_bao(tim_tuyen_tinh(danh_ba, so_goi_den), so_goi_den))

    danh_ba_moi = chuyen_sang_dict(danh_ba)
    print("Cách 2, tra dict:  ", thong_bao(danh_ba_moi.get(so_goi_den), so_goi_den))
    print("Không có trong danh bạ:", thong_bao(danh_ba_moi.get("0999999999"), "0999999999"))

    print("Tính số ô của khóa trong bảng 8 ô:")
    for khoa in ("012", "234", "567", "456"):
        print(f"  {khoa} -> ô {tinh_o(khoa)}")
