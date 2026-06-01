"""
==========================================================
  POLY-SHIP — Hệ thống quản lý đơn hàng
  Chức năng: Tìm kiếm, Sắp xếp, Đếm bước, Phân tích Big-O
==========================================================
"""
 
import math
from datetime import datetime
 
 
# ──────────────────────────────────────────────
# 1. CẤU TRÚC DỮ LIỆU
# ──────────────────────────────────────────────
 
class DonHang:
    """Đại diện cho một đơn hàng trong hệ thống POLY-SHIP."""
 
    def __init__(self, ma_dh, ten_kh, khu_vuc, khoi_luong, phi_giao, thoi_gian):
        self.ma_dh = ma_dh            # Mã đơn hàng
        self.ten_kh = ten_kh          # Tên khách hàng
        self.khu_vuc = khu_vuc        # Khu vực giao hàng
        self.khoi_luong = khoi_luong  # Khối lượng (kg)
        self.phi_giao = phi_giao      # Phí giao hàng (VNĐ)
        self.thoi_gian = thoi_gian    # Thời gian tạo đơn
 
    def __str__(self):
        return (f"[{self.ma_dh}] {self.ten_kh:<20} | {self.khu_vuc:<15} | "
                f"{self.khoi_luong:>5.1f}kg | {self.phi_giao:>8,}đ | {self.thoi_gian}")
 
    def __repr__(self):
        return f"DonHang({self.ma_dh})"
 
 
# ──────────────────────────────────────────────
# 2. DỮ LIỆU MẪU
# ──────────────────────────────────────────────
 
def tao_du_lieu_mau():
    """Khởi tạo danh sách đơn hàng mẫu."""
    return [
        DonHang("DH001", "Nguyễn Văn An",    "Hà Nội",       2.5,  35000, "2024-01-15 08:30"),
        DonHang("DH002", "Trần Thị Bích",    "Hồ Chí Minh",  5.0,  55000, "2024-01-15 09:15"),
        DonHang("DH003", "Lê Minh Cường",    "Đà Nẵng",      1.2,  28000, "2024-01-15 10:00"),
        DonHang("DH004", "Phạm Thu Hà",      "Hải Phòng",    8.3,  72000, "2024-01-16 07:45"),
        DonHang("DH005", "Hoàng Văn Đức",    "Cần Thơ",      3.7,  48000, "2024-01-16 11:20"),
        DonHang("DH006", "Vũ Thị Lan",       "Hà Nội",       6.1,  62000, "2024-01-17 08:00"),
        DonHang("DH007", "Đặng Quốc Minh",   "Hồ Chí Minh",  0.8,  22000, "2024-01-17 13:30"),
        DonHang("DH008", "Bùi Thị Nga",      "Đà Nẵng",      4.5,  51000, "2024-01-18 09:00"),
        DonHang("DH009", "Đinh Văn Phúc",    "Hà Nội",       2.0,  33000, "2024-01-18 14:15"),
        DonHang("DH010", "Ngô Thị Quỳnh",    "Hải Phòng",    7.6,  68000, "2024-01-19 10:30"),
    ]
 
 
# ──────────────────────────────────────────────
# 3. HIỂN THỊ DANH SÁCH
# ──────────────────────────────────────────────
 
def in_danh_sach(danh_sach, tieu_de="DANH SÁCH ĐƠN HÀNG"):
    """In danh sách đơn hàng dạng bảng."""
    print(f"\n{'='*80}")
    print(f"  {tieu_de}")
    print(f"{'='*80}")
    print(f"  {'Mã DH':<8} {'Khách hàng':<22} {'Khu vực':<16} {'KL(kg)':>7} {'Phí':>10} {'Thời gian'}")
    print(f"  {'-'*75}")
    for dh in danh_sach:
        print(f"  {dh.ma_dh:<8} {dh.ten_kh:<22} {dh.khu_vuc:<16} "
              f"{dh.khoi_luong:>7.1f} {dh.phi_giao:>10,}đ  {dh.thoi_gian}")
    print(f"{'='*80}")
    print(f"  Tổng: {len(danh_sach)} đơn hàng")
    print(f"{'='*80}\n")
 
 
