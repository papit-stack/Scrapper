import requests
from  bs4 import BeautifulSoup
import json,csv
#url to scrape this website
url="https://books.toscrape.com/"
def scrap_books(url):
    book_data=[]
    response=requests.get(url)
    if response.status_code!=200:
        return 
    response.encoding=response.apparent_encoding
    soup=BeautifulSoup(response.text,"html.parser")
    books=soup.find_all('article',class_='product_pod')
    for i in books:
        title=i.h3.a['title']
        price_text=i.find("p",class_='price_color').text
        currency=price_text[0]
        price=price_text[1:]
        book_data.append(
            {"title":title,
            "price":price,
            "currency":currency}
        )
    return book_data
def save_to_json(url):
    book=scrap_books(url)
    with open('book.json','w',encoding='utf-8') as f:
        json.dump(book,f,ensure_ascii=False,indent=2)

def csv_save(url):
    books = scrap_books(url)
    with open('book.csv', 'w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Title', 'Price', 'Currency'])  # Correct headers
        for item in books:
            writer.writerow([item['title'], item['price'], item['currency']])


csv_save(url)

