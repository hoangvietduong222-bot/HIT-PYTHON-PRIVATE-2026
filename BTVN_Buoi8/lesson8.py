import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["figure.figsize"] = (7, 4)
plt.rcParams["figure.dpi"] = 100

# Bài 1 · Đọc và kiểm tra dữ liệu
print("=== Bài 1 · Đọc và kiểm tra dữ liệu ===")
df = pd.read_csv("./sinhvien.csv")
print(df.head())
print("Số dòng, số cột:", df.shape)
print("\nSố sinh viên theo lớp:\n", df["class"].value_counts())

cols = ["giải tích", "triết", "dstt"]
print("\nSố điểm thiếu từng môn:\n", df[cols].isnull().sum())

# Bài 2 · Tính điểm trung bình và lọc sinh viên
print("\n=== Bài 2 · Tính điểm trung bình và lọc sinh viên ===")
df["average"] = (df["giải tích"] + df["triết"] + df["dstt"]) / 3

df_du = df.dropna(subset=["average"])
print("Số sinh viên đủ điểm:", len(df_du))
print("Số sinh viên thiếu điểm:", df["average"].isna().sum())

top3 = df_du.sort_values(by="average", ascending=False)[["name", "class", "average"]].head(3)
print("\nTop 3 sinh viên điểm cao nhất:")
print(top3.round({"average": 2}).to_string(index=False))

# Bài 3 · Xử lý thiếu trên bản sao
print("\n=== Bài 3 · Xử lý thiếu trên bản sao ===")
df_filled = df.copy()
df_filled[cols] = df_filled[cols].fillna(df_filled[cols].median())
df_filled["average"] = (df_filled["giải tích"] + df_filled["triết"] + df_filled["dstt"]) / 3

print("Trung vị từng môn:\n", df[cols].median())
print("Số average thiếu ở df_filled:", df_filled["average"].isna().sum())
print("Số average thiếu ở df gốc:", df["average"].isna().sum())

df_filled.to_csv("sinhvien_ketqua.csv", index=False, encoding="utf-8-sig")

#Bài 4 · Tổng hợp và vẽ biểu đồ
print("\n=== Bài 4 · Tổng hợp và vẽ biểu đồ ===")
diem_dstt_lop = df.groupby("class")["dstt"].mean()
print("Số điểm DSTT đã có:\n", df.groupby("class")["dstt"].count())
print("Điểm DSTT trung bình theo lớp:\n", diem_dstt_lop)

fig, axes = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
axes[0].bar(diem_dstt_lop.index, diem_dstt_lop.values, color="steelblue")
axes[0].set_title("Diem DSTT trung binh theo lop")
axes[0].set_xlabel("Lop")
axes[0].set_ylabel("Diem")
axes[0].set_ylim(0, 10)

axes[1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], edgecolor="black")
axes[1].set_title("Phan bo diem DSTT")
axes[1].set_xlabel("Diem")
axes[1].set_ylabel("So sinh vien")
axes[1].set_xticks([0, 2, 4, 6, 8, 10])

plt.savefig("bao_cao_diem.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

#Bài 5 · Biểu đồ đường: so sánh giờ tự học
print("\n=== Bài 5 · Biểu đồ đường: so sánh giờ tự học ===")
tuan = [1, 2, 3, 4, 5]
gio_an = [3, 5, 4, 6, 8]
gio_binh = [2, 3, 5, 5, 6]

plt.figure(figsize=(8, 4))
plt.plot(tuan, gio_an, color="tab:blue", marker="o", label="An")
plt.plot(tuan, gio_binh, color="tab:orange", marker="s", label="Binh")
plt.title("So gio tu hoc cua An va Binh")
plt.xlabel("Tuan")
plt.ylabel("So gio")
plt.xticks(tuan)
plt.legend()
plt.grid(alpha=0.3)
plt.savefig("gio_tu_hoc.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()
print("Nhận xét: An tăng nhanh hơn nhưng giảm nhẹ ở tuần 3; Binh tăng đều qua các tuần.")

# Bài 6 · Scatter: điểm hai môn theo lớp 
print("\n=== Bài 6 · Scatter: điểm hai môn theo lớp ===")
df_plot = df.dropna(subset=["giải tích", "dstt"])
print("Số sinh viên đủ điểm Giải tích và DSTT:", len(df_plot))

plt.figure()
for lop, mau in [("AI01", "tab:blue"), ("AI02", "tab:green"), ("AI03", "tab:red")]:
    nhom = df_plot[df_plot["class"] == lop]
    plt.scatter(nhom["giải tích"], nhom["dstt"], color=mau, label=lop, s=60)
plt.title("Diem Giai tich va DSTT theo lop")
plt.xlabel("Giai tich")
plt.ylabel("DSTT")
plt.xlim(0, 10)
plt.ylim(0, 10)
plt.legend()
plt.savefig("diem_hai_mon.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()
print("Nhận xét: Điểm Giải tích và DSTT tỉ lệ thuận; AI01 và AI02 ở nhóm điểm cao, AI03 thấp hơn.")

#Làm thêm · Hình tổng hợp 2x2 
fig, axes = plt.subplots(2, 2, figsize=(11, 8), layout="constrained")

axes[0, 0].bar(diem_dstt_lop.index, diem_dstt_lop.values, color="steelblue")
axes[0, 0].set_title("Diem DSTT trung binh theo lop")
axes[0, 0].set_xlabel("Lop")
axes[0, 0].set_ylabel("Diem")
axes[0, 0].set_ylim(0, 10)

axes[0, 1].hist(df["dstt"].dropna(), bins=[0, 2, 4, 6, 8, 10], edgecolor="black")
axes[0, 1].set_title("Phan bo diem DSTT")
axes[0, 1].set_xlabel("Diem")
axes[0, 1].set_ylabel("So sinh vien")
axes[0, 1].set_xticks([0, 2, 4, 6, 8, 10])

axes[1, 0].plot(tuan, gio_an, color="tab:blue", marker="o", label="An")
axes[1, 0].plot(tuan, gio_binh, color="tab:orange", marker="s", label="Binh")
axes[1, 0].set_title("So gio tu hoc cua An va Binh")
axes[1, 0].set_xlabel("Tuan")
axes[1, 0].set_ylabel("So gio")
axes[1, 0].set_xticks(tuan)
axes[1, 0].legend()
axes[1, 0].grid(alpha=0.3)

for lop, mau in [("AI01", "tab:blue"), ("AI02", "tab:green"), ("AI03", "tab:red")]:
    nhom = df_plot[df_plot["class"] == lop]
    axes[1, 1].scatter(nhom["giải tích"], nhom["dstt"], color=mau, label=lop, s=60)
axes[1, 1].set_title("Diem Giai tich va DSTT theo lop")
axes[1, 1].set_xlabel("Giai tich")
axes[1, 1].set_ylabel("DSTT")
axes[1, 1].set_xlim(0, 10)
axes[1, 1].set_ylim(0, 10)
axes[1, 1].legend()

plt.savefig("tong_quan_diem.png", dpi=150, bbox_inches="tight")
plt.show()
plt.close()

print("\n=== Nhận xét ===")
print("1. Lớp có điểm DSTT trung bình cao nhất:", diem_dstt_lop.idxmax())
print("2. Điền điểm thiếu không đổi điểm trung bình của 12 bạn đã đủ điểm; chỉ 3 bạn thiếu điểm trước đó mới có average.")
