# streamlit_app.py
st.title("Seoul — Top 10 Tourist Spots (popular with foreign visitors)")
st.markdown("공식적이고 교육용 설명이 포함된 인터랙티브 지도입니다.")


# Top 10 관광지 (명칭, 위도, 경도, 간단 설명(영문))
LOCATIONS = [
{"name": "Gyeongbokgung Palace (경복궁)", "lat": 37.579617, "lon": 126.977041, "desc": "Historic Joseon royal palace."},
{"name": "N Seoul Tower (N서울타워)", "lat": 37.5511694, "lon": 126.9882266, "desc": "Observation tower with city views."},
{"name": "Myeongdong (명동)", "lat": 37.560980, "lon": 126.986016, "desc": "Major shopping & street food district."},
{"name": "Bukchon Hanok Village (북촌한옥마을)", "lat": 37.582600, "lon": 126.983000, "desc": "Traditional hanok houses in central Seoul."},
{"name": "Insadong (인사동)", "lat": 37.574345, "lon": 126.986018, "desc": "Arts, antiques and traditional culture street."},
{"name": "Dongdaemun Design Plaza (DDP, 동대문디자인플라자)", "lat": 37.5662952, "lon": 127.0093527, "desc": "Futuristic architecture & night market nearby."},
{"name": "Hongdae / Hongik University Area (홍대)", "lat": 37.556264, "lon": 126.922112, "desc": "Youth culture, cafes and street performances."},
{"name": "Lotte World Tower (롯데월드타워)", "lat": 37.513054, "lon": 127.102490, "desc": "Korea's tallest tower with observation deck."},
{"name": "Changdeokgung Palace & Huwon (창덕궁)", "lat": 37.579617, "lon": 126.991021, "desc": "UNESCO-listed palace and secret garden."},
{"name": "Namdaemun Market (남대문시장)", "lat": 37.559517, "lon": 126.977021, "desc": "Large traditional market for shopping & food."},
]


# 기본 맵 설정
seoul_lat, seoul_lon = 37.5665, 126.9780
m = folium.Map(location=[seoul_lat, seoul_lon], zoom_start=12, control_scale=True)


# MarkerCluster 사용
marker_cluster = MarkerCluster().add_to(m)
for i, loc in enumerate(LOCATIONS, start=1):
popup_html = f"<b>{loc['name']}</b><br>{loc['desc']}"
folium.Marker(
location=[loc['lat'], loc['lon']],
popup=folium.Popup(popup_html, max_width=300),
tooltip=f"{i}. {loc['name']}",
icon=folium.Icon(icon='info-sign')
).add_to(marker_cluster)


# 사이드바: 장소 선택 -> 맵 포커스
st.sidebar.header("Controls")
place_names = [f"{idx+1}. {loc['name']}" for idx, loc in enumerate(LOCATIONS)]
selected = st.sidebar.selectbox("Focus on spot", ["-- 전체 보기 --"] + place_names)


if selected != "-- 전체 보기 --":
idx = int(selected.split('.')[0]) - 1
sel = LOCATIONS[idx]
m.location = [sel['lat'], sel['lon']]
m.zoom_start = 15
# 임시로 선택된 위치에 CircleMarker를 표시
folium.CircleMarker(location=[sel['lat'], sel['lon']], radius=60, color='#3186cc', fill=True, fill_opacity=0.1).add_to(m)


# 맵을 화면 중앙(메인 컬럼)에 표시
st.subheader("Interactive Map")
map_data = st_folium(m, width=1000, height=700)


# HTML로 다운로드 제공(사용자가 공유/저장할 수 있도록)
with tempfile.NamedTemporaryFile(suffix='.html', delete=False) as tmp:
m.save(tmp.name)
tmp_path = tmp.name


st.download_button(label="Download map as HTML", data=open(tmp_path,'rb'), file_name='seoul_top10_map.html', mime='text/html')


st.markdown("---")
st.caption("데이터 출처: 공공 관광정보 및 일반적 인기 지표 종합(예시용). 좌표는 위도/경도 표준이다.")
