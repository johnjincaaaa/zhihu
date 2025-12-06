import requests
from answer_root_comments import answer_comments
import config
from parse_cookies import cookie_str_to_dict
answer_data = []


def one(page_id):
    """
    返回问题下所有回答者数据以及接口 answer_comments 的评论数据
    :param page_id:
    :return:
    """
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
        "x-zse-96": "2.0_aZye24N3=b9pyJbcOr/kOC/eNAFZD4Sqt3loAoWQcMriXWOLiQ9gjnDxGPeroHyV",
        "x-zst-81": "3_2.0aR_sn77yn6O92wOB8hPZnQr0EMYxc4f18wNBUgpTQ6nxERFZ8_Y0-4Lm-h3_tufIwJS8gcxTgJS_AuPZNcXCTwxI78YxEM20s4PGDwN8gGcYAupMWufIeQuK7AFpS6O1vukyQ_R0rRnsyukMGvxBEqeCiRnxEL2ZZrxmDucmqhPXnXFMTAoTF6RhRuLPFAxBhreBk6OO8BSpe4e0H9e0aUo1XwSKggCK4JNqobOGUhgV0rLGG0C1e0oTveeBhG308wH0rDrmDh290bHmPJNfIrVfehpxyqoGKAX0arwGWCLsTJeqmAN8LCSCoeOsewXmTuoYahSqkHLfUJLM3BwBZCOfqCOKbXCGF9HC_we_fCH9VqfzGqof2AeqXCY1wupMDGCfTcULJCexrALMncSYaqVf0vgMNCVG2cN9ThNCJqOGgBw0gcSM0U3MrCLG2L2q17YOycS8Vqc_JiXfmgOZUqwqPgwLwweCwwFC"
    }
    cookies = cookie_str_to_dict(config.COOKIE)
    url = f"https://www.zhihu.com/api/v4/questions/{page_id}/feeds"
    global answer_data

    params = {
        "offset": 1,
        "order": "default",
        "platform": "desktop",
    }

    response = requests.get(url, headers=headers, cookies=cookies, params=params)

    # print(response.json())
    print(response)

    for j in response.json().get("data"):
        a = {
            '回答者': j.get('target').get('author').get('name'),
            '回答内容': j.get('target').get('content'),
            '点赞数': j.get('target').get('voteup_count'),
            '评论数': j.get('target').get('comment_count'),
            '图片内容': [k.get('url') for k in j.get('target').get('thumbnail_info').get('thumbnails')],
            'id': j.get('target').get('id'),
            '评论数据':answer_comments(j.get('target').get('id'))

        }

        answer_data.append(a)
    b = response.json().get('paging').get('next')
    # print(answer_data,b)
    return b


def two(url):
    """
    请求链接并保存数据
    :param url:
    :return:
    """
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
    for j in response.json().get("data"):
        a = {
            '回答者': j.get('target').get('author').get('name'),
            '回答内容': j.get('target').get('content'),
            '点赞数': j.get('target').get('voteup_count'),
            '评论数': j.get('target').get('comment_count'),
            '图片内容': [k.get('url') for k in j.get('target').get('thumbnail_info').get('thumbnails')],
            'id': j.get('target').get('id'),
            # '评论数据':answer_comments(j.get('target').get('id'))

        }

        answer_data.append(a)
    b = response.json().get('paging').get('next')
    return b


def answer_page(page_id):
    a = one(page_id)  # 入口函数并返回下一个url
    for i in range(config.DEPTH_LIMIT):
        print(a, '之前')
        a = two(a)  # 保存在函数内部，用外部变量保存数据
        print(a, '之后')
    return answer_data


if __name__ == '__main__':
    answer_page('451984141')
    print(answer_data)
