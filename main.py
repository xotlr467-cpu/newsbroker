from fastapi import FastAPI
import pymysql
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 모든 곳에서 접속 허용 (보안 문 활짝!)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. DB 접속 설정 (utf8mb4로 맞춤)
def get_db_connection():
    return pymysql.connect(
        host='127.0.0.1',
        user='root',
        password='9193',   # ★ 비밀번호 확인!
        db='news_db',
        charset='utf8mb4', # ★ 중요: 저장할 때랑 똑같이 맞춤
    )

@app.get("/")
def read_root():
    return {"message": "서버 정상 작동 중"}

@app.get("/news/analysis")
def get_analysis():
    conn = get_db_connection()
    try:
        # DB에서 뉴스 가져오기
        df = pd.read_sql("SELECT * FROM news", conn)
        
        # ★★★ [CCTV] 터미널에 판다스가 본 내용을 그대로 출력 ★★★
        print("\n" + "="*50)
        print("📢 [CCTV 작동] 판다스가 읽은 데이터 상위 5개:")
        print(df['title'].head(5)) 
        print("="*50 + "\n")
        # ★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★★

        if df.empty:
            return {"message": "데이터가 없습니다."}

        total_count = len(df)
        
        # 검색 테스트
        # 제목에 해당 단어가 포함되어 있으면 개수 세기
        ai_count = df['title'].str.contains('AI').sum()
        samsung_count = df['title'].str.contains('삼성').sum()
        
        # '이'는 거의 모든 문장에 들어가므로 테스트용으로 최고
        test_count = df['title'].str.contains('이').sum() 

        return {
            "total_news": int(total_count),
            "keywords": {
                "AI": int(ai_count),
                "삼성": int(samsung_count),
                "테스트(이)": int(test_count)
            },
            "info": "터미널(검은창)을 확인해보세요! 글자가 깨져보이나요?"
        }

    finally:
        conn.close()