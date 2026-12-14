import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#=================================================================
# 1. KHU VỰC CÁC HÀM DÙNG TRONG BÀI
#=================================================================

#Hàm tính các giá trị thống kê chính
def thong_ke(s):
    s = s.dropna()
    n = len(s)
    return pd.Series({
        "Số thí sinh":f"{n:,}", # Số lượng thí sinh tham gia thi
        "Điểm trung bình":f"{s.mean():.3f}", # Điểm trung bình
        "Trung vị":f"{s.median():g}", # Trung bình
        "Mode":f"{s.mode().iloc[0]:g}", # Mode
        "Độ lệch chuẩn":f"{s.std():.3f}", # Độ lệch chuẩn
        "Điểm cao nhất":f"{s.max()}", # Điểm cao nhất
        "Điểm thấp nhất":f"{s.min()}", # Điểm thấp nhất
        "ĐLC tuyệt đối TB":f"{(s - s.mean()).abs().mean():.3f}", # Độ lệch tuyệt đối trung bình
        "Q1":f"{s.quantile(0.25):g}", # Tứ phân vị thứ nhất
        "Q3":f"{s.quantile(0.75):g}", # Tứ phân vị thứ ba
        "Số điểm dưới trung bình":f"{(s < 5).sum():,}", # Số điểm dưới trung bình
        "Tỉ lệ dưới trung bình":f"{(s < 5).mean()*100:.3f}%", # Phần trăm số điểm dưới trung bình
        "Số điểm liệt":f"{(s <= 1).sum():,}", # Tổng số điểm liệt
        "Tỉ lệ điểm liệt":f"{(s <= 1).mean()*100:.3f}%", # Phần trăm số điểm liệt
        "Số điểm giỏi":f"{(s >= 8).sum():,}", # Tổng số điểm giỏi
        "Tỉ lệ điểm giỏi":f"{(s >= 8).mean()*100:.3f}%", # Phần trăm số điểm giỏi
        "Số điểm 10":f"{(s == 10).sum():,}" # Tổng số điểm 10
    })

#Hàm tính các giá trị thống kê chính
def thong_ke_to_hop(s):
    s = s.dropna()
    n = len(s)
    return pd.Series({
        "Số thí sinh":f"{n:,}", # Số lượng thí sinh tham gia thi
        "Điểm trung bình":f"{s.mean():.3f}", # Điểm trung bình
        "Trung vị":f"{s.median():g}", # Trung bình
        "Mode":f"{s.mode().iloc[0]:g}", # Mode
        "Độ lệch chuẩn":f"{s.std():.3f}", # Độ lệch chuẩn
        "Điểm cao nhất":f"{s.max()}", # Điểm cao nhất
        "Điểm thấp nhất":f"{s.min()}", # Điểm thấp nhất
        "ĐLC tuyệt đối TB":f"{(s - s.mean()).abs().mean():.3f}", # Độ lệch tuyệt đối trung bình
        "Q1":f"{s.quantile(0.25):g}", # Tứ phân vị thứ nhất
        "Q3":f"{s.quantile(0.75):g}", # Tứ phân vị thứ ba
        "Số điểm trên 15":f"{(s >= 15).sum():,}", # Số điểm trên 15
        "Tỉ lệ điểm trên 15":f"{(s >= 15).mean()*100:.3f}%", # Phần trăm số điểm trên 15
        "Số điểm trên 24":f"{(s >= 24).sum():,}", # Tổng số điểm trên 24
        "Tỉ lệ điểm trên 24":f"{(s >= 24).mean()*100:.3f}%", # Phần trăm số trên 24
        "Số điểm trên 27":f"{(s >= 27).sum():,}", # Tổng số điểm trên 27
        "Tỉ lệ điểm trên 27":f"{(s >= 27).mean()*100:.3f}%", # Phần trăm số điểm trên 27
        "Số điểm 30":f"{(s == 30).sum():,}" # Tổng số điểm 30
    })

#Lười comment code vl
#Hàm chia khoảng và đếm cho đồ thị
def chia_khoang_va_dem(s,max,buoc):
    s = s.dropna() 
    bins = np.arange(0,max + buoc,buoc) #Tạo các khoảng điểm 
    nhan = [f"[{bins[0]:g}, {bins[1]:g}]"] + [f"({bins[i]:g}, {bins[i+1]:g}]" for i in range(1,len(bins)-1)] #Tạo các nhãn 
    nhom = pd.cut(s, bins=bins, labels=nhan, include_lowest=True) #Đưa các điểm vô khoảng bins đã tạo rồi gắn nhãn
    dem = nhom.value_counts().sort_index() #Đếm số lượng điểm trong mỗi khoảng và sắp xếp theo thứ tự tăng dần khoảng điểm
    return nhom,dem