# ──────────────────────────────────────────────
# 4. TÌM KIẾM
# ──────────────────────────────────────────────
 
def tim_kiem_tuan_tu(danh_sach, tu_khoa, truong="ma_dh"):
    """
    Tìm kiếm tuần tự (Linear Search).
 
    Duyệt từng phần tử từ đầu đến cuối danh sách.
    Trả về danh sách kết quả và số bước thực hiện.
 
    Độ phức tạp:
        - Tốt nhất : O(1) — tìm thấy ngay phần tử đầu tiên
        - Trung bình: O(n/2)
        - Tệ nhất  : O(n) — không tìm thấy hoặc ở cuối danh sách
    """
    ket_qua = []
    so_buoc = 0
    tu_khoa_lower = tu_khoa.lower()
 
    print(f"\n[TUYẾN TỰ] Tìm '{tu_khoa}' theo trường '{truong}'")
    print(f"  {'Bước':<6} {'Mã DH':<8} {'Giá trị so sánh':<25} {'Kết quả'}")
    print(f"  {'-'*55}")
 
    for i, dh in enumerate(danh_sach):
        so_buoc += 1
        gia_tri = str(getattr(dh, truong, "")).lower()
        khop = tu_khoa_lower in gia_tri
        trang_thai = "✔ KHỚP" if khop else "✘"
 
        print(f"  {so_buoc:<6} {dh.ma_dh:<8} {str(getattr(dh, truong)):<25} {trang_thai}")
 
        if khop:
            ket_qua.append(dh)
 
    print(f"\n  → Tổng bước: {so_buoc} | Tìm thấy: {len(ket_qua)} đơn hàng")
    return ket_qua, so_buoc
 
 
def tim_kiem_nhi_phan(danh_sach, tu_khoa, truong="ma_dh"):
    """
    Tìm kiếm nhị phân (Binary Search).
 
    YÊU CẦU: Danh sách phải được sắp xếp theo trường tìm kiếm.
    Mỗi bước loại bỏ một nửa không gian tìm kiếm.
 
    Độ phức tạp:
        - Tốt nhất : O(1) — phần tử nằm chính giữa
        - Trung bình: O(log n)
        - Tệ nhất  : O(log n) — không tìm thấy
    """
    # Sắp xếp trước theo trường tìm kiếm
    ds_sap_xep = sorted(danh_sach, key=lambda dh: str(getattr(dh, truong, "")).lower())
    so_buoc = 0
    ket_qua = []
    tu_khoa_lower = tu_khoa.lower()
 
    trai, phai = 0, len(ds_sap_xep) - 1
 
    print(f"\n[NHỊ PHÂN] Tìm '{tu_khoa}' theo trường '{truong}' (đã sắp xếp)")
    print(f"  {'Bước':<6} {'Giữa':>5} {'Mã DH':<8} {'Giá trị':<20} {'Trái':>5} {'Phải':>6} {'Hành động'}")
    print(f"  {'-'*65}")
 
    while trai <= phai:
        so_buoc += 1
        giua = (trai + phai) // 2
        dh = ds_sap_xep[giua]
        gia_tri = str(getattr(dh, truong, "")).lower()
 
        if tu_khoa_lower in gia_tri:
            hanh_dong = "✔ KHỚP"
            print(f"  {so_buoc:<6} {giua:>5} {dh.ma_dh:<8} {str(getattr(dh, truong)):<20} "
                  f"{trai:>5} {phai:>6}  {hanh_dong}")
            ket_qua.append(dh)
            break
        elif gia_tri < tu_khoa_lower:
            hanh_dong = "→ tìm nửa phải"
            trai = giua + 1
        else:
            hanh_dong = "← tìm nửa trái"
            phai = giua - 1
 
        print(f"  {so_buoc:<6} {giua:>5} {dh.ma_dh:<8} {str(getattr(dh, truong)):<20} "
              f"{trai:>5} {phai:>6}  {hanh_dong}")
 
    if not ket_qua:
        print(f"  → Không tìm thấy!")
 
    print(f"\n  → Tổng bước: {so_buoc} | Tìm thấy: {len(ket_qua)} đơn hàng")
    return ket_qua, so_buoc
 
 
