import requests
from bs4 import BeautifulSoup
import json
import re
from datetime import datetime, timedelta
import time
import random

# 模拟爬取晋龙鸡蛋价格数据
# 实际应用中需要根据真实的网站结构调整

def crawl_jinlong_egg_prices():
    """
    爬取山西晋龙鸡蛋价格数据
    由于没有官方公开的API，这里模拟一些数据用于演示
    实际使用时需要根据真实网站结构调整爬虫代码
    """
    
    # 模拟数据，实际应该从网站爬取
    prices_data = []
    
    # 生成最近30天的模拟价格数据
    base_price = 3.0  # 基准价格
    for i in range(30):
        date = (datetime.now() - timedelta(days=29-i)).strftime('%Y-%m-%d')
        # 模拟价格波动
        price = base_price + (i % 7 - 3) * 0.1 + (i % 5) * 0.05
        prices_data.append({
            'date': date,
            'price': round(price, 2),
            'type': '粉壳蛋' if i % 3 == 0 else ('褐壳蛋' if i % 3 == 1 else '白壳蛋')
        })
    
    return prices_data

def get_latest_price():
    """
    获取最新价格
    """
    # 模拟获取最新价格
    latest_date = datetime.now().strftime('%Y-%m-%d')
    # 添加随机性以确保有时会生成新数据
    latest_price = 3.25 + (random.randint(1, 100) % 5) * 0.05
    
    trend_value = random.randint(1, 3)
    trend = 'up' if trend_value == 1 else ('down' if trend_value == 2 else 'stable')
    
    return {
        'date': latest_date,
        'price': round(latest_price, 2),
        'trend': trend
    }

if __name__ == "__main__":
    # 测试爬虫功能
    prices = crawl_jinlong_egg_prices()
    print("最近30天鸡蛋价格数据:")
    for price in prices[-5:]:  # 显示最近5条数据
        print(f"日期: {price['date']}, 价格: {price['price']}元/斤, 类型: {price['type']}")
    
    latest = get_latest_price()
    print(f"\n最新价格: {latest['date']} 价格: {latest['price']}元/斤 趋势: {latest['trend']}")