#Hàm vẽ đồ thị
def ve_do_thi(ket_qua_thong_ke,nhom,dem,ten):
    fig, (ax, ax_bang) = plt.subplots(1, 2, figsize=(16,9), gridspec_kw={"width_ratios":[3,1]}) #Tạo khung

    cot = ax.bar(dem.index.astype(str), dem.values, edgecolor="white") #Vẽ các cột
    ax.bar_label(cot, labels=[f"{v:,}" for v in dem.values], fontsize=11, rotation=90, padding=3) #Ghi số liệu lên các cột
    ax.tick_params(axis="x", rotation=60,labelsize=12) #Ghi các nhãn ở dưới
    ax.set_ylim(0, dem.max() * 1.15) 
    ax.set_title(f"Phổ điểm {ten}")
    ax.set_xlabel("Điểm")
    ax.set_ylabel("Số thí sinh")

    ax_bang.axis("off")
    bang = ax_bang.table( #Tạo bảng
        cellText = [[i,v] for i,v in ket_qua_thong_ke.items()],
        colWidths=[0.7, 0.3], #Tỉ lệ cột 
        cellLoc="left", #Vị trí bảng về bên trái
        bbox=[0.0, 0.0, 1.0, 1.0], #Giới hạn bảng
    )
    bang.auto_set_font_size(False)
    bang.set_fontsize(11)
    for i in range(len(ket_qua_thong_ke)):
        bang[(i, 0)].get_text().set_fontweight("bold") #Chỉnh chữ
        bang[(i, 0)].set_facecolor("#4ceb54") #Màu ô
    fig.subplots_adjust(left=0.06, right=0.985, top=0.92, bottom=0.14, wspace=0.04) #Chỉnh vị trí các biểu đồ
    return fig

#Hàm lọc theo khối thi
def loc_khoi(s,ten_khoi):
    cot = khoi[ten_khoi]
    to_hop = s.dropna(subset=cot).copy()
    to_hop[ten_khoi] = to_hop[cot].sum(axis=1)
    return to_hop

#Hàm thống kê theo tỉnh phục vụ bảng xếp hạng
def thong_ke_theo_tinh(s,cot,diem_toi_da=10):
    df = s[["Tinh",cot]].dropna().copy()
    df["la_diemtoida"] = df[cot] == diem_toi_da

    thong_ke = df.groupby("Tinh").agg(
        so_ts = (cot, "count"),
        dtb = (cot, "mean"),
        so_diem_toi_da = ("la_diemtoida", "sum"),
    )
    thong_ke["diem_toi_da_tren_10k"] = thong_ke["so_diem_toi_da"] / thong_ke["so_ts"] * 10000
    ma = thong_ke.index.to_series()
    thong_ke.insert(0,"ten_tinh",ma.map(ma_tinh).fillna(ma))
    return thong_ke

#Vẽ biểu đồ bảng xếp hạng
def ve_xep_hang(bang,cot_xh,ten,don_vi):
    bang = bang.sort_values(cot_xh, ascending=False) #Sắp xếp lại bảng theo giá trị cần xếp hạng
    so_tinh = len(bang)
    
    mau = ["#1f77b4"] * so_tinh #Màu cột
    mau[:5] = ["#2ca02c"] * 5
    mau[-5:] = ["#ff7f0e"] * 5
    
    fig, ax = plt.subplots(figsize=(10,11)) #Giống ở trên
    cot = ax.barh(bang["ten_tinh"],bang[cot_xh],color=mau)
    ax.invert_yaxis()
    ax.bar_label(cot, padding=3, fontsize=8)
    ax.tick_params(axis="y", labelsize=9)
    ax.set_xlim(0, bang[cot_xh].max() * 1.25)
    ax.set_xlabel(don_vi)
    ax.set_title(ten)
    fig.tight_layout()
    return fig

#=================================================================
# 2. KHU VỰC CÁC DICT CẦN THIẾT
#=================================================================

