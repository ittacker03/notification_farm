import re
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

# unused class
class Web_Crawler:
    def __init__(self, start_url):
        self.start_url = start_url
        self.soup = None
        self.get_html()

    def get_html(self):
        response = requests.get(self.start_url, timeout=10)
        response.raise_for_status()
        self.soup = BeautifulSoup(response.text, "html.parser")

class STnotice_Crawler(Web_Crawler):
    def __init__(self):
        super().__init__(start_url = 'https://www.seoultech.ac.kr/service/info/matters/?allboard=true&bidx=6112&bnum=6112&page=1&size=12')
        self.page = 1
        self.notice_list = []
        self.extract_notices()
    def extract_notices(self):
        self.get_html()
        for notice in self.soup.find_all("tr", class_="body_tr"):
            num = notice.find_all("td")[0].get_text(strip=True)
            title = notice.find_all("td")[1].get_text(strip=True)
            end_url = notice.find_all("td")[1].find("a")["href"]
            writer = notice.find_all("td")[3].get_text(strip=True)
            date = notice.find_all("td")[4].get_text(strip=True)
            views = notice.find_all("td")[5].get_text(strip=True)

            if title and "do=commonview" in end_url:
                notice_url = urljoin(self.start_url, end_url)

                self.notice_list.append({
                    "num": num,
                    "title": title,
                    "url": notice_url,
                    "writer": writer,
                    "date": date,
                    "views": views
                })
    def set_page(self, page):
        self.page = page
        self.start_url = f'https://www.seoultech.ac.kr/service/info/matters/?allboard=true&bidx=6112&bnum=6112&page={self.page}&size=12'
        self.notice_list.clear()
        self.extract_notices()
    def get_notices(self):
        return self.notice_list

class Dormitory_Crawler(Web_Crawler):
    def __init__(self):
        super().__init__(start_url='https://housing.seoultech.ac.kr/community/notice?bidx=58596&boardFilter=&bnum=58596&page=1&size=8&searchtype=1&searchtext=')
        self.page = 1
        self.notice_list = []
        self.extract_notices()
    def extract_notices(self):
        self.get_html()
        for notice in self.soup.find_all("div", class_="list"):
            heading = notice.find("h2")
            title_link = heading.find("a") if heading else None
            if title_link is None:
                continue

            title = title_link.get_text(" ", strip=True)
            end_url = title_link.get("href", "")
            num_match = re.match(r"No\.(\d+)\s*", title)
            num = num_match.group(1) if num_match else ""
            if num_match:
                title = title[num_match.end():].strip()

            date_element = notice.find("div", class_="date")
            date_text = date_element.get_text(" ", strip=True) if date_element else ""
            date_match = re.search(r"등록날짜\s*:\s*([\d-]+)", date_text)
            views_match = re.search(r"조회수\s*:\s*([\d,]+)", date_text)

            if title and "do=commonview" in end_url:
                notice_url = urljoin(self.start_url, end_url)
                self.notice_list.append({
                    "num": num,
                    "title": title,
                    "url": notice_url,
                    "date": date_match.group(1) if date_match else "",
                    "views": views_match.group(1) if views_match else ""
                })
    def set_page(self, page):
        self.page = page
        self.start_url = f'https://housing.seoultech.ac.kr/community/notice?bidx=58596&boardFilter=&bnum=58596&page={self.page}&size=8&searchtype=1&searchtext='
        self.notice_list.clear()
        self.extract_notices()
    def get_notices(self):
        return self.notice_list

class CSnotice_Crawler(Web_Crawler):
    def __init__(self):
        super().__init__(start_url='https://computer.seoultech.ac.kr/info/notice?profboardidx=0&bidx=58476&bnum=58476&allboard=false&page=1&size=6&searchtype=1&searchtext=')
        self.page = 1
        self.notice_list = []
        self.extract_notices()
    def extract_notices(self):
        self.get_html()
        for notice in self.soup.find_all("tr", class_="body_tr"):
            cells = notice.find_all("td")
            num = cells[0].get_text(strip=True)
            title = cells[1].get_text(strip=True)
            end_url = cells[1].find("a")["href"]
            writer = cells[3].get_text(strip=True)
            date = cells[4].get_text(strip=True)
            views = cells[5].get_text(strip=True)

            if title and "do=view" in end_url:
                notice_url = urljoin(self.start_url, end_url)
                self.notice_list.append({
                    "num": num,
                    "title": title,
                    "url": notice_url,
                    "writer": writer,
                    "date": date,
                    "views": views
                })
    def set_page(self, page):
        self.page = page
        self.start_url = f'https://computer.seoultech.ac.kr/info/notice?profboardidx=0&bidx=58476&bnum=58476&allboard=false&page={self.page}&size=6&searchtype=1&searchtext='
        self.notice_list.clear()
        self.extract_notices()
    def get_notices(self):
        return self.notice_list
