from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

def craw_list():
    url = 'https://www.gz.gov.cn/zwgk/fggw/szfwj/index.html'

    # 配置Chrome浏览器
    chrome_options = Options()
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument(
        'user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0')

    # 启动浏览器
    driver = webdriver.Chrome(options=chrome_options)

    # 打开网页
    driver.get(url)

    # 等待页面加载
    time.sleep(3)

    # 模拟用户滚动页面，确保所有内容加载
    driver.execute_script('window.scrollTo(0, document.body.scrollHeight);')
    time.sleep(2)

    # 获取页面源代码
    page_source = driver.page_source

    # 使用BeautifulSoup解析页面
    soup = BeautifulSoup(page_source, 'html.parser')

    # 提取政策信息
    policy_list = []
    if soup is not None:
        ul = soup.find('ul', class_='wjbh_list')
        if ul is not None:
            li_list = ul.find_all('li')
            for li in li_list:
                policy_dict = {}
                a = li.find('a')
                policy_dict['title'] = a.text.strip().replace("\n", '')
                policy_dict['url'] = a['href']
                policy_list.append(policy_dict)

    # 打印政策信息
    print(f"共爬取到 {len(policy_list)} 条政策信息：")
    for i, policy in enumerate(policy_list, 1):
        print(f"{i}. 标题：{policy['title']}")
        print(f"   网址： `{policy['url']}`")

    # 关闭浏览器
    driver.quit()

    return policy_list

if __name__ == '__main__':
    craw_list()

