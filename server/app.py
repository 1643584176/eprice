import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from flask import Flask, jsonify
from flask_cors import CORS
from crawler.egg_price_crawler import crawl_jinlong_egg_prices, get_latest_price
from datetime import datetime

app = Flask(__name__)
CORS(app)  # 解决跨域问题

@app.route('/api/prices')
def get_prices():
    """获取鸡蛋价格数据"""
    try:
        prices = crawl_jinlong_egg_prices()
        return jsonify({
            'success': True,
            'data': prices
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

@app.route('/api/latest')
def get_latest():
    """获取最新价格"""
    try:
        latest = get_latest_price()
        return jsonify({
            'success': True,
            'data': latest
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500

if __name__ == '__main__':
    app.run(debug=False, host='127.0.0.1', port=5000)