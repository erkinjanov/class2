import json
import requests
import bs4


BASE_URL = 'https://upl.uz'

html_response = requests.get(BASE_URL).text
soup = bs4.BeautifulSoup(html_response, 'html.parser')

wrapper = soup.find('div', id='upl-content')
items = wrapper.find_all('div', class_='sh-news')

result = []

for item in items:
    title = item.find('h2').get_text()
    link = item.find('a')['href']
    image = item.find('img').get('data-src')
    sh_text = item.find('div', class_='sh-text').next.get_text(strip=True)
    side_date = item.find('div', class_='side-date').find_all('span')

    date = ''
    comments = 0
    if len(side_date) == 2:
        date = side_date[0].get_text(strip=True)
        comments = side_date[1].get_text(strip=True)
    elif len(side_date) == 1:
        date = side_date[0].get_text(strip=True)
        comments = 0


    result.append({
        'title': title,
        'link': link,
        'image': image,
        'sh_text': sh_text,
        'date': date,
        'comments': comments
    })





with open('home-articles.json', mode='w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=4)


url= 'https://upl.uz/world'
html_response = requests.get(url).text
soup = bs4.BeautifulSoup(html_response, 'html.parser')
world = soup.find('div', id='content')
items = soup.find_all('div', class_='sh-news')

result1 = []
for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text()
    spans = item.find('div', class_='side-date').find_all('span')
    date = spans[0].get_text(strip=True)



    result1.append({
        'title': title,
        'image': image,
        'date': date
    })

with open('world.json', mode='w', encoding='utf-8') as f:
    json.dump(result1, f, ensure_ascii=False, indent=4)


url = 'https://upl.uz/culture'
html_response = requests.get(url).text
soup = bs4.BeautifulSoup(html_response, 'html.parser')
culture = soup.find('div', id='culture-block')
items = soup.find_all('div', class_='sh-news')

result2 = []

for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text()
    text = item.find('div', class_='sh-text').get_text(strip=True)

    result2.append({
        'title': title,
        'image': image,
        'text': text
    })
with open('culture.json', mode='w', encoding='utf-8') as f:
    json.dump(result2, f, ensure_ascii=False, indent=4)


url = 'https://upl.uz/showbiz'
html_response = requests.get(url).text
soup = bs4.BeautifulSoup(html_response, 'html.parser')
showbiz = soup.find('div', id='content-block')
items = soup.find_all('div', class_='sh-news')

result3 = []
for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text()
    text = item.find('div', class_='sh-text').get_text(strip=True)

    result3.append({
        'title' : title,
        'image': image,
        'text': text
    })

with open('showbiz.json', mode='w', encoding='utf-8') as f:
    json.dump(result3, f, ensure_ascii=False, indent=4)


url = 'https://upl.uz/sport'
html_response = requests.get(url).text
soup = bs4.BeautifulSoup(html_response, 'html.parser')
sport = soup.find('div', id='content')
items = soup.find_all('div', class_='sh-news')

result4= []

for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text()
    spans = item.find('div', class_='side-date').find_all('span')
    date = spans[0].get_text(strip=True)

    result4.append({
        'title': title,
        'image': image,
        'date': date
    })

with open('sport.json', mode='w', encoding='utf-8') as f:
    json.dump(result4, f, ensure_ascii=False, indent=4)

url = 'https://upl.uz/eco'
html_response = requests.get(url).text
soup = bs4.BeautifulSoup(html_response, 'html.parser')
eco = soup.find('div', id='content-block')
items = soup.find_all('div', class_='sh-news')

result5= []
for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text(strip=True)
    text = item.find('div', class_='sh-text').get_text(strip=True)

    result5.append({
        'title': title,
        'image': image,
        'text': text
    })

with open('eco.json', mode='w', encoding='utf-8') as f:
    json.dump(result5, f, ensure_ascii=False, indent=4)

url = 'https://upl.uz/auto'
html_response = requests.get(url).text
soup =bs4.BeautifulSoup(html_response, 'html.parser')
auto = soup.find('div', id='content-block')
items = soup.find_all('div', class_='sh-news')

result6= []
for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text(strip=True)
    text = item.find('div', class_='sh-text').get_text(strip=True)

    result6.append({
        'title': title,
        'image': image,
        'text': text
    })

with open('auto.json', mode='w', encoding='utf-8') as f:
    json.dump(result6, f, ensure_ascii=False, indent=4)

url = 'https://upl.uz/misli'
html_response = requests.get(url).text
soup =bs4.BeautifulSoup(html_response, 'html.parser')
misli = soup.find('div', id='content-block')
items = soup.find_all('div', class_='sh-news')

result7= []
for item in items:
    image = item.find('img')['data-src']
    title = item.find('h2').get_text(strip=True)
    text = item.find('div', class_='sh-text').get_text(strip=True)

    result7.append({
        'title': title,
        'image': image,
        'text': text
    })

with open('misli.json', mode='w', encoding='utf-8') as f:
    json.dump(result7, f, ensure_ascii=False, indent=4)














