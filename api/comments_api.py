import requests
from parse_cookies import cookie_str_to_dict
import config

def comments(page_id:str,is_article:bool=True):
    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "cache-control": "no-cache",
        "origin": "https://zhuanlan.zhihu.com",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://zhuanlan.zhihu.com/p/310039155",
        "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-site",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "x-requested-with": "fetch",
        "x-zse-93": "101_3_3.0",
        "x-zse-96": "2.0_shxLb9dCwKRo0GktVxB6HX2MBCLYeRGJe5pvFy3tSKV4it99YDL8/t/Ipx/3Bktg"
    }
    cookies = cookie_str_to_dict(config.COOKIE)
    url = f"https://www.zhihu.com/api/v4/comment_v5/articles/{page_id}/root_comment" if is_article else f"https://www.zhihu.com/api/v4/comment_v5/questions/{page_id}/root_comment"
    params = {
        "order_by": "score",
        "limit": "20",
        "offset": ""
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)

    comments_data = []
    for comment in response.json().get('data'):
        b = []
        child =comment.get('child_comments')
        if child:
            for i in child:
                b.append({
                    '名字': i.get('author').get('name'),
                    '内容': i.get('content'),
                    '时间': i.get('created_time'),
                })

        a = {
            "根评论": {
                '名字': comment.get('author').get('name'),
                '内容': comment.get('content'),
                '时间': comment.get('created_time'),
            },
            '子评论':b,
        }
        comments_data.append(a)

    return comments_data



if __name__ == '__main__':
    for i in comments('451984141',False):
        print(i)