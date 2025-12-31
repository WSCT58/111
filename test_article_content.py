import requests
from bs4 import BeautifulSoup

# 访问文章详情页
response = requests.get('http://127.0.0.1:8000/article/av2/')
print('响应状态码:', response.status_code)
print('\n响应内容长度:', len(response.text))

# 解析HTML获取文章内容
soup = BeautifulSoup(response.text, 'html.parser')
article_content = soup.find('div', {'id': 'articleContent'})

print('\n文章内容:')
if article_content:
    print(article_content.prettify())
else:
    print('未找到文章内容区域')

# 搜索与国光相关的内容
if '国光' in response.text:
    print('\n发现"国光"字样在响应中')
    # 查找国光出现的位置
    index = response.text.find('国光')
    print('上下文:', response.text[index-200:index+200])