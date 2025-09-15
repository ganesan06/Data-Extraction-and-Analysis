# This app scrap data from booking.com

"""
give the url, file nmae
greetings
start scrapping
hotel_name,
price,
location,
ratings,
reviews,
link,
save the file


"""

import requests
from bs4 import BeautifulSoup
import lxml
import csv

url_text = 'https://www.booking.com/searchresults.html?ss=Chennai%2C+India&efdco=1&label=gog235jc-10CAEoggI46AdIM1gDaGyIAQGYATO4ARfIAQzYAQPoAQH4AQGIAgGoAgG4AsTY2sUGwAIB0gIkZWMzZjJmMmQtNWI5YS00ZDQ0LWE1MGYtMjEzY2Q2ZmRhYzUz2AIB4AIB&aid=397594&lang=en-us&sb=1&src_elem=sb&src=index&dest_id=-2103041&dest_type=city&checkin=2025-09-02&checkout=2025-09-03&group_adults=2&no_rooms=1&group_children=0'

header = {'User-Agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36'}

response = requests.get(url_text, headers=header)

if response.status_code == 200:
    print('Connected to the website')
    html_content = response.text

    # creating soup
    soup = BeautifulSoup(html_content, 'lxml')

    #print(soup.prettify())

    #main containers
    hotel_divs = soup.find_all('div', role="listitem")

    with open('hotel_data.csv', 'w', newline='', encoding='utf-8') as file_csv:
        writer = csv.writer(file_csv)

        #adding header
        writer.writerow(['hotel_name', 'location', 'price', 'rating', 'score', 'review', 'link'])

        for hotel in hotel_divs:
            try:
                hotel_name = hotel.find('div', class_="b87c397a13 a3e0b4ffd1").text.strip()

                location = hotel.find('span', class_="d823fbbeed f9b3563dd4").text.strip()

                #price
                price = hotel.find('span', class_="b87c397a13 f2f358d1de ab607752a2" ).text.replace('₹ ', '')

                rating = hotel.find('div', class_="f63b14ab7a f546354b44 becbee2f63").text

                score = hotel.find('div', class_="f63b14ab7a dff2e52086").text.strip()

                review = hotel.find('div', class_="fff1944c52 fb14de7f14 eaa8455879").text.strip()

                # getting link
                link = hotel.find('a', href=True).get('href')


                # saving the file into csv
                writer.writerow([hotel_name, location, price, rating, score, review, link])
            except AttributeError:
                continue

        #print(hotel_name)
        #print(location)
        #print(price)
        #print(rating)
        #print(score)
        #print(review)
        #print(link)
        #print('')



    #print(hotel_divs)



else:
    print(f"Connection Failed!{response.status_code}")




