import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Hàm tính các giá trị thống kê chính
def thong_ke(s):
    s = s.dropna()
    n = len(s)
    return pd.Series({
        "Số thí sinh":f"{n:,}", # Số lượng thí sinh tham gia thi
        "Điểm trung bình":f"{s.mean():.2f}", # Điểm trung bình
        "Trung vị":f"{s.median():g}", # Trung bình
        "Mode":f"{s.mode().iloc[0]:g}", # Mode
        "Độ lệch chuẩn":f"{s.std():.2f}", # Độ lệch chuẩn
        "Max":f"{s.max()}", # Điểm cao nhất
        "Min":f"{s.min()}", # Điểm thấp nhất
        "ĐLC tuyệt đối TB":f"{(s - s.mean()).abs().mean():.2f}", # Độ lệch tuyệt đối trung bình
        "Q1":f"{s.quantile(0.25):g}", # Tứ phân vị thứ nhất
        "Q3":f"{s.quantile(0.75):g}", # Tứ phân vị thứ ba
        "Số điểm dưới trung bình":f"{(s < 5).sum():,g}", # Số điểm dưới trung bình
        "Tỉ lệ dưới trung bình":f"{(s < 5).mean()*100:.2f}%", # Phần trăm số điểm dưới trung bình
        "Số điểm liệt":f"{(s <= 1).sum():,g}", # Tổng số điểm liệt
        "Tỉ lệ điểm liệt":f"{(s <= 1).mean()*100:.2f}%", # Phần trăm số điểm liệt
        "Số điểm giỏi":f"{(s >= 8).sum():,g}", # Tổng số điểm giỏi
        "Tỉ lệ điểm giỏi":f"{(s >= 8).mean()*100:.2f}%", # Phần trăm số điểm giỏi
        "Số điểm 10":f"{(s == 10).sum():,g}" # Tổng số điểm 10
    })

#Hàm chia khoảng và đếm cho đồ thị
def chia_khoang_va_dem(s,max):
    s = s.dropna()
    bins = np.arange(0,max + 0.5,0.5)
    nhan = [f"[{bins[0]:g}, {bins[1]:g}]"] + [f"[{bins[i]:g}, {bins[i+1]:g}]" for i in range(1,len(bins)-1)]
    nhom = pd.cut(s, bins=bins, labels=nhan, include_lowest=True)
    dem = nhom.value_counts().sort_index()
    return nhom,dem

#Hàm vẽ đồ thị
def ve_do_thi(ket_qua_thong_ke,nhom,dem,ten_mon):
    fig, (ax, ax_bang) = plt.subplots(1, 2, figsize=(16,9), gridspec_kw={"width_ratios":[3,1]})

    cot = ax.bar(dem.index.astype(str), dem.values, edgecolor="white")
    ax.bar_label(cot, labels=[f"{v:,}" for v in dem.values], fontsize=11, rotation=90, padding=3)
    ax.tick_params(axis="x", rotation=60,labelsize=12)
    ax.set_ylim(0, dem.max() * 1.15)
    ax.set_title(f"Phổ điểm môn {ten_mon}")
    ax.set_xlabel("Khoảng điểm")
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