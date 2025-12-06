import requests
import config
from parse_cookies import cookie_str_to_dict

a = []

def one(id_:str,):
    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://www.zhihu.com/question/402351189",
        "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "x-requested-with": "fetch",
        "x-zse-93": "101_3_3.0",
        "x-zse-96": "2.0_lFlYrY=dYIZ/Q1h+7CnTl=cKRrwi+gdZacXtTwWR/HFm6Tp/iab6iIUNGTfW9XyY"
    }
    cookies = cookie_str_to_dict(config.COOKIE)

    url = f"https://www.zhihu.com/api/v4/comment_v5/answers/{id_}/root_comment"
    params = {
        "order_by": "score",
        "limit": "20",
        "offset": None
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)
    global a

    try:
        for i in response.json().get("data"):
            b = {
                '名字':i.get('author').get('name'),
                '内容':i.get('content'),
                '时间':i.get('created_time'),
                '点赞数':i.get('like_count'),

                # '子回复详情链接':i.get('url'),
            }
            a.append(b)

        return response.json().get('paging').get('next')
    except Exception as e:
        print(e)


def two(url):
    global a
    headers = {
        "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "accept-language": "zh-CN,zh;q=0.9,en;q=0.8,en-GB;q=0.7,en-US;q=0.6",
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=0, i",
        "sec-ch-ua": "\"Chromium\";v=\"142\", \"Microsoft Edge\";v=\"142\", \"Not_A Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "document",
        "sec-fetch-mode": "navigate",
        "sec-fetch-site": "none",
        "sec-fetch-user": "?1",
        "upgrade-insecure-requests": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
    }
    cookies = cookie_str_to_dict(config.COOKIE)
    response = requests.get(url,headers=headers,cookies=cookies)

    try:
        for i in response.json().get("data"):
            b = {
                '名字':i.get('author').get('name'),
                '内容':i.get('content'),
                '时间':i.get('created_time'),
                '点赞数':i.get('like_count'),
                '子回复详情链接':i.get('url'),
            }
            a.append(b)
        return response.json().get('paging').get('next')
    except Exception as e:
        print(e)

def answer_comments(id_:str):
    f = one(id_)

    for i in range(config.DEPTH_LIMIT_COMMENTS):
        if f:
            f = two(f)

    return a

if __name__ == '__main__':
    answer_comments('2318115865')
    print(a)