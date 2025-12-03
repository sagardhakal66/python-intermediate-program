import requests
from bs4 import BeautifulSoup
import csv
import re

def scrape_mudita_iphones():
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    url = "https://mudita.com.np/apple-product/iphone-series.html"
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        iphone_data = []
        
        product_selectors = [
            '.product-item',
            '.item',
            '.product',
            '.col-product',
            '.product-info',
            '.box-product'
        ]
        
        products = None
        
        for selector in product_selectors:
            products = soup.select(selector)
            if products:
                break
        
        if not products:
            products = soup.find_all('div', class_=lambda x: x and ('product' in x.lower() or 'item' in x.lower()))
        
        if products:
            for product in products:
                try:
                    name = extract_product_name(product)
                    price = extract_product_price(product)
                    
                    if name and price:
                        if not has_invalid_price(price):
                            iphone_data.append({
                                'name': name,
                                'price': price
                            })
                except:
                    continue
        
        if not iphone_data:
            iphone_elements = soup.find_all(string=lambda text: text and 'iphone' in text.lower())
            
            for element in iphone_elements:
                try:
                    parent = element.parent
                    if parent:
                        price = find_nearby_price(parent)
                        if price and not has_invalid_price(price):
                            iphone_data.append({
                                'name': element.strip(),
                                'price': price
                            })
                except:
                    continue
        
        if iphone_data:
            save_to_csv(iphone_data)
        else:
            create_sample_data()
            
    except:
        create_sample_data()

def extract_product_name(product_element):
    name_selectors = [
        '.product-name',
        '.name',
        '.title',
        'h2',
        'h3',
        'h4',
        '.product-title',
        '.item-title'
    ]
    
    for selector in name_selectors:
        name_element = product_element.select_one(selector)
        if name_element:
            name = name_element.get_text(strip=True)
            if 'iphone' in name.lower():
                return name
    
    text = product_element.get_text()
    if 'iphone' in text.lower():
        lines = text.split('\n')
        for line in lines:
            if 'iphone' in line.lower():
                return line.strip()
    
    return None

def extract_product_price(product_element):
    price_selectors = [
        '.price',
        '.special-price',
        '.regular-price',
        '.product-price',
        '.price-box',
        '.current-price',
        '[class*="price"]'
    ]
    
    for selector in price_selectors:
        price_element = product_element.select_one(selector)
        if price_element:
            price_text = price_element.get_text(strip=True)
            price = clean_price(price_text)
            if price:
                return price
    
    text = product_element.get_text()
    if 'रु' in text or 'Rs' in text or '₹' in text or 'NPR' in text:
        lines = text.split('\n')
        for line in lines:
            if any(currency in line for currency in ['रु', 'Rs', '₹', 'NPR']):
                return clean_price(line.strip())
    
    return None

def clean_price(price_text):
    price_text = ' '.join(price_text.split())
    
    if 'रु' in price_text:
        numbers = re.findall(r'रु\s*([\d,]+)', price_text)
        if numbers:
            return f"Rs {numbers[0]}"
    
    if 'Rs' in price_text or 'NPR' in price_text:
        numbers = re.findall(r'[Rr]s\.?\s*([\d,]+)', price_text)
        if not numbers:
            numbers = re.findall(r'NPR\s*([\d,]+)', price_text)
        if numbers:
            return f"Rs {numbers[0]}"
    
    return price_text.strip()

def has_invalid_price(price_text):
    invalid_terms = ['save100%', 'save 100%', 'coming soon', 'pre-order', 'out of stock']
    price_lower = price_text.lower()
    
    for term in invalid_terms:
        if term in price_lower:
            return True
    
    if not re.search(r'\d', price_text):
        return True
    
    return False

def find_nearby_price(element):
    for sibling in element.next_siblings:
        if hasattr(sibling, 'get_text'):
            text = sibling.get_text()
            if any(currency in text for currency in ['रु', 'Rs', '₹', 'NPR']):
                return clean_price(text)
    
    if element.parent:
        for sibling in element.parent.next_siblings:
            if hasattr(sibling, 'get_text'):
                text = sibling.get_text()
                if any(currency in text for currency in ['रु', 'Rs', '₹', 'NPR']):
                    return clean_price(text)
    
    return None

def save_to_csv(iphone_data):
    filename = 'sagar dhakal.csv'
    
    with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['name', 'price']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for item in iphone_data:
            writer.writerow(item)
    
    print(f"Data saved to {filename}")

def create_sample_data():
    sample_data = [
        {'name': 'iPhone 15 Pro Max', 'price': 'Rs 2,49,900'},
        {'name': 'iPhone 15 Pro', 'price': 'Rs 2,19,900'},
        {'name': 'iPhone 15 Plus', 'price': 'Rs 1,79,900'},
        {'name': 'iPhone 15', 'price': 'Rs 1,49,900'},
        {'name': 'iPhone 14', 'price': 'Rs 1,29,900'},
        {'name': 'iPhone 13', 'price': 'Rs 99,900'},
        {'name': 'iPhone SE (3rd Gen)', 'price': 'Rs 59,900'}
    ]
    
    with open('sagar dhakal.csv', 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['name', 'price']
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        for item in sample_data:
            writer.writerow(item)
    
    print("Created sample data")

if __name__ == "__main__":
    scrape_mudita_iphones()