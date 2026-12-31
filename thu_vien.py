import json

def main():
    tv = Library()
    tv.doc("sach.json")
    while True:
        print("1: Thêm\n2: Tìm\n3: Mượn\n4: Trả\n5: Xóa\n0: Thoát")
        try:
            choose = int(input("Nhập vào chức năng mong muốn: "))
        except ValueError:
            print("Hãy nhập đúng số: ")
            continue
        if choose == 1:
            book = nhap_sach()
            try:
                tv.them_sach(book)
                print("Đã thêm")
            except TrungMaSach as e:    
                print(e)
        elif choose == 2:
            tu_khoa = input("Nhập từ khóa: ")
            da_tim = tv.tim_sach(tu_khoa)
            if len(da_tim) == 0:
                print("Không tìm thấy")
            else:
                for i in da_tim:
                    print(i)
        elif choose == 3:
            ma_muon = input("Nhập mã muốn mượn")
            try:
                tv.muon_sach(ma_muon)
                print("Đã mượn")
            except (SachDaMuon, KhongTimThaySach) as e:
                print(e)
        elif choose == 4:
            ma_tra = input("Nhập mã muốn trả")
            try:
                tv.tra_sach(ma_tra)
                print("Đã trả")
            except (SachChuaMuon, KhongTimThaySach) as e:
                print(e)
        elif choose == 5:
            ma_xoa = input("Nhập mã muốn xóa")
            try:
                tv.xoa_sach(ma_xoa)
                print("Đã xóa")
            except (SachDaMuon, KhongTimThaySach) as e:
                print(e)
        elif choose == 0:
            tv.luu("sach.json")
            print("Thoát !")
            break
        else:
            print("Nhập lại")

class TrungMaSach (Exception):
    pass
class SachDaMuon (Exception):
    pass
class SachChuaMuon (Exception):
    pass
class KhongTimThaySach (Exception):
    pass

class Sach:
    def __init__(self, ma_sach, ten_sach, tac_gia, nam):
        self.ma_sach = ma_sach
        self.ten_sach = ten_sach
        self.tac_gia = tac_gia
        self.nam = nam
        self.trang_thai = False
    def __str__(self):
        if self.trang_thai:
            tt = "Đang mượn"
        else:
            tt = "Chưa mượn"
        return f"{self.ma_sach}  |  {self.ten_sach}  |  {self.tac_gia}  |  {self.nam}  |  {tt}"
class Library:
    def __init__(self):
        self.ds = {}
    def them_sach(self, sach):
        if sach.ma_sach in self.ds:
            raise TrungMaSach("Mã sách đã tồn tại")
        self.ds[sach.ma_sach] = sach
    def tim_sach(self, word):
        ket_qua = []
        for x in self.ds.values():
            if word.lower() in x.ten_sach.lower() or word.lower() in x.tac_gia.lower():
                ket_qua.append(x)
        return ket_qua
    def muon_sach(self, id_muon):
        if id_muon not in self.ds:
            raise KhongTimThaySach("Không tìm thấy sách")
        sach = self.ds[id_muon]
        if sach.trang_thai:
            raise SachDaMuon("Sách đã được mượn")
        sach.trang_thai = True
    def tra_sach(self, id_tra):
        if id_tra not in self.ds:
            raise KhongTimThaySach("Không tìm thấy sách")
        else:
            sach = self.ds[id_tra]
            if sach.trang_thai: 
                sach.trang_thai = False
            else:
                raise SachChuaMuon("Sách chưa được mượn")
    def xoa_sach(self, id_xoa):
        if id_xoa not in self.ds:
            raise KhongTimThaySach("Không tìm thấy sách")
        else:
            sach = self.ds[id_xoa]
            if sach.trang_thai:
                raise SachDaMuon("Sách đã được mượn")
            else:
                del self.ds[id_xoa]
    def luu(self, ten_file):
        ds_dict = []
        for sach in self.ds.values():
            ds_dict.append({
                "ma_sach": sach.ma_sach,
                "ten_sach": sach.ten_sach,
                "tac_gia": sach.tac_gia,
                "nam": sach.nam,
                "trang_thai": sach.trang_thai,
            })
        with open(ten_file, "w", encoding="utf-8") as f:
            json.dump(ds_dict, f, ensure_ascii=False, indent=2)
    def doc(self, ten_file):
        try:
            with open(ten_file, "r", encoding="utf-8") as f:
                ds_dict = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError) : 
            return

        for d in ds_dict: 
            sach = Sach(d["ma_sach"], d["ten_sach"], d["tac_gia"], d["nam"])
            sach.trang_thai = d["trang_thai"]
            self.ds[sach.ma_sach] = sach

def nhap_sach():
    id_sach = input("Nhập mã sách")
    name_sach = input("Nhập tên sách")
    tg_sach = input("Nhập tên tác giả")
    while True:
        try:
            year_sach = int(input("Nhập năm sáng tác"))
            break
        except ValueError:
            print("Hãy nhập đúng năm: ")
    return Sach(id_sach,name_sach,tg_sach,year_sach)

if __name__ == "__main__":
    main()




