def cookie_str_to_dict(cookie_str):
    """
    将cookie字符串转换为字典格式
    :param cookie_str: 原始cookie字符串
    :return: 格式化后的cookie字典
    """
    # 初始化空字典
    cookie_dict = {}

    # 先按分号分割每个cookie键值对
    cookie_pairs = cookie_str.split('; ')

    # 遍历每个键值对，分割键和值
    for pair in cookie_pairs:
        if '=' in pair:
            key, value = pair.split('=', 1)  # 用1限制分割次数，避免值里有=的情况
            cookie_dict[key.strip()] = value.strip()

    return cookie_dict

