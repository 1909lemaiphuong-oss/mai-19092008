import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st


st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

data = {
    "Họ tên": [
        "An",
        "Bình",
        "Chi",
        "Dũng",
        "Hà",
        "Lan",
        "Minh",
        "Nam",
        "Phúc",
        "Trang",
    ],
    "Chuyên cần": [8.5, 9.0, 7.0, 9.5, 8.0, 6.5, 9.0, 7.5, 8.0, 9.5],
    "Giữa kỳ": [7.5, 8.0, 6.5, 9.0, 7.0, 5.5, 8.5, 7.0, 7.5, 9.0],
    "Cuối kỳ": [8.0, 8.0, 6.5, 9.0, 7.2, 6.0, 8.5, 6.8, 7.5, 9.5],
}
df = pd.DataFrame(data)

df["Tổng kết"] = (
    0.2 * df["Chuyên cần"] + 0.3 * df["Giữa kỳ"] + 0.5 * df["Cuối kỳ"]
).round(2)


def xep_loai(diem):
    if diem >= 8.5:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    return "Yếu"


df["Xếp loại"] = df["Tổng kết"].apply(xep_loai)

st.subheader("Bảng điểm của 10 sinh viên")
st.dataframe(df, hide_index=True, use_container_width=True)

diem_tb = df["Tổng kết"].mean()
max_diem = df["Tổng kết"].max()
min_diem = df["Tổng kết"].min()
sv_cao_nhat = ", ".join(df.loc[df["Tổng kết"] == max_diem, "Họ tên"])
sv_thap_nhat = ", ".join(df.loc[df["Tổng kết"] == min_diem, "Họ tên"])
so_sv_dat = (df["Tổng kết"] >= 5.0).sum()

st.subheader("Thống kê lớp học")
st.write(f"- **Điểm trung bình của lớp:** {diem_tb:.2f}")
st.write(f"- **Sinh viên có điểm tổng kết cao nhất:** {sv_cao_nhat} ({max_diem} điểm)")
st.write(f"- **Sinh viên có điểm tổng kết thấp nhất:** {sv_thap_nhat} ({min_diem} điểm)")
st.write(f"- **Số sinh viên đạt (điểm tổng kết ≥ 5):** {so_sv_dat}")

st.subheader("Tra cứu điểm sinh viên")
sinh_vien_chon = st.selectbox("Chọn sinh viên:", df["Họ tên"])
du_lieu_sv = df.loc[df["Họ tên"] == sinh_vien_chon].iloc[0]

st.write(f"**Chuyên cần:** {du_lieu_sv['Chuyên cần']}")
st.write(f"**Giữa kỳ:** {du_lieu_sv['Giữa kỳ']}")
st.write(f"**Cuối kỳ:** {du_lieu_sv['Cuối kỳ']}")
st.write(f"**Tổng kết:** {du_lieu_sv['Tổng kết']}")
st.write(f"**Xếp loại:** {du_lieu_sv['Xếp loại']}")

st.subheader("Biểu đồ điểm tổng kết của 10 sinh viên")
fig, ax = plt.subplots()
ax.barh(df["Họ tên"], df["Tổng kết"], color="#4A90E2")
ax.invert_yaxis()
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Điểm")
ax.set_ylabel("Sinh viên")
ax.set_xlim(0, 10)
st.pyplot(fig)
plt.close(fig)

st.markdown("---")
st.caption("Họ và tên: Lê Mai Phương - MSSV: 044308001949")
