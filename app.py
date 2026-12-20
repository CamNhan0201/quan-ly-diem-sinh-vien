import pandas as pd
import matplotlib.pyplot as plt
data = {
    "Họ và tên": ["An", "Bình", "Chi", "Dũng", "Hà",
               "Lan", "Minh", "Nam", "Phúc", "Trang"],

    "Chuyên cần": [8, 9, 7, 10, 8, 6, 9, 8, 7, 10],

    "Giữa kỳ": [7, 8, 8, 9, 7, 7, 9, 8, 8, 9],

    "Cuối kỳ": [8, 9, 7, 9, 8, 6, 8, 7, 9, 10]
}

df = pd.DataFrame(data)
print("BẢNG ĐIỂM SINH VIÊN")
display(df)
df["Tổng kết"] = (
    df["Chuyên cần"] * 0.2 +
    df["Giữa kỳ"] * 0.3 +
    df["Cuối kỳ"] * 0.5
)
display(df)
def xep_loai(dtk):
    if dtk >= 8.5:
        return "Giỏi"
    elif 7.0<=dtk<8.5:
        return "Khá"
    elif 5.0<=dtk<7.0:
        return "Trung bình"
    else:
        return "Yếu"
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
display(df)
diemtb = df["Tổng kết"].mean()
svcaonhat = df.loc[df["Tổng kết"].idxmax()]
svthapnhat = df.loc[df["Tổng kết"].idxmin()]
sosvdat = (df["Tổng kết"] >= 5).sum()
print("Điểm trung bình của lớp: ", diemtb)
print("Sinh viên có điểm cao nhất: ",
      svcaonhat["Họ và tên"],
      svcaonhat["Tổng kết"])
print("Sinh viên có điểm thấp nhất: ",
      svthapnhat["Họ và tên"],
      svthapnhat["Tổng kết"])
print("Số sinh viên đạt: ", sosvdat)
plt.figure(figsize=(10, 6))
plt.barh(df["Họ và tên"], df["Tổng kết"])
plt.title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
plt.xlabel("Điểm tổng kết")
plt.ylabel("Họ tên sinh viên")
plt.xlim(0, 10)
plt.show()