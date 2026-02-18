import requests
import pandas as pd
from bs4 import BeautifulSoup

titles = []
links = []
dates = []

for page in range(1, 11):
    print(f'---Scraping page: {page} ---')
    url = f'https://thestandard.co/category/news/thailand/page/{page}/'
    r = requests.get(url)
    soup = BeautifulSoup(r.text, 'html.parser')
    articles = soup.find_all('div', class_='col-sm-7')
    print(f'Total News: {len(articles)}')

    for i in articles:
        try:
            title = i.find('h3', class_='news-title')
            link = i.find('a')
            date = i.find('div', class_='date')

            if title and link and date:
                titles.append(title.text.strip())
                links.append(link['href'])
                dates.append(date.text.strip())
        except Exception as e:
            print(f'Error found on page {page} - {e}')

df = pd.DataFrame({
    'Title': titles,
    'Link': links,
    'Date': dates
})

df.index = range(1, len(df) + 1)
df.index.name = "No"
df.to_csv('standard_thai.csv',encoding="utf-8-sig")