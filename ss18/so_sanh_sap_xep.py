"""Số liệu để chọn thuật toán cho chức năng "Top K giá tốt": số phép so sánh, số lần đổi chỗ/dịch, thời gian."""
import random
import timeit


def selection_sort(a, k=None):
    """Trả (số phép so sánh, số lần đổi chỗ). Truyền k thì chỉ chạy k lượt, đủ để có top K."""
    so_sanh = doi_cho = 0
    n = len(a)
    luot = n - 1 if k is None else min(max(k, 0), n - 1)
    for i in range(luot):
        m = i
        for j in range(i + 1, n):
            so_sanh += 1
            if a[j] < a[m]:
                m = j
        if m != i:
            a[i], a[m] = a[m], a[i]
            doi_cho += 1
    return so_sanh, doi_cho


def bubble_sort(a):
    """Trả (số phép so sánh, số lần đổi chỗ). Có cờ dừng sớm."""
    so_sanh = doi_cho = 0
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for j in range(end):
            so_sanh += 1
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                doi_cho += 1
                swapped = True
        if not swapped:
            break
    return so_sanh, doi_cho


def insertion_sort(a):
    """Trả (số phép so sánh, số lần dịch)."""
    so_sanh = dich = 0
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0:
            so_sanh += 1
            if a[j] <= key:
                break
            a[j + 1] = a[j]
            dich += 1
            j -= 1
        a[j + 1] = key
    return so_sanh, dich


def top_k_san_pham(san_pham, tieu_chi, k, giam_dan=False):
    """Top K sản phẩm theo tiêu chí người dùng chọn, chạy k lượt Selection sort trên bản sao.
    Đổi chỗ cả bản ghi nên tên và giá không bị lệch; danh sách gốc giữ nguyên."""
    ds = san_pham[:]
    k = min(max(k, 0), len(ds))
    for i in range(k):
        chon = i
        for j in range(i + 1, len(ds)):
            if giam_dan:
                tot_hon = ds[j][tieu_chi] > ds[chon][tieu_chi]
            else:
                tot_hon = ds[j][tieu_chi] < ds[chon][tieu_chi]
            if tot_hon:
                chon = j
        ds[i], ds[chon] = ds[chon], ds[i]
    return ds[:k]


def do(ten, ham, du_lieu):
    ban_sao = du_lieu[:]
    so_sanh, di_chuyen = ham(ban_sao)
    ms = min(timeit.repeat(lambda: ham(du_lieu[:]), number=1, repeat=5)) * 1000
    print(f"  {ten:<22}{so_sanh:>10}{di_chuyen:>14}{ms:>12.2f}")


if __name__ == "__main__":
    rng = random.Random(18)
    for n in (60, 1000):
        ngau_nhien = [rng.randint(10, 5000) for _ in range(n)]
        gan_xep = sorted(ngau_nhien)
        gan_xep[0], gan_xep[1] = gan_xep[1], gan_xep[0]
        for loai, du_lieu in (("ngẫu nhiên", ngau_nhien), ("gần xếp xong", gan_xep)):
            print(f"n = {n}, dữ liệu {loai}")
            print(f"  {'Thuật toán':<22}{'So sánh':>10}{'Đổi chỗ/dịch':>14}{'Thời gian ms':>12}")
            do("Selection", selection_sort, du_lieu)
            do("Selection, top 5", lambda a: selection_sort(a, 5), du_lieu)
            do("Bubble", bubble_sort, du_lieu)
            do("Insertion", insertion_sort, du_lieu)

    san_pham = [
        {"ten": "Ghế băng", "gia": 1200, "da_ban": 40},
        {"ten": "Bàn trà", "gia": 850, "da_ban": 95},
        {"ten": "Đèn bàn", "gia": 320, "da_ban": 210},
        {"ten": "Tủ kệ", "gia": 2100, "da_ban": 18},
    ]
    print("Top 2 giá tốt:", [sp["ten"] for sp in top_k_san_pham(san_pham, "gia", 2)])
    print("Top 2 bán chạy:", [sp["ten"] for sp in top_k_san_pham(san_pham, "da_ban", 2, giam_dan=True)])
    print("K lớn hơn số món:", len(top_k_san_pham(san_pham, "gia", 10)), "món")
