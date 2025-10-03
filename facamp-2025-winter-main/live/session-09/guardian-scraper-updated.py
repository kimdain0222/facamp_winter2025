import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import time

def scrape_guardian():
    """
    The Guardian 웹사이트의 메인 페이지에서 뉴스 기사를 크롤링하는 함수
    """
    # 헤더 설정 강화
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36',
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
        'Accept-Language': 'en-US,en;q=0.5',
        'Connection': 'keep-alive',
    }
    
    url = 'https://www.theguardian.com/uk'
    
    try:
        # 디버깅을 위한 출력
        print(f"URL에 접속 시도: {url}")
        
        response = requests.get(url, headers=headers)
        response.raise_for_status()  # HTTP 오류 체크
        
        print(f"응답 상태 코드: {response.status_code}")
        print("HTML 파싱 시작...")
        
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # 새로운 HTML 구조에 맞게 수정
        articles = []
        
        # 여러 가지 가능한 기사 컨테이너 클래스를 시도
        article_elements = soup.find_all(['div', 'article'], class_=['fc-item__container', 'dcr-12f8xfx', 'js-click-to-nav-article'])
        
        print(f"발견된 기사 요소 수: {len(article_elements)}")
        
        for article in article_elements:
            try:
                # 여러 가지 가능한 제목 클래스를 시도
                title_element = (
                    article.find(['h3', 'span', 'div'], class_=['fc-item__title', 'dcr-12hvjy0']) or
                    article.find('a', class_=['dcr-1na5p3', 'dcr-1eu5lj3'])
                )
                
                if title_element:
                    title = title_element.get_text().strip()
                    
                    # 링크 찾기
                    link_element = article.find('a') or title_element
                    link = link_element.get('href', '')
                    
                    # 카테고리 찾기 (여러 가지 가능한 클래스 시도)
                    category_element = article.find(['span', 'div'], class_=['fc-item__kicker', 'dcr-1uwpn06', 'dcr-1feg5h5'])
                    category = category_element.get_text().strip() if category_element else 'N/A'
                    
                    articles.append({
                        'title': title,
                        'category': category,
                        'link': link,
                        'crawled_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                    })
                    
                    # 디버깅을 위한 출력
                    print(f"수집된 기사: {title[:50]}...")
            
            except Exception as e:
                print(f"기사 추출 중 오류 발생: {str(e)}")
                continue
        
        # DataFrame 생성
        df = pd.DataFrame(articles)
        
        if not df.empty:
            # CSV 파일로 저장
            filename = f'guardian_articles_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
            df.to_csv(filename, index=False, encoding='utf-8-sig')
            print(f"데이터가 {filename}에 저장되었습니다.")
        
        return df
    
    except Exception as e:
        print(f"크롤링 중 오류 발생: {str(e)}")
        return pd.DataFrame()

def main():
    print("The Guardian 웹사이트 크롤링을 시작합니다...")
    df = scrape_guardian()
    
    if not df.empty:
        print(f"\n크롤링 완료! 총 {len(df)} 개의 기사를 수집했습니다.")
        print("\n첫 5개 기사 미리보기:")
        print(df.head())
    else:
        print("\n크롤링 실패 또는 기사를 찾을 수 없습니다!")
        print("사이트 구조가 변경되었을 수 있습니다.")

if __name__ == "__main__":
    main()
