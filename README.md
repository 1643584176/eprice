# 山西晋龙鸡蛋价格走势图小程序

本项目是一个微信小程序，用于爬取并展示山西晋龙饲料的鸡蛋价格走势图。

## 功能说明

1. 爬取山西晋龙鸡蛋价格数据
2. 展示价格走势图表
3. 提供直观的价格趋势可视化界面

## 文件结构

- `miniprogram/`: 微信小程序前端代码
- `crawler/`: 爬虫相关代码
- `server/`: 后端服务代码（本地开发用）

## 部署说明

### 方法一：使用 GitHub Actions + GitHub Pages（免费）

1. 将项目推送到 GitHub 公开仓库
2. 在仓库设置中启用 GitHub Pages，选择 GitHub Actions 作为源
3. 修改 [miniprogram/app.js](file:///D:/newProject/pro/miniprogram/app.js) 中的 `apiUrl` 为你的 GitHub Pages 地址：
   ```javascript
   apiUrl: 'https://<your-github-username>.github.io/<repository-name>/data'
   ```
4. GitHub Actions 会每天自动运行爬虫并更新数据

### 方法二：本地开发和测试

1. 安装依赖：
   ```bash
   pip install -r requirements.txt
   ```
   
2. 运行 Flask 服务器：
   ```bash
   python server/app.py
   ```

3. 在微信开发者工具中打开 `miniprogram` 目录进行开发调试