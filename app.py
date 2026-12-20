import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="centered")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
data = {
    "Họ và tên": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang",
    ],
    "Chuyên cần": [8, 9, 7, 10, 8, 6, 9, 8, 7, 10],
    "Giữa kì": [7, 8, 8, 9, 7, 7, 9, 8, 8, 9],
    "Cuối kì": [8, 9, 7, 9, 8, 6, 8, 7, 9, 10],
}
df = pd.DataFrame(data)
df["Tong_Ket"] = (
    df["Chuyên cần"] * 0.2
    + df["Giữa kì"] * 0.3
    + df["Cuối kì"] * 0.5
).round(2)
def xep_loai(dtk):
    if dtk >= 8.5:
        return "Giỏi"
    if dtk >= 7.0:
        return "Khá"
    if dtk >= 5.0:
        return "Trung bình"
    return "Yếu"
df["Xep_loai"] = df["Tong_Ket"].apply(xep_loai)
# 1. Bảng điểm của 10 sinh viên
st.subheader("1. Bảng điểm của 10 sinh viên")
st.dataframe(df, use_container_width=True, hide_index=True)
# 2. Thống kê lớp học
st.subheader("2. Thống kê lớp học")
diem_tb = df["Tong_Ket"].mean()
sv_cao = df.loc[df["Tong_Ket"].idxmax()]
sv_thap = df.loc[df["Tong_Ket"].idxmin()]
so_dat = (df["Tong_Ket"] >= 5).sum()
m1, m2, m3, m4 = st.columns(4)
m1.metric("Điểm TB lớp", f"{diem_tb:.2f}")
m2.metric("Cao nhất", f"{sv_cao['Họ và tên']} ({sv_cao['Tong_Ket']:.2f})")
m3.metric("Thấp nhất", f"{sv_thap['Họ và tên']} ({sv_thap['Tong_Ket']:.2f})")
m4.metric("Số SV đạt (≥ 5)", f"{so_dat}/{len(df)}")
# 3. Tra cứu điểm từng sinh viên
st.subheader("3. Tra cứu điểm từng sinh viên")
ten_sv = st.selectbox("Chọn một sinh viên:", df["Họ và tên"])
sv = df[df["Họ và tên"] == ten_sv].iloc[0]
c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Chuyên cần", sv["Chuyên cần"])
c2.metric("Giữa kì", sv["Giữa kì"])
c3.metric("Cuối kì", sv["Cuối kì"])
c4.metric("Tổng kết", f"{sv['Tong_Ket']:.2f}".rstrip("0").rstrip("."))
c5.metric("Xếp loại", sv["Xep_loai"])
# 4. Biểu đồ điểm tổng kết của 10 sinh viên
st.subheader("4. Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots(figsize=(8.5, 5.2))
ax.barh(df["Họ và tên"], df["Tong_Ket"], color="#5599FF")
ax.invert_yaxis()
ax.set_title("Biểu đồ điểm tổng kết của 10 sinh viên", fontweight="bold")
ax.set_xlabel("Điểm tổng kết")
ax.set_xlim(0, 10.0)
ax.set_xticks([0.0, 2.5, 5.0, 7.5, 10.0])
ax.grid(axis="x", linestyle="--", alpha=0.45)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
plt.tight_layout()
st.pyplot(fig)
st.markdown(
    """
    <div style="text-align: center; font-size: 12px; color: gray; margin-top: 24px;">
        Người tạo ứng dụng: <b>Nguyễn Thị Cẩm Nhân</b> — MSSV: 082308007679
    </div>
    """,
    unsafe_allow_html=True,
)