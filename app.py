import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st
st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
data = {
    "Họ và tên": [
        "An", "Bình", "Chi", "Dũng", "Hà",
        "Lan", "Minh", "Nam", "Phúc", "Trang",
    ],
    "Chuyên cần": [8, 9, 7, 10, 8, 6, 9, 8, 7, 10],
    "Giữa kỳ": [7, 8, 8, 9, 7, 7, 9, 8, 8, 9],
    "Cuối kỳ": [8, 9, 7, 9, 8, 6, 8, 7, 9, 10],
}
df = pd.DataFrame(data)
st.subheader("BẢNG ĐIỂM SINH VIÊN")
st.dataframe(df, use_container_width=True)
df["Tổng kết"] = (
    df["Chuyên cần"] * 0.2
    + df["Giữa kỳ"] * 0.3
    + df["Cuối kỳ"] * 0.5
)
def xep_loai(dtk):
    if dtk >= 8.5:
        return "Giỏi"
    elif 7.0 <= dtk < 8.5:
        return "Khá"
    elif 5.0 <= dtk < 7.0:
        return "Trung bình"
    else:
        return "Yếu"
df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)
st.subheader("BẢNG ĐIỂM TỔNG KẾT & XẾP LOẠI")
st.dataframe(df, use_container_width=True)
diemtb = df["Tổng kết"].mean()
svcaonhat = df.loc[df["Tổng kết"].idxmax()]
svthapnhat = df.loc[df["Tổng kết"].idxmin()]
sosvdat = (df["Tổng kết"] >= 5).sum()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Điểm trung bình", f"{diemtb:.2f}")
col2.metric(
    "Điểm cao nhất",
    f"{svcaonhat['Họ và tên']} ({svcaonhat['Tổng kết']:.2f})",
)
col3.metric(
    "Điểm thấp nhất",
    f"{svthapnhat['Họ và tên']} ({svthapnhat['Tổng kết']:.2f})",
)
col4.metric("Số SV đạt (>= 5)", f"{sosvdat}/{len(df)}")
st.subheader("THÔNG TIN CHI TIẾT SINH VIÊN")
ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df["Họ và tên"]
)
sv = df[df["Họ và tên"] == ten_sv].iloc[0]

st.write("Họ và tên:", sv["Họ và tên"])
st.write("Điểm chuyên cần:", sv["Chuyên cần"])
st.write("Điểm giữa kỳ:", sv["Giữa kỳ"])
st.write("Điểm cuối kỳ:", sv["Cuối kỳ"])
st.write("Điểm tổng kết:", round(sv["Tổng kết"], 2))
st.write("Xếp loại:", sv["Xếp loại"])
fig, ax = plt.subplots(figsize=(10, 6))
ax.barh(df["Họ và tên"], df["Tổng kết"])
ax.set_title("ĐIỂM TỔNG KẾT CỦA 10 SINH VIÊN")
ax.set_xlabel("Điểm tổng kết")
ax.set_ylabel("Họ tên sinh viên")
ax.set_xlim(0, 10)
plt.tight_layout()
st.pyplot(fig)
st.divider()
st.markdown(
    """
    <div style="text-align: center; font-size: 12px; color: gray;">
        Người tạo ứng dụng: Nguyễn Thị Cẩm Nhân<br>
        MSSV: 082308007679
    </div>
    """,
    unsafe_allow_html=True
)