# Ca 6 sao phải tạo tv2 mới, mà không đọc lại vào chính tv?
# Ở ca 2, dòng print("Ca 2: không báo lỗi ...") hiện ra khi nào? Thấy nó thì nghĩa là gì?

from thu_vien import Library, Sach, SachDaMuon, TrungMaSach

tv = Library()
tv.them_sach(Sach("S01", "Dế Mèn", "Tô Hoài", 1941))
print("Ca 1, số sách:", len(tv.ds), "| mong đợi: 1")

tv.muon_sach("S01")
try:
    tv.muon_sach("S01")
    print("Ca 2: không báo lỗi | mong đợi: SachDaMuon")
except SachDaMuon:
    print("Ca 2: SachDaMuon | mong đợi: SachDaMuon")

try:
    tv.them_sach(Sach("S01", "Sách khác", "Ai đó", 2000))
    print("Ca 3: không báo lỗi | mong đợi: TrungMaSach")
except TrungMaSach:
    print("Ca 3: TrungMaSach | mong đợi: TrungMaSach")

tv.them_sach(Sach("S02", "Số Đỏ", "Vũ Trọng Phụng", 1936))
kq = tv.tim_sach("dế")
print("Ca 4, tìm 'dế':", len(kq), kq[0].ten_sach, "| mong đợi: 1 Dế Mèn")

try:
    tv.xoa_sach("S01")
    print("Ca 5: không báo lỗi | mong đợi: SachDaMuon")
except SachDaMuon:
    print("Ca 5: SachDaMuon | mong đợi: SachDaMuon")

tv.luu("thu.json")
tv2 = Library()
tv2.doc("thu.json")
print("Ca 6, đọc lại:", len(tv2.ds), tv2.ds["S01"].trang_thai, "| mong đợi: 2 True")