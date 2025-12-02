import json
import os
import time
from egg_price_crawler import crawl_jinlong_egg_prices, get_latest_price

def has_new_data(current_data, filename):
    """
    检查是否有新数据
    """
    if not os.path.exists(filename):
        return True
    
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            old_data = json.load(f)
        
        # 比较最新的数据是否相同
        if old_data.get('success') and len(old_data.get('data', {})) > 0:
            old_latest = old_data['data']  # 最新数据
            if current_data:
                # 如果最新数据的日期和价格都一样，则认为没有新数据
                return not (old_latest.get('date') == current_data.get('date') and 
                           old_latest.get('price') == current_data.get('price'))
        return True
    except Exception as e:
        print(f"检查历史数据时出错: {e}")
        return True  # 出错时默认认为有新数据

def save_prices_to_json():
    max_retries = 5  # 最大重试次数
    retry_delay = 1800  # 重试间隔时间（秒），即30分钟
    
    for attempt in range(max_retries):
        try:
            # 尝试爬取价格数据
            prices = crawl_jinlong_egg_prices()
            latest = get_latest_price()
            
            # 检查是否有新数据
            if not has_new_data(latest, 'data/latest_data.json'):
                print(f"第 {attempt + 1} 次尝试: 没有发现新数据")
                if attempt < max_retries - 1:
                    print(f"等待 {retry_delay // 60} 分钟后重试...")
                    time.sleep(retry_delay)
                    continue
            
            # 确保 data 目录存在
            os.makedirs('data', exist_ok=True)
            
            # 保存价格数据
            with open('data/prices_data.json', 'w', encoding='utf-8') as f:
                json.dump({'success': True, 'data': prices}, f, ensure_ascii=False, indent=2)
            
            # 保存最新价格数据
            with open('data/latest_data.json', 'w', encoding='utf-8') as f:
                json.dump({'success': True, 'data': latest}, f, ensure_ascii=False, indent=2)
            
            print(f"成功获取数据，第 {attempt + 1} 次尝试")
            return True
        
        except Exception as e:
            print(f"第 {attempt + 1} 次尝试失败: {str(e)}")
            
            # 如果不是最后一次尝试，等待一段时间后重试
            if attempt < max_retries - 1:
                print(f"等待 {retry_delay // 60} 分钟后重试...")
                time.sleep(retry_delay)
            else:
                print("达到最大重试次数，放弃")
                return False

if __name__ == "__main__":
    success = save_prices_to_json()
    if success:
        print("数据已成功保存到 data/prices_data.json 和 data/latest_data.json")
    else:
        print("数据保存失败")