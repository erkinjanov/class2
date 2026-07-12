from .base import BaseParser

class DetailParser(BaseParser):
    def get_posts_by_categories(self, categories):
        result = {}


        for category in categories:
            category_name, category_url = category.values()
            print(f'[INFO] got category: {category_url}')

            result[category_name] = []

            category_soup = self.get_soup(category_url)
            wrapper = category_soup.find('div', id='content-block')
            items = wrapper.find_all('div', class_='sh-news')

            for item in items:
                title = item.find('h2').get_text()
                print(title)
                link = item.find('a')['href']
                image = item.find('img').get('data-src')
                sh_text = item.find('div', class_='sh-text').next.get_text(strip=True)
                side_date = item.find('div', class_='side-date').find_all('span')

                detail_soup =self.get_soup(link)
                full_description = detail_soup.find('div', {'itemprop': 'articleBody'}).get_text(strip=True)
                author = detail_soup.find('h2', class_='author-name').get_text(strip=True)

                date = ''
                comments = 0
                if len(side_date) == 2:
                    date = side_date[0].get_text(strip=True)
                    comments = side_date[1].get_text(strip=True)
                elif len(side_date) == 1:
                    date = side_date[0].get_text(strip=True)
                    comments = 0

                result[category_name].append({
                    'title': title,
                    'link': link,
                    'image': image,
                    'sh_text': sh_text,
                    'date': date,
                    'comments': comments,
                    'full_description': full_description,
                    'author': author,
                })

        return result