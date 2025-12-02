import json
import os
from egg_price_crawler import crawl_jinlong_egg_prices, get_latest_price

def save_prices_to_json():
    # 爬取价格数据
    prices = crawl_jinlong_egg_prices()
    latest = get_latest_price()
    
    # 确保 data 目录存在
    os.makedirs('data', exist_ok=True)
    
    # 保存价格数据
    with open('data/prices_data.json', 'w', encoding='utf-8') as f:
        json.dump({'success': True, 'data': prices}, f, ensure_ascii=False, indent=2)
    
    # 保存最新价格数据
    with open('data/latest_data.json', 'w', encoding='utf-8') as f:
        json.dump({'success': True, 'data': latest}, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    save_prices_to_json()
    print("数据已保存到 data/prices_data.json 和 data/latest_data.json")