from bs4 import BeautifulSoup
import requests
# url = "http://quotes.toscrape.com/"
# respounse = requests.get(url)
# soup = BeautifulSoup(respounse.text, features="html.parser")

# quotes = soup.find_all(name="span", class_='text')
# authors = soup.find_all(name="small", class_="author")

# with open("quotes.txt", 'w',  encoding='utf-8') as file:
#     for quote, author in zip(quotes, authors):
#         file.write(f"{quote.text} - {author.text}\n")

url = "https://catalog-sadovod.ru/"
respounse = requests.get(url)
soup = BeautifulSoup(respounse.text, features= "html.parser")

# tovari = soup.find_all(name="a", class_='product-name')
# tseni = soup.find_all(name="bdi", class_="text" )

with open ("sadovod.txt", 'w', encoding='utf-8' ) as file:
    for card in soup.select('form[name^="product_form_"]'):
        title = card.select_one("a.product-title")
        price = card.select_one('span[id^="sec_discounted_price_"]')

        if title and price:
            file.write(f"{title.get_text()} - {price.get_text()} \n ")
