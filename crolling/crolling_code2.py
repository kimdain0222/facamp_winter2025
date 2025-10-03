import json
from newspaper import Article
from newspaper.article import ArticleException

# ✅ 크롤링할 링크
link = 'https://sports.news.nate.com/view/20250220n19332'

# ✅ Newspaper3k로 기사 크롤링
try:
    article = Article(link, language='ko')
    article.download()
    article.parse()
except ArticleException as e:
    print(f"❌ 기사 크롤링 중 오류 발생: {e}")
    exit()  # 또는 다른 방식으로 예외 처리

# ✅ 크롤링한 데이터 정리
new_entry = {
    "title": article.title,
    "content": article.text,
    "url": article.url
}

# ✅ 기존 JSON 파일 불러오기 (없으면 새로 생성)
file_path = "./manager.json"

try:
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)  # 기존 데이터를 리스트로 불러오기
        if not isinstance(data, list):  # 혹시 리스트가 아니면 강제 변환
            data = []
except (FileNotFoundError, json.JSONDecodeError):
    data = []  # 파일이 없거나 JSON이 비어 있으면 빈 리스트로 초기화

# ✅ 새 데이터 추가
# URL 중복 확인
if not any(entry["url"] == new_entry["url"] for entry in data):
    data.append(new_entry)
    print("✅ 크롤링한 기사가 JSON 파일에 추가되었습니다!")
else:
    print("✅ 이미 저장된 기사입니다.")

# ✅ 변경된 데이터 다시 저장
with open(file_path, "w", encoding="utf-8") as file:
    json.dump(data, file, indent=4, ensure_ascii=False)