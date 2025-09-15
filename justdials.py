
from bs4 import BeautifulSoup
import lxml
import csv
import requests

url_text = "https://www.justdial.com/Chennai/Builders/nct-10059255?trkid=1994-chennai-fcat-catsle&term="

header = {'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}

response = requests.get(url_text, headers=header)

if response.status_code == 200:
    print("Connected to the website")
    html_content = response.text
    

    #  creating soup
    soup = BeautifulSoup(html_content, 'lxml')
    #print(soup.prettify())
    
    # main container
    data_divs = soup.find_all('div', role="none")

    company_names = set()
    locations = set()

    for company in data_divs:
        
        h3_tag = company.find('h3')  # find h3 without hardcoding long class names
        if h3_tag:  # check if h3 exists
            name = h3_tag.get_text(strip=True)
            if name not in company_names:
                    company_names.add(name)
                    print(name)
                    print('')
    
                    for more in data_divs:
                        loc_tag = more.find('div', class_="locatcity font15 fw400 color111")  # find location div
                        if loc_tag:  # check if it exists
                             location = loc_tag.get_text(strip=True)
                             if location not in locations:
                                locations.add(location)
                                print(location)
                                print('')


