import requests
from bs4 import BeautifulSoup
import json
import time

def parse_rating(rating_classes):
    ratings_dict = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
    for classe in rating_classes:
        if classe in ratings_dict:
            return ratings_dict[classe]
    return 0

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
all_books = []
page_number = 1

print("Starting data scraping from Books to Scrape...")

while page_number <= 50:
    url = BASE_URL.format(page_number)
    print(f"Scraping page: {page_number}/50 ...")
    
    try:
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"})
        if response.status_code != 200:
            print(f"Failed to load page {page_number}. Status code: {response.status_code}")
            break
            
        soup = BeautifulSoup(response.content, 'html.parser')
        books = soup.find_all('article', class_='product_pod')
        
        for book in books:
            title = book.h3.a['title']
            price = book.find('p', class_='price_color').text.strip()
            
            rating_class = book.find('p', class_='star-rating')['class']
            rating = parse_rating(rating_class)
            
            availability = book.find('p', class_='instock availability').text.strip()
            
            book_rel_url = book.h3.a['href']
            book_full_url = f"https://books.toscrape.com/catalogue/{book_rel_url}"
            
            image_rel_url = book.find('img', class_='thumbnail')['src']
            image_full_url = f"https://books.toscrape.com/{image_rel_url.replace('../', '')}"
            
            all_books.append({
                "title": title,
                "price": price,
                "rating": rating,
                "availability": availability,
                "book_url": book_full_url,
                "image_url": image_full_url
            })
            
        time.sleep(0.5) 
        page_number += 1
        
    except Exception as e:
        print(f"An error occurred while scraping page {page_number}: {e}")
        break

output_filename = "books_data.json"
with open(output_filename, 'w', encoding='utf-8') as f:
    json.dump(all_books, f, ensure_ascii=False, indent=4)
    
print(f"\nSuccess! Total books scraped: {len(all_books)}. Data saved to {output_filename}")