import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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
        "Số điểm trên 15":f"{(s >= 15).sum():,}", # Số điểm dưới trung bình
        "Tỉ lệ điểm trên 15":f"{(s >= 15).mean()*100:.3f}%", # Phần trăm số điểm dưới trung bình
        "Số điểm trên 24":f"{(s >= 24).sum():,}", # Tổng số điểm liệt
        "Tỉ lệ điểm trên 24":f"{(s >= 24).mean()*100:.3f}%", # Phần trăm số điểm liệt
        "Số điểm trên 27":f"{(s >= 27).sum():,}", # Tổng số điểm giỏi
        "Tỉ lệ điểm trên 27":f"{(s >= 27).mean()*100:.3f}%", # Phần trăm số điểm giỏi
        "Số điểm 30":f"{(s == 30).sum():,}" # Tổng số điểm 10
    })

#Hàm chia khoảng và đếm cho đồ thị
def chia_khoang_va_dem(s,max,buoc):
    s = s.dropna()
    bins = np.arange(0,max + buoc,buoc)
    nhan = [f"[{bins[0]:g}, {bins[1]:g}]"] + [f"({bins[i]:g}, {bins[i+1]:g}]" for i in range(1,len(bins)-1)]
    nhom = pd.cut(s, bins=bins, labels=nhan, include_lowest=True)
    dem = nhom.value_counts().sort_index()
    return nhom,dem

#Hàm vẽ đồ thị
def ve_do_thi(ket_qua_thong_ke,nhom,dem,ten):
    fig, (ax, ax_bang) = plt.subplots(1, 2, figsize=(16,9), gridspec_kw={"width_ratios":[3,1]})

    cot = ax.bar(dem.index.astype(str), dem.values, edgecolor="white")
    ax.bar_label(cot, labels=[f"{v:,}" for v in dem.values], fontsize=11, rotation=90, padding=3)
    ax.tick_params(axis="x", rotation=60,labelsize=12)
    ax.set_ylim(0, dem.max() * 1.15)
    ax.set_title(f"Phổ điểm {ten}")
    ax.set_xlabel("Điểm")
    ax.set_ylabel("Số thí sinh")

    ax_bang.axis("off")
    bang = ax_bang.table(
        cellText = [[i,v] for i,v in ket_qua_thong_ke.items()],
        colWidths=[0.7, 0.3],
        cellLoc="left",
        bbox=[0.0, 0.0, 1.0, 1.0],
    )
    bang.auto_set_font_size(False)
    bang.set_fontsize(11)
    for i in range(len(ket_qua_thong_ke)):
        bang[(i, 0)].get_text().set_fontweight("bold")
        bang[(i, 0)].set_facecolor("#4ceb54")
    fig.subplots_adjust(left=0.06, right=0.985, top=0.92, bottom=0.14, wspace=0.04)
    return fig

#Hàm lọc tỉnh
def loc_tinh(s,ma_tinh):
    s["Tinh"] = s["SOBAODANH"].str[:2]
    return s[s["Tinh"] == ma_tinh].copy()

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
    bang = bang.sort_values(cot_xh, ascending=False)
    so_tinh = len(bang)
    
    mau = ["#1f77b4"] * so_tinh
    mau[:5] = ["#2ca02c"] * 5
    mau[-5:] = ["#ff7f0e"] * 5
    
    fig, ax = plt.subplots(figsize=(10,11))
    cot = ax.barh(bang["ten_tinh"],bang[cot_xh],color=mau)
    ax.invert_yaxis()
    ax.bar_label(cot, padding=3, fontsize=8)
    ax.tick_params(axis="y", labelsize=9)
    ax.set_xlim(0, bang[cot_xh].max() * 1.25)
    ax.set_xlabel(don_vi)
    ax.set_title(ten)
    fig.tight_layout()
    return fig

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
    "01": "Hà Nội",
    "04": "Cao Bằng",
    "08": "Tuyên Quang",
    "11": "Điện Biên",
    "12": "Lai Châu",
    "14": "Sơn La",
    "15": "Lào Cai",
    "19": "Thái Nguyên",
    "20": "Lạng Sơn",
    "22": "Quảng Ninh",
    "24": "Bắc Ninh",
    "25": "Phú Thọ",
    "31": "Hải Phòng",
    "33": "Hưng Yên",
    "37": "Ninh Bình",
    "38": "Thanh Hóa",
    "40": "Nghệ An",
    "42": "Hà Tĩnh",
    "44": "Quảng Trị",
    "46": "Huế",
    "48": "Đà Nẵng",
    "51": "Quảng Ngãi",
    "52": "Gia Lai",
    "56": "Khánh Hòa",
    "66": "Đắk Lắk",
    "68": "Lâm Đồng",
    "75": "Đồng Nai",
    "79": "Hồ Chí Minh",
    "80": "Tây Ninh",
    "82": "Đồng Tháp",
    "86": "Vĩnh Long",
    "91": "An Giang",
    "92": "Cần Thơ",
    "96": "Cà Mau",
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
}