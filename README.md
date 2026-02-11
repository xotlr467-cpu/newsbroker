# 🚀 SmartArchive: 뉴스 데이터 시각화 대시보드

> 네이버 뉴스를 실시간으로 수집하고, 핵심 키워드와 트렌드를 분석하여 한눈에 보여주는 시각화 대시보드입니다.

---

## 📅 Project Overview
- **목표**: 분야별 뉴스 트렌드 분석 및 키워드 시각화
- **진행 상황**: v0.1 (기본 크롤링 및 대시보드 구현 완료)
- **주요 기능**:
  - IT, 정치, 경제 등 카테고리별 실시간 뉴스 수집
  - 뉴스 제목 키워드 빈도수 분석
  - Chart.js 기반의 막대 그래프 시각화
  - React를 활용한 SPA(Single Page Application) 구조

## 🛠 Tech Stack
### Language & Database
- **Python 3.12**
- **MariaDB** (Charset: `utf8mb4`)

### Backend & Analysis
- **FastAPI**: RESTful API 서버 구축
- **Pandas**: 데이터 분석 및 가공
- **BeautifulSoup4**: 뉴스 데이터 스크래핑

### Frontend
- **React** (Component-based architecture)
- **Tailwind CSS**: 스타일링
- **Chart.js**: 데이터 시각화

---

## 🛠️ Implementation Details (v0.1)

### 1. Database & Crawler
- `news_db` 구축 및 `utf8mb4` 설정을 통한 한글 깨짐 방지.
- 뉴스 섹션 상단 노출 기사에 가중치를 부여하는 **'인기도 시뮬레이션'** 로직 적용.
- `upgrade_db.py`를 통한 DB 초기화 및 수집 프로세스 모듈화.

### 2. Backend API
- `/news/dashboard/{category}` 엔드포인트: 카테고리별 데이터 제공.
- `Counter` 모듈을 활용한 실시간 키워드 분석 로직 구현.
- CORS 설정을 통해 프론트엔드 통신 허용.

### 3. Frontend Dashboard
- 카테고리 탭 클릭 시 비동기(`fetch`) 데이터 갱신.
- 키워드 TOP 5 막대 그래프 및 급상승 기사 리스트 구현.

---

## 🚀 Future Roadmap
- [ ] `upgrade_db.py` 섹션별 루프 및 랭킹 로직 고도화
- [ ] 3단 레이아웃 UI 개선 (도넛 차트 추가)
- [ ] 1시간 주기 자동 스케줄러 설정 (Automation)