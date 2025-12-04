import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 페이지 설정
st.set_page_config(page_title="Recruit Dashboard")

# 1. 제목
st.title("Title")

# 2. 버튼 클릭 시 동작
if st.button("Recruit Searching"):
    try:
        # 데이터 로드
        df_saramin = pd.read_csv("data_tmp/data_saramin.csv")
        df_jobkorea = pd.read_csv("data_tmp/data_jobkorea.csv")
        
        # 데이터 병합
        df_combined = pd.concat([df_saramin, df_jobkorea], ignore_index=True)
        
        # 3. 통합 데이터프레임 출력
        st.dataframe(df_combined)
        
        # ---------------------------------------------------------
        # 4. 통계 집계 (개수 및 비율)
        # ---------------------------------------------------------
        # Site별 개수 세기
        site_counts = df_combined['Site'].value_counts().reset_index()
        site_counts.columns = ['Site', 'Count']
        
        # 비율 계산
        total_count = site_counts['Count'].sum()
        site_counts['Ratio'] = round((site_counts['Count'] / total_count) * 100, 2)
        
        st.dataframe(site_counts)

        # ---------------------------------------------------------
        # 5. 파이 차트 시각화
        # ---------------------------------------------------------
        st.write("### Recruitment Ratio")
        
        fig, ax = plt.subplots()
        # 색상 설정 (사람인, 잡코리아 구분)
        colors = ['#66b3ff', '#99ff99'] 
        
        ax.pie(
            site_counts['Count'], 
            labels=site_counts['Site'], 
            autopct='%1.1f%%', 
            startangle=90, 
            colors=colors[:len(site_counts)]
        )
        ax.axis('equal') # 원형 유지
        
        st.pyplot(fig)

    except FileNotFoundError:
        st.error("CSV 파일이 없습니다. data_tmp 폴더에 크롤링 데이터가 있는지 확인해주세요.")