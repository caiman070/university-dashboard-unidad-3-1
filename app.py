import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="University Dashboard", layout="wide")

# Cargar datos
df = pd.read_csv("university_student_data.csv")

st.title("University Student Data Dashboard")

# Sidebar - filtros
year_list = sorted(df["Year"].unique())
year = st.sidebar.selectbox("Select Year", year_list)

term_list = sorted(df["Term"].unique())
term = st.sidebar.selectbox("Select Term", term_list)

df_filtered = df[(df["Year"] == year) & (df["Term"] == term)]

# Retención a lo largo del tiempo
st.subheader("Retention Rate Over Time")
fig1 = px.line(df, x="Year", y="Retention Rate (%)", markers=True)
st.plotly_chart(fig1, use_container_width=True)

# Satisfacción por año
st.subheader("Student Satisfaction by Year")
fig2 = px.bar(df, x="Year", y="Student Satisfaction (%)")
st.plotly_chart(fig2, use_container_width=True)

# Comparación entre términos
st.subheader("Enrollment Comparison (Spring vs Fall)")
fig3 = px.bar(df, x="Term", y="Enrolled")
st.plotly_chart(fig3, use_container_width=True)
