import requests
from bs4 import BeautifulSoup
def crawl_guangzhou_policies():

    url = 'https://www.gz.gov.cn/zwgk/fggw/szfwj/index.html'
    headers = {
        'user-agent' : 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0',
        'cookie' : 'Hm_lvt_1a1ba310b5d048d6cbdc05e1b4a71c7b=1760163943; zh_choose=s; Hm_lpvt_1a1ba310b5d048d6cbdc05e1b4a71c7b=1760163967; XSRF-TOKEN=eyJpdiI6ImRDSWtFSkJEVzVJc05QQmxQd3BjSkE9PSIsInZhbHVlIjoiRmQ5MENkYzVHa1JZV3VyYm9EK1lPLy82bm1ZRUtFYzhKUWlzdjNHaE4vdnJlV2N0OHlEcDR2a1RKR3YzRkhYMS9MYXl6ZUxOSGxTdWJWUXJSRUtmMWsrcnNzU0FpVlZUd2cySG0wUXVIQm0vSVM5bFk3L21SV1NrZ1habzBLMTEiLCJtYWMiOiI0YzE2MjlmOTYyNmFiNGRlZTQ1ZjIzMjc0MGZjYWIwYjQ1ZGE3OTE3MTc1ZGQyNDIwMjgwYjAyYWFkNDQ5ZjQ2In0%3D; laravel_session=eyJpdiI6IkVFdkpyVWRnUU8xQXc2V2JzR0ptNGc9PSIsInZhbHVlIjoiaFhaLzUvVHV3bDhnbWtBNjdwSGk1K0JFRTJ1SkZsN1QveUc1YUNSSzd2ZW5iamNpdDJUaEFtY3M0K3FhMTNQTnFBSDhUQWxLUHpTVEs0M1dEWUcza1pMSWttY1k0R1Q1ZWZKY3A2eGpKcEdBNG1iRlZuREF1UE9vZ05SYUU3cSsiLCJtYWMiOiI4Yjk4ZTMxNTdkOGIwYjVjMzdjNTA2ZTFjZGJmYmZlMjQyMmQ0ODdlMDkzZTI1YzJmOTk2ZDI0YjE5MzI2Y2U4In0%3D'
    }
    resp = requests.get(url, headers=headers)
    soup = BeautifulSoup(resp.text, 'html.parser')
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

    return policy_list

if __name__ == '__main__':
    crawl_guangzhou_policies()