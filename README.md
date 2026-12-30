# 豆瓣 Top250 电影
## 项目简介
- 这个项目是豆瓣top250评分，类型，还有一个ai解析，用的是deepseek的api。
## 功能
- 进入网站是top250根据豆瓣排名顺序
- 可以搜索。
- 可以点击电影查看ai解析。
## 截图

### 首页

![首页](screenshots/home.png)

### 详情页

![详情页](screenshots/detail.png)

## 演示视频

[点击观看 1 分钟演示视频](demo.mp4)

## 技术栈
- 用了bs4解析页面拿到数据，然后清洗数据拿到电影名，类型，评分，观影人数，导演，年代。用了openai的库来接deepseek。
## 文件说明
- `web.py`:页面数据
- `top250_with_summary.csv`:数据文件
- `config.py`:读.env配置文件
- `llm`:大模型接入
- `ai_summary.py`:批量生成摘要
- `main`:命令行聊天程序
- `db.py / query.py`:建库与查询
## 跑通逻辑
- 浏览器 → 请求 → FastAPI（web.py 的 home）→ 读 CSV → 模板渲染 → 返回 HTML → 浏览器显示
## 怎么跑
### 1. 克隆
```powershell
git clone https://github.com/gengshen202/ai-agent-roadmap.git
cd ai-agent-roadmap
```
### 2. 建虚拟环境并装依赖
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
### 3. 在项目根目录新建 `.env`，内容写：
```
DEEPSEEK_API_KEY=你的key
SITE_TITLE=豆瓣 Top250 电影
```
### 4. 启动
```powershell
python -m uvicorn web:app --reload
```
### 5. 浏览器打开 http://127.0.0.1:8000