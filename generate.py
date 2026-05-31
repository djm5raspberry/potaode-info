import csv
import requests
from jinja2 import Environment, FileSystemLoader

CSV_URL = "https://docs.google.com/spreadsheets/d/1Rdl-tSEFixCSgSdkUcu0yl8iZa0XIURXc_E-j9tcWLU/export?format=csv"

# Google Sheets から CSV を取得
response = requests.get(CSV_URL)
response.encoding = "utf-8"
rows = list(csv.DictReader(response.text.splitlines()))

# Jinja2 テンプレート読み込み
env = Environment(loader=FileSystemLoader("templates"))
template = env.get_template("index.html")

# HTML 生成
html = template.render(products=rows)

# docs に出力
with open("docs/index.html", "w", encoding="utf-8") as f:
    f.write(html)
