import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="University Dashboard", layout="wide")

# Cargar datos
df = pd.read_csv("university_student_data.csv")

st.title("University Student Data Dashboard")

# Sidebar - filtros
st.sidebar.header("Filters")

years = sorted(df["Year"].unique())
selected_years = st.sidebar.multiselect("Select Year(s)", years, default=years)

terms = sorted(df["Term"].unique())
selected_terms = st.sidebar.multiselect("Select Term(s)", terms, default=terms)

# Filtrado dinámico
df_filtered = df[(df["Year"].isin(selected_years)) & (df["Term"].isin(selected_terms))]

# Retención a lo largo del tiempo
st.subheader("Retention Rate Over Time")
fig1 = px.line(df_filtered, x="Year", y="Retention Rate (%)", markers=True)
st.plotly_chart(fig1, use_container_width=True)

# Satisfacción por año
st.subheader("Student Satisfaction by Year")
fig2 = px.bar(df_filtered, x="Year", y="Student Satisfaction (%)")
st.plotly_chart(fig2, use_container_width=True)

# Comparación entre términos
st.subheader("Enrollment Comparison (Spring vs Fall)")
fig3 = px.bar(df_filtered, x="Term", y="Enrolled")
st.plotly_chart(fig3, use_container_width=True)
