from unicodedata import category
from site_parser.detail import DetailParser
from utils import save_to_json
from site_parser .category import CategoryParser

import json

def main():
    category_parser = CategoryParser()
    categories = category_parser.get_categories()
    save_to_json(categories, 'categories.json')

    detail_parser = DetailParser()
    posts = detail_parser.get_posts_by_categories(categories)

    save_to_json(posts, 'posts.json')

    print(categories)
main()