# ──────────────────────────────────────────────
# 5. SẮP XẾP
# ──────────────────────────────────────────────
 
def bubble_sort(danh_sach, truong="phi_giao", tang_dan=True):
    """
    Sắp xếp nổi bọt (Bubble Sort).
 
    So sánh và hoán đổi các cặp phần tử liền kề,
    đẩy phần tử lớn nhất về cuối sau mỗi lượt.
 
    Độ phức tạp:
        - Tốt nhất : O(n) — đã sắp xếp (có tối ưu cờ swap)
        - Trung bình: O(n²)
        - Tệ nhất  : O(n²)
        - Bộ nhớ   : O(1)
    """
    ds = list(danh_sach)
    n = len(ds)
    so_sanh = 0
    hoan_doi = 0
 
    print(f"\n[BUBBLE SORT] Theo '{truong}' {'tăng dần ↑' if tang_dan else 'giảm dần ↓'}")
    print(f"  {'Lượt':<6} {'Bước':<6} {'So sánh':<35} {'Hoán đổi?'}")
    print(f"  {'-'*60}")
 
    for i in range(n - 1):
        da_hoan_doi = False
        for j in range(n - i - 1):
            so_sanh += 1
            val_j = getattr(ds[j], truong)
            val_j1 = getattr(ds[j + 1], truong)
 
            can_hoan_doi = val_j > val_j1 if tang_dan else val_j < val_j1
 
            print(f"  {i+1:<6} {so_sanh:<6} {str(val_j):<17} vs {str(val_j1):<17} "
                  f"{'✔ Hoán đổi' if can_hoan_doi else '✘'}")
 
            if can_hoan_doi:
                ds[j], ds[j + 1] = ds[j + 1], ds[j]
                hoan_doi += 1
                da_hoan_doi = True
 
        if not da_hoan_doi:
            print(f"  → Không có hoán đổi ở lượt {i+1} → dừng sớm!")
            break
 
    print(f"\n  → Tổng so sánh: {so_sanh} | Tổng hoán đổi: {hoan_doi}")
    return ds, so_sanh, hoan_doi
 
 
def selection_sort(danh_sach, truong="phi_giao", tang_dan=True):
    """
    Sắp xếp chọn (Selection Sort).
 
    Mỗi lượt chọn phần tử nhỏ nhất (hoặc lớn nhất)
    và đặt vào đúng vị trí.
 
    Độ phức tạp:
        - Tốt nhất : O(n²)
        - Trung bình: O(n²)
        - Tệ nhất  : O(n²)
        - Bộ nhớ   : O(1)
        - Ưu điểm  : Số lần hoán đổi tối thiểu — O(n)
    """
    ds = list(danh_sach)
    n = len(ds)
    so_sanh = 0
    hoan_doi = 0
 
    print(f"\n[SELECTION SORT] Theo '{truong}' {'tăng dần ↑' if tang_dan else 'giảm dần ↓'}")
    print(f"  {'Lượt':<6} {'Min/Max':<8} {'So sánh':<35} {'Cập nhật min?'}")
    print(f"  {'-'*65}")
 
    for i in range(n - 1):
        idx_chon = i
        for j in range(i + 1, n):
            so_sanh += 1
            val_chon = getattr(ds[idx_chon], truong)
            val_j = getattr(ds[j], truong)
 
            cap_nhat = (val_j < val_chon) if tang_dan else (val_j > val_chon)
            print(f"  {i+1:<6} {ds[idx_chon].ma_dh:<8} {str(val_chon):<17} vs {str(val_j):<17} "
                  f"{'✔ Cập nhật min' if cap_nhat else '✘'}")
 
            if cap_nhat:
                idx_chon = j
 
        if idx_chon != i:
            ds[i], ds[idx_chon] = ds[idx_chon], ds[i]
            hoan_doi += 1
            print(f"  → Hoán đổi {ds[idx_chon].ma_dh} ↔ {ds[i].ma_dh}")
 
    print(f"\n  → Tổng so sánh: {so_sanh} | Tổng hoán đổi: {hoan_doi}")
    return ds, so_sanh, hoan_doi
 
 
