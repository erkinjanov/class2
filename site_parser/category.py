from .base import BaseParser

class CategoryParser(BaseParser):
    def get_categories(self):
        soup = self.get_soup(self.BASE_URL)

        nav_row = soup.find('div', class_='nav_row').find('ul')

        result = []

        for item in nav_row.find_all('a'):
            if item.get_text(strip=True) in ['Контакты', 'Реклама']:
                continue
            result.append({
                'title': item.get_text(strip=True),
                'url': self.BASE_URL + item.get('href')
            })
        return result

