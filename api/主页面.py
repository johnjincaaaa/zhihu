import json

import requests
import random
from comments_api import comments
from answer import answer_page
from parse_cookies import cookie_str_to_dict
import config


def search_v3(offset_: str):
    headers = {
        "accept": "*/*",
        "accept-language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "cache-control": "no-cache",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://www.zhihu.com/search?q=%E5%BB%B6%E8%BF%9F%E9%80%80%E4%BC%91&search_source=History&type=content",
        "sec-ch-ua": "\"Chromium\";v=\"142\", \"Google Chrome\";v=\"142\", \"Not_A Brand\";v=\"99\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36",
        "x-api-version": "3.0.91",
        "x-app-za": "OS=Web",
        "x-requested-with": "fetch",
        "x-zse-93": "101_3_3.0",
        "x-zse-96": "2.0_wKumIcVNRjY3IKYGPnWxdzl22q7=MlH3kdCTJTdGHNfAqZRzN1cLufCN=Owd9vJl",
        "x-zst-81": "3_2.0aR_sn77yn6O92wOB8hPZnQr0EMYxc4f18wNBUgpTQ6nxERFZ8_Y0-4Lm-h3_tufIwJS8gcxTgJS_AuPZNcXCTwxI78YxEM20s4PGDwN8gGcYAupMWufIeQuK7AFpS6O1vukyQ_R0rRnsyukMGvxBEqeCiRnxEL2ZZrxmDucmqhPXnXFMTAoTF6RhRuLPFi3CG0V08ve0gUH_WwCBMGLG9vrYwUeO2LwLbcNG9rSCr6x9tvXBAhY8xweTvASVQuFGHqe8k0H_nwN_SRCKm0gMwGNCXJLx6XV_iu2C2RH_3qoLxhgOmq3CWBL8JXLsIuYZ7wSGxv3OeLH9EbOGdGFmDc3fLqSXk0wmRvLOyv3_YuF9CqfzwGOmoh9fwGtmAwVyhDOMbroGo9YYoeeB8w2_zgcqT9pxuwe8F9cYbTSCovSsABg1ZCX1c6CB8ut1EUFOqvcCgb31oLSYNqeGvUOMAbXCtwLGQ0eCBw2C"
    }
    cookies = cookie_str_to_dict(config.COOKIE)
    url = "https://www.zhihu.com/api/v4/search_v3"
    params = {
        "gk_version": "gz-gaokao",
        "t": "general",
        "q": "延迟退休",
        "correction": "1",
        "offset": offset_,
        "limit": "20",
        "filter_fields": "",
        "lc_idx": offset_,
        "show_all_topics": "0",
        "search_source": "History"
    }
    response = requests.get(url, headers=headers, cookies=cookies, params=params)


    print(response)
    return response.json().get("data")


offset = 1
data_list = []

for i in range(config.DEPTH_LIMIT_MAIN):

    offset = offset * i + random.randint(1, 10)
    main_page = search_v3(offset)
    if main_page:
        for j in main_page:
            meta = {}
            if j.get('object').get('type') == 'answer':

                meta = {
                    '提问部分': {
                        '文章类型': j.get('object').get('type'),
                        '问题标题': j.get('highlight').get('title'),
                        'Question_URL': 'https://www.zhihu.com/question/' + j.get('object').get('question').get('id'),
                        '问题内容': j.get('object').get('description'),
                        '问题时间': j.get('object').get('updated_time'),
                        '问题评论': comments(j.get('object').get('question').get('id'), is_article=False),
                     },
                }
                if meta:
                    meta['回答部分'] = answer_page(j.get('object').get('question').get('id'))

            elif j.get('object').get('type') == 'article':
                meta = {
                    '文章类型': j.get('object').get('type'),
                    '文章标题': j.get('object').get('title'),
                    'P_URL': 'https://zhuanlan.zhihu.com/p/' + j.get('object').get('id'),
                    '文章内容': j.get('object').get('content'),
                    '发布者': j.get('object').get('author').get('name'),
                    '回答时间': j.get('object').get('updated_time'),
                    '点赞数': j.get('object').get('voteup_count'),
                    '评论数': j.get('object').get('comment_count'),
                    '图片内容': [k.get('url') for k in j.get('object').get('thumbnail_info').get('thumbnails')],

                }
                page_id = j.get('object').get('id')
                comments_data = comments(page_id)
                meta['评论数据'] = comments_data

            if meta:
                data_list.append(meta)

for data in data_list:
    print(data)