def insertion_sort(danh_sach, truong="phi_giao", tang_dan=True):
    """
    Sắp xếp chèn (Insertion Sort).
 
    Xây dựng dần mảng đã sắp xếp bằng cách chèn
    từng phần tử vào đúng vị trí.
 
    Độ phức tạp:
        - Tốt nhất : O(n) — đã sắp xếp
        - Trung bình: O(n²)
        - Tệ nhất  : O(n²)
        - Bộ nhớ   : O(1)
        - Ưu điểm  : Hiệu quả với dữ liệu gần-đã-sắp-xếp
    """
    ds = list(danh_sach)
    n = len(ds)
    so_sanh = 0
    so_chen = 0
 
    print(f"\n[INSERTION SORT] Theo '{truong}' {'tăng dần ↑' if tang_dan else 'giảm dần ↓'}")
    print(f"  {'Lượt':<6} {'Phần tử':<10} {'So sánh với':<20} {'Dịch chuyển?'}")
    print(f"  {'-'*55}")
 
    for i in range(1, n):
        phan_tu = ds[i]
        val_pt = getattr(phan_tu, truong)
        j = i - 1
 
        while j >= 0:
            so_sanh += 1
            val_j = getattr(ds[j], truong)
            can_dich = (val_j > val_pt) if tang_dan else (val_j < val_pt)
 
            print(f"  {i:<6} {phan_tu.ma_dh:<10} {str(val_pt):<10} vs {str(val_j):<10} "
                  f"{'✔ Dịch phải' if can_dich else '✘ Dừng'}")
 
            if can_dich:
                ds[j + 1] = ds[j]
                j -= 1
            else:
                break
 
        if j + 1 != i:
            so_chen += 1
        ds[j + 1] = phan_tu
 
    print(f"\n  → Tổng so sánh: {so_sanh} | Tổng lần chèn: {so_chen}")
    return ds, so_sanh, so_chen
 
 
# ──────────────────────────────────────────────
# 6. PHÂN TÍCH ĐỘ PHỨC TẠP BIG-O
# ──────────────────────────────────────────────
 
