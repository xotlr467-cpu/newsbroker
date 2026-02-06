import pymysql
import requests
from bs4 import BeautifulSoup

# 1. MariaDB 접속 (비밀번호 확인 필수!)
conn = pymysql.connect(
    host='127.0.0.1',
    user='root',
    password='9193', # ★ 선생님 비밀번호
    charset='utf8mb4' # 한글 깨짐 방지 핵심 설정
)

# try 문 시작 (짝꿍 finally가 맨 아래에 있어야 함)
try:
    with conn.cursor() as cursor:
        print("🔨 [1단계] 기존 DB 삭제 및 재설치 중...")
        
        # 기존 DB 삭제 (완전 초기화)
        cursor.execute("DROP DATABASE IF EXISTS news_db")
        
        # 한글 전용(utf8mb4)으로 DB 생성
        cursor.execute("CREATE DATABASE news_db CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci")
        print("✅ DB 재생성 완료 (한글 지원)")

        # 방금 만든 DB 선택
        cursor.execute("USE news_db")

        # 테이블 만들기
        print("🔨 [2단계] 뉴스 테이블 생성 중...")
        cursor.execute("""
            CREATE TABLE news (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                link VARCHAR(255)
            )
        """)
        
        # 크롤링 및 저장
        print("📰 [3단계] 뉴스 수집 및 저장 시작...")
        url = "https://news.naver.com/section/105"
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, headers=headers)
        soup = BeautifulSoup(response.text, "html.parser")
        titles = soup.select(".sa_text_strong")
        
        count = 0
        for title in titles:
            text = title.get_text().strip()
            if not text:
                continue
            
            # 데이터 저장
            sql = "INSERT INTO news (title) VALUES (%s)"
            cursor.execute(sql, (text,))
            count += 1
            
        conn.commit()
        # 이 print문은 try 블록 안쪽(들여쓰기 된 상태)에 있어야 안전합니다.
        print(f"🎉 [완료] 총 {count}개의 뉴스가 '깨끗한 한글'로 저장되었습니다!")

# ★ 여기가 중요합니다! try와 줄을 맞춰서 finally가 있어야 합니다.
finally:
    if conn:
        conn.close()