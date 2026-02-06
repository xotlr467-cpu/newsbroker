import pymysql

# 1. DB 접속
conn = pymysql.connect(
    host='127.0.0.1',
    user='root',
    password='9193',   # ★ 비밀번호 확인
    db='news_db',      # ★ 여기가 중요합니다! HeidiSQL이랑 같은 DB인지 확인!
    charset='utf8mb4',
    cursorclass=pymysql.cursors.DictCursor
)

try:
    with conn.cursor() as cursor:
        print("======== [파이썬이 보는 DB 데이터] ========")
        
        # 2. 뉴스 5개만 가져와보기
        sql = "SELECT id, title FROM news ORDER BY id DESC LIMIT 5"
        cursor.execute(sql)
        result = cursor.fetchall()

        # 3. 한 줄씩 정직하게 출력하기
        for row in result:
            print(f"ID: {row['id']}  |  제목: {row['title']}")

        print("========================================")

finally:
    conn.close()