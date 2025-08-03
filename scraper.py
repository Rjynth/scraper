# scraper.py

import re
import requests
from bs4 import BeautifulSoup
from typing import List, Dict

BASE_URL   = "http://rostender.info"
SEARCH_URL = BASE_URL + "/extsearch"

def fetch_tenders(max_count: int = 100) -> List[Dict]:
    """
    Скачивает первые max_count тендеров со страницы расширенного поиска rostender.info.
    Возвращает список словарей с полями:
    - number   : номер тендера
    - link     : полная ссылка на страницу тендера
    - buyer    : организатор (в открытой части сайта обычно скрыт, оставляем пустым)
    - goods    : наименование / предмет тендера
    - end_date : дата и время окончания приёма заявок (формат DD.MM.YYYY HH:MM)
    """
    tenders = []
    page = 1

    while len(tenders) < max_count:
        resp = requests.get(SEARCH_URL, params={"page": page})
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # все ссылки на тендеры вида /region/.../<id>-tender-...
        links = soup.find_all(
            "a",
            href=re.compile(r"^/region/[^/]+/[^/]+/\d+-tender-")
        )
        if not links:
            break

        for link in links:
            if len(tenders) >= max_count:
                break

            # наименование тендера
            goods = link.get_text(strip=True)

            # номер тендера ищем в ближайшей предыдущей строке
            num_text = link.find_previous(string=re.compile(r"№\s*\d+"))
            number = ""
            if num_text:
                m = re.search(r"№\s*(\d+)", num_text)
                number = m.group(1) if m else ""

            # полная ссылка
            full_link = BASE_URL + link["href"]

            # дата окончания приёма заявок
            end_text = link.find_next(string=re.compile(r"Окончание"))
            end_date = ""
            if end_text:
                m2 = re.search(r"(\d{2}\.\d{2}\.\d{4}\s*\d{2}:\d{2})", end_text)
                end_date = m2.group(1) if m2 else ""

            # организатор (скрыт без регистрации)
            buyer = ""

            tenders.append({
                "number":   number,
                "link":     full_link,
                "buyer":    buyer,
                "goods":    goods,
                "end_date": end_date
            })

        page += 1

    return tenders
