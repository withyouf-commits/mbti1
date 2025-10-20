import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# 🌍 페이지 설정
st.set_page_config(page_title="국가별 MBTI 분포 시각화", page_icon="🌍", layout="centered")

# 🧭 제목 및 설명
st.title("🌍 국가별 MBTI 유형 분포 대시보드")
st.markdown("""
전 세계 158개국의 MBTI 16유형 비율을 시각화한 데이터입니다.  
국가를 선택하면 해당 국가의 MBTI 비율이 막대그래프로 표시됩니다.
""")

# 📂 데이터 불러오기
@st.cache_data
def load_data():
    df = pd.read_csv("countriesMBTI_16types.csv")
    return df

df = load_data()

# 🌏 국가 선택
country_list = sorted(df["Country"].unique())
selected_country = st.selectbox("국가를 선택하세요", country_list)

# 📊 선택한 국가 데이터 가공
country_data = df[df["Country"] == selected_country].T
country_data = country_data.reset_index()
country_data.columns = ["MBTI", "비율"]
country_data = country_data.iloc[1:]  # 첫 행(Country) 제외
country_data["비율"] = country_data["비율"].astype(float) * 100
country_data = country_data.sort_values(by="비율", ascending=False)

# 🎨 색상 설정 (1등은 빨간색, 나머지는 점차 연한 그라데이션)
colors = ["#FF4C4C"] + px.colors.sequential.OrRd[2:][::-1][:len(country_data)-1]

# 🧱 그래프 생성
fig = go.Figure()

fig.add_trace(
    go.Bar(
        x=country_data["MBTI"],
        y=country_data["비율"],
        marker=dict(color=colors),
        text=[f"{v:.1f}%" for v in country_data["비율"]],
        textposition="outside",
    )
)

fig.update_layout(
    title=f"🇨🇳 {selected_country}의 MBTI 유형별 비율",
    xaxis_title="MBTI 유형",
    yaxis_title="비율 (%)",
    template="simple_white",
    uniformtext_minsize=8,
    uniformtext_mode="hide",
    yaxis=dict(showgrid=True, gridcolor="lightgray"),
)

# 🧩 그래프 출력
st.plotly_chart(fig, use_container_width=True)

# 📋 데이터 보기 옵션
with st.expander("📊 원본 데이터 보기"):
    st.dataframe(country_data, use_container_width=True)
