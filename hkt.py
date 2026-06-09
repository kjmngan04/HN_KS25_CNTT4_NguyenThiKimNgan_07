lists = [
    {
        "ma": "TX001",
        "noi dung": "Thu tien ban hang thang 5",
        "loai giao dich": "Thu",
        "tien phat sinh":25000000,
        "thue": 10,
        "tien thuc te":27500000,
        "phan loai":"Lớn"
    }
]

def hien_thi(list):
    print("==== nhật ký giao dịch ====")
    print("-"* 115)
    print(f"{"Mã TX":<5} | {"Nội dung":<25} | {"Loại(Thu/Chi)":<5} | {"Số tiền gốc":<5} | {"Thuế suất":<5} | {"Số tiền thực tế":<5} | {"Phân loại quy mô":<5} | ")
    print("-"* 115)
    for nhat_ky in list:
        print(f"{nhat_ky["ma"]:<5} | {nhat_ky["noi dung"]:<5} |  {nhat_ky["loai giao dich"]:<12} |  {nhat_ky["tien phat sinh"]:<10} |  {nhat_ky["thue"]:<8} |  {nhat_ky["tien thuc te"]:<14} |  {nhat_ky["phan loai"]:<15} | ")
    print("-"* 115)

def check(ma_giao_dich):
    for giao_dich in lists:
        if giao_dich["ma"].lower() == ma_giao_dich.lower():
            print("ID bị trùng")
            return True
    return False


def loai_giao_dich(list):
    if (list == "Thu" or list == "Chi"):
        return
    print("Chỉ được nhập Thu/Chi")

def phan_loai(list):
    if list < 2000000:
        return "Nhỏ"
    if list < 10000000:
        return "Vừa"
    if list < 50000000:
        return "Lớn"
    else:
        return "Rất lớn"

def them_giao_dich():
    print("==== Ghi nhận giao dịch mới ====")
    ma_giao_dich = input("Nhập mã giao dịch bạn muốn thêm: ")

    if ma_giao_dich == "":
        print("Giao dịch không được để trống")
        return
    if check(ma_giao_dich):
        return
    
    noi_dung = input("Nhập nội dung: ")
    if noi_dung == "":
        print("Nội dung không được để trống")
    loai_giao_dich = input("Nhập loại giao dịch (Thu/Chi): ")
    tien_phat_sinh = float(input("Nhập số tiền: "))

    thue = input("Nhập thuế: ")
    tien_thuc_te = input("Nhập số tiền thực tế: ")
    phan_loai = ("Nhập loại giao dịch: ")

    lists.append(
    {
        "ma": ma_giao_dich,
        "noi dung": noi_dung,
        "loai giao dich": loai_giao_dich,
        "tien phat sinh":tien_phat_sinh,
        "thue": thue,
        "tien thuc te":tien_thuc_te,
        "phan loai":phan_loai
    }
    )
    print("Ghi nhận thành công giao dịch")

def xoa_giao_dich(list):
    while True:
        id = input("Nhập mã giao dịch cần xóa: ").strip().upper()
        if id == "":
            print("id không được để trống")
            continue
        giao_dich = check(ma_giao_dich)
        if giao_dich is None:
            print("Không tìm thấy xe")
            continue
        else:
            yeu_cau_xoa = input("Bạn có chắc chắn muốn xóa không (Y/N): ")
            if yeu_cau_xoa == "Y":
                lists.remove(giao_dich)
                print("Đã xóa thành công")
            else:
                print("Đã hủy thao tác xóa")


def thong_ke(list):
    if lists["phan loai"] == "Nhỏ":
        lists["phan loai"] += 1
    if lists["phan loai"] == "Vừa":
        lists["phan loai"] += 1
    if lists["phan loai"] == "Lớn":
        lists["phan loai"] += 1
    else:
        lists["phan loai"] += 1
while True:
    choice = input("""
1.Hiển thị nhật ký giao dịch
2.Ghi nhận giao dịch mới
3.Cập nhật chứng từ giao dịch
4.Xóa giao dịch lỗi
5.Tìm kiếm giao dịch
6.Thống kê tổng dòng tiền
7.Phân loại quy mô tự động
8.Thoát chương trình
""")
    match choice:
        case "1":
            hien_thi(lists)
            break
        case "2":
            them_giao_dich()
            break
        case "4":
            xoa_giao_dich(lists)
            break
        case "6":
            thong_ke(lists)
            break
        case "7":
            phan_loai(lists)
            break
        case "8":
            print("Thoát chương trình")
            break
        case _:
            print("Yêu cầu không hợp lệ!Vui lòng chọn lại từ 1-8")