def phan_tich_big_o(n):
    """
    Phân tích và so sánh độ phức tạp Big-O của các thuật toán.
    In bảng so sánh lý thuyết và ước tính số bước với n phần tử.
    """
    print(f"\n{'='*80}")
    print(f"  PHÂN TÍCH ĐỘ PHỨC TẠP BIG-O  (n = {n} đơn hàng)")
    print(f"{'='*80}")
 
    # Bảng lý thuyết
    print(f"\n  {'Thuật toán':<25} {'Big-O':<12} {'Tốt nhất':<12} {'Tệ nhất':<12} {'Bộ nhớ'}")
    print(f"  {'-'*70}")
 
    algos = [
        ("Linear Search",   "O(n)",     "O(1)",     "O(n)",     "O(1)"),
        ("Binary Search",   "O(log n)", "O(1)",     "O(log n)", "O(1)"),
        ("Bubble Sort",     "O(n²)",    "O(n)",     "O(n²)",    "O(1)"),
        ("Selection Sort",  "O(n²)",    "O(n²)",    "O(n²)",    "O(1)"),
        ("Insertion Sort",  "O(n²)",    "O(n)",     "O(n²)",    "O(1)"),
    ]
 
    for name, avg, best, worst, mem in algos:
        print(f"  {name:<25} {avg:<12} {best:<12} {worst:<12} {mem}")
 
    # Ước tính số bước thực tế
    print(f"\n  ĐỀ TÍNH SỐ BƯỚC VỚI n = {n}:")
    print(f"  {'-'*50}")
    estimates = [
        ("Linear Search (worst)", n),
        ("Binary Search (worst)", math.ceil(math.log2(n))),
        ("Bubble Sort (worst)",   n * (n - 1) // 2),
        ("Selection Sort",        n * (n - 1) // 2),
        ("Insertion Sort (worst)", n * (n - 1) // 2),
    ]
 
    for name, steps in estimates:
        bar = "█" * min(steps, 50)
        print(f"  {name:<28} {steps:>6} bước  {bar}")
 
    print(f"\n  KẾT LUẬN:")
    print(f"  • Tìm kiếm nhị phân nhanh hơn ~{n // math.ceil(math.log2(n))}x so với tuyến tính (n={n})")
    print(f"  • Sắp xếp O(n²) cần ~{n*(n-1)//2} bước — phù hợp với n nhỏ")
    print(f"  • Với n lớn nên dùng Quick Sort / Merge Sort: O(n log n)")
    print(f"{'='*80}\n")
 
 
# ──────────────────────────────────────────────
# 7. CHƯƠNG TRÌNH CHÍNH
# ──────────────────────────────────────────────
 
def main():
    print("\n" + "="*80)
    print("  🚚  POLY-SHIP — HỆ THỐNG QUẢN LÝ ĐƠN HÀNG")
    print("="*80)
 
    # Khởi tạo dữ liệu
    danh_sach = tao_du_lieu_mau()
 
    # ── Hiển thị danh sách ban đầu ──
    in_danh_sach(danh_sach, "DANH SÁCH ĐƠN HÀNG BAN ĐẦU")
 
    # ── CHỨC NĂNG 1: TÌM KIẾM TUẦN TỰ ──
    print("\n" + "─"*80)
    print("  CHỨC NĂNG 1: TÌM KIẾM TUẦN TỰ (LINEAR SEARCH)")
    print("─"*80)
    ket_qua, buoc = tim_kiem_tuan_tu(danh_sach, "DH00", truong="ma_dh")
    if ket_qua:
        in_danh_sach(ket_qua, f"KẾT QUẢ TÌM KIẾM TUYẾN TÍNH ({buoc} bước)")
 
    # ── CHỨC NĂNG 2: TÌM KIẾM NHỊ PHÂN ──
    print("\n" + "─"*80)
    print("  CHỨC NĂNG 2: TÌM KIẾM NHỊ PHÂN (BINARY SEARCH)")
    print("─"*80)
    ket_qua2, buoc2 = tim_kiem_nhi_phan(danh_sach, "DH006", truong="ma_dh")
    if ket_qua2:
        in_danh_sach(ket_qua2, f"KẾT QUẢ TÌM KIẾM NHỊ PHÂN ({buoc2} bước)")
 
    # ── CHỨC NĂNG 3: SẮP XẾP — BUBBLE SORT ──
    print("\n" + "─"*80)
    print("  CHỨC NĂNG 3A: BUBBLE SORT (theo phí giao hàng, tăng dần)")
    print("─"*80)
    ds_bubble, ss_b, hd_b = bubble_sort(danh_sach, truong="phi_giao", tang_dan=True)
    in_danh_sach(ds_bubble, f"SAU BUBBLE SORT ({ss_b} so sánh, {hd_b} hoán đổi)")
 
    # ── CHỨC NĂNG 3B: SELECTION SORT ──
    print("\n" + "─"*80)
    print("  CHỨC NĂNG 3B: SELECTION SORT (theo khối lượng, giảm dần)")
    print("─"*80)
    ds_sel, ss_s, hd_s = selection_sort(danh_sach, truong="khoi_luong", tang_dan=False)
    in_danh_sach(ds_sel, f"SAU SELECTION SORT ({ss_s} so sánh, {hd_s} hoán đổi)")
 
    # ── CHỨC NĂNG 3C: INSERTION SORT ──
    print("\n" + "─"*80)
    print("  CHỨC NĂNG 3C: INSERTION SORT (theo tên khách hàng, tăng dần)")
    print("─"*80)
    ds_ins, ss_i, chen_i = insertion_sort(danh_sach, truong="ten_kh", tang_dan=True)
    in_danh_sach(ds_ins, f"SAU INSERTION SORT ({ss_i} so sánh, {chen_i} lần chèn)")
 
    # ── CHỨC NĂNG 4: PHÂN TÍCH BIG-O ──
    print("\n" + "─"*80)
    print("  CHỨC NĂNG 4: PHÂN TÍCH ĐỘ PHỨC TẠP BIG-O")
    print("─"*80)
    phan_tich_big_o(len(danh_sach))
 
    print("  ✅  Kết thúc chương trình POLY-SHIP.\n")
 
 
if __name__ == "__main__":
    main()