cot_diem = {
    "TOAN": "Toán",
    "VA": "Ngữ văn",
    "LI": "Vật lí",
    "HO": "Hóa học",
    "SI": "Sinh học",
    "SU": "Lịch sử",
    "DI": "Địa lí",
    "KTPL": "Giáo dục kinh tế và pháp luật",
    "TI": "Tin học",
    "CNCN": "Công nghệ Công nghiệp",
    "CNNN": "Công nghệ Nông nghiệp",
    "NN": "Ngoại ngữ",
}
ma_tinh = {
    "01": "Hà Nội", "04": "Cao Bằng", "08": "Tuyên Quang", "11": "Điện Biên", "12": "Lai Châu",
    "14": "Sơn La", "15": "Lào Cai", "19": "Thái Nguyên", "20": "Lạng Sơn", "22": "Quảng Ninh",
    "24": "Bắc Ninh", "25": "Phú Thọ", "31": "Hải Phòng", "33": "Hưng Yên", "37": "Ninh Bình",
    "38": "Thanh Hóa", "40": "Nghệ An", "42": "Hà Tĩnh", "44": "Quảng Trị", "46": "Huế",
    "48": "Đà Nẵng", "51": "Quảng Ngãi", "52": "Gia Lai", "56": "Khánh Hòa", "66": "Đắk Lắk",
    "68": "Lâm Đồng", "75": "Đồng Nai", "79": "Hồ Chí Minh", "80": "Tây Ninh", "82": "Đồng Tháp",
    "86": "Vĩnh Long", "91": "An Giang", "92": "Cần Thơ", "96": "Cà Mau",
}
ma_ngoai_ngu = {
    "N1": "Tiếng Anh",
    "N2": "Tiếng Nga",
    "N3": "Tiếng Pháp",
    "N4": "Tiếng Trung Quốc",
    "N5": "Tiếng Đức",
    "N6": "Tiếng Nhật",
    "N7": "Tiếng Hàn",
}
khoi = {
    "A00": ["TOAN", "LI", "HO"],
    "A01": ["TOAN", "LI", "NN"],
    "B00": ["TOAN", "HO", "SI"],
    "C00": ["VA", "SU", "DI"],
    "D01": ["TOAN", "VA", "NN"],
    "X06": ["TOAN","LI","TI"],
}

#=================================================================
# 3. KHU VỰC NẠP, TIỀN XỬ LÍ VÀ LỌC DỮ LIỆU CẦN THIẾT
#=================================================================

#Doc du lieu tu file CSV va chuyen no sang Dataframe và chuyển cột số báo danh sang dạng string tránh mất số 0 ở đầu
df_diem = pd.read_csv(r"../data/diem_thi_tuoitre.csv", dtype={"SOBAODANH": str})

#In ra một số thông tin cơ bản của Dataframe
df_diem.info()

#Loại bỏ các thí sinh trùng số báo danh nếu có
print("SBD trùng:", df_diem["SOBAODANH"].duplicated().sum())
df_diem = df_diem.drop_duplicates(subset="SOBAODANH").copy()

#Kiểm tra số lượng thí sinh có dữ liệu
df_raw = df_diem[list(cot_diem.keys())]
so_ts_dk = len(df_diem)
so_ts_du_thi = df_raw.notna().any(axis=1).sum()
print(f"Số thí sinh có dữ liệu điểm thi: {so_ts_dk}")
print(f"Số thí sinh có dữ liệu điểm thi ít nhất 1 môn: {so_ts_du_thi}")

#Chuyển toàn bộ điểm thi sang kiểu số
for c in cot_diem.keys():
    df_diem[c] = pd.to_numeric(df_diem[c], errors="coerce")

#Loại bỏ điểm thi không hợp lệ ( <0 và >10)
d = df_diem[cot_diem.keys()]
ngoai = ((d < 0) | (d > 10)).sum()  
df_diem[list(cot_diem.keys())] = d.where((d >= 0) & (d <= 10))

#Lọc lấy thí sinh thi tiếng Anh
df_diem["MON_NN"] = (df_diem["MON_NN"].where(df_diem["MON_NN"].notna()).astype("string").str.strip().str.upper())
tieng_anh = df_diem[df_diem["MON_NN"] == "N1"].copy()

#Lọc lấy thí sinh các tỉnh 
df_diem["Tinh"] = df_diem["SOBAODANH"].str[:2]
ha_noi = df_diem[df_diem["Tinh"] == "01"].copy()
tp_hcm = df_diem[df_diem["Tinh"] == "79"].copy()
tuyen_quang = df_diem[df_diem["Tinh"] == "08"].copy()

