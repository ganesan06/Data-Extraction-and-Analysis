import requests
from bs4 import BeautifulSoup
import lxml
import csv

url_text = "https://fortune.com/ranking/fortune500/"

header = {'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}

response = requests.get(url_text, headers=header)

if response.status_code == 200:
    print('Connected to the website')
    html_content = response.text

    soup = BeautifulSoup(html_content, 'lxml')

    fortune_table = soup.find('table', class_="sc-9be0007d-0 hetbRS")

    if fortune_table:
        print(fortune_table.prettify()[:1000])  # show first 1000 chars
    else:
        print("Table not found!")

    

else:
     print(f"Connection Failed!{response.status_code}")