#=================================================================
# 4. KHU VỰC CHẠY HÀM ĐỂ PHÂN TÍCH VÀ VẼ BIỂU ĐỒ
#=================================================================

#Vẽ phổ điểm môn toán năm 2026
toan = thong_ke(df_diem["TOAN"])
nhom,dem = chia_khoang_va_dem(df_diem["TOAN"],10,0.5)
fig = ve_do_thi(toan,nhom,dem,"môn Toán 2026")
plt.show()

#Vẽ phổ điểm môn Vật lí
vat_ly = thong_ke(df_diem["LI"])
nhom,dem = chia_khoang_va_dem(df_diem["LI"],10,0.5)
fig = ve_do_thi(vat_ly,nhom,dem,"môn Vật lý 2026")
plt.show()

#Vẽ phổ điểm môn tiếng Anh
anh = thong_ke(tieng_anh["NN"])
nhom,dem = chia_khoang_va_dem(tieng_anh["NN"],10,0.5)
fig = ve_do_thi(anh,nhom,dem,"môn Tiếng Anh 2026")
plt.show()

#Vẽ phổ điểm môn Tin học
tin_hoc = thong_ke(df_diem["TI"])
nhom,dem = chia_khoang_va_dem(df_diem["TI"],10,0.5)
fig = ve_do_thi(tin_hoc,nhom,dem,"môn Tin học 2026")
plt.show()

#Vẽ phổ điểm A00
a00 = loc_khoi(df_diem, "A00")
a00_thong_ke = thong_ke_to_hop(a00["A00"])
nhom,dem = chia_khoang_va_dem(a00["A00"],30,1)
fig = ve_do_thi(a00_thong_ke,nhom,dem,"tổ hợp A00 năm 2026")
plt.show()

#Vẽ phổ điểm A01
a01 = loc_khoi(tieng_anh, "A01")
a01_thong_ke = thong_ke_to_hop(a01["A01"])
nhom,dem = chia_khoang_va_dem(a01["A01"],30,1)
fig = ve_do_thi(a01_thong_ke,nhom,dem,"tổ hợp A01 năm 2026")
plt.show()

#Vẽ phổ điểm X06
x06 = loc_khoi(df_diem, "X06")
x06_thong_ke = thong_ke_to_hop(x06["X06"])
nhom,dem = chia_khoang_va_dem(x06["X06"],30,1)
fig = ve_do_thi(x06_thong_ke,nhom,dem,"tổ hợp X06 năm 2026")
plt.show()

#Vẽ biểu đồ toán của Hà Nội
toan_ha_noi = thong_ke(ha_noi["TOAN"])
nhom,dem = chia_khoang_va_dem(ha_noi["TOAN"],10,0.5)
fig = ve_do_thi(toan_ha_noi,nhom,dem,"môn Toán của Thành Phố Hà Nội năm 2026")
plt.show()

#Vẽ biểu đồ toán của TP Hồ Chí Minh
toan_hcm = thong_ke(tp_hcm["TOAN"])
nhom,dem = chia_khoang_va_dem(tp_hcm["TOAN"],10,0.5)
fig = ve_do_thi(toan_hcm,nhom,dem,"môn Toán của Thành Phố Hồ Chí Minh năm 2026")
plt.show()

#Vẽ biểu đồ toán của Tuyên Quang
toan_tuyen_quang = thong_ke(tuyen_quang["TOAN"])
nhom,dem = chia_khoang_va_dem(tuyen_quang["TOAN"],10,0.5)
fig = ve_do_thi(toan_tuyen_quang,nhom,dem,"môn Toán của tỉnh Tuyên Quang năm 2026")
plt.show()

#Bảng xếp hạng điểm trung bình môn toán của cả 34 tỉnh thành
dtb_toan = thong_ke_theo_tinh(df_diem,"TOAN")
fig = ve_xep_hang(dtb_toan,"dtb","BXH điểm trung bình môn Toán","Điểm")
plt.show()

#Bảng xếp hạng số điểm 10 môn toán của cả 34 tỉnh thành
so_diem10_toan = thong_ke_theo_tinh(df_diem,"TOAN")
fig = ve_xep_hang(so_diem10_toan,"so_diem_toi_da","BXH số điểm 10 môn Toán","Điểm")
plt.show()