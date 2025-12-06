import ijson
import csv
import sys
import chardet  # 需安装：pip install chardet
from pathlib import Path


def detect_file_encoding(file_path):
    """
    检测文件编码
    :param file_path: 文件路径
    :return: 检测到的编码
    """
    with open(file_path, 'rb') as f:
        raw_data = f.read(1024 * 1024)  # 读取1MB数据用于检测
    result = chardet.detect(raw_data)
    encoding = result['encoding']
    confidence = result['confidence']
    print(f"检测到文件编码：{encoding}（置信度：{confidence:.2f}）")
    return encoding


def flatten_nested(obj, parent_key='', delimiter='.', array_sep=','):
    """
    递归扁平化嵌套字典/列表
    """
    items = []
    if isinstance(obj, dict):
        for k, v in obj.items():
            new_key = f"{parent_key}{delimiter}{k}" if parent_key else k
            items.extend(flatten_nested(v, new_key, delimiter, array_sep).items())
    elif isinstance(obj, list):
        basic_types = (int, float, str, bool, type(None))
        if all(isinstance(i, basic_types) for i in obj):
            items.append((parent_key, array_sep.join(map(str, obj))))
        else:
            for i, v in enumerate(obj):
                new_key = f"{parent_key}{delimiter}{i}" if parent_key else str(i)
                items.extend(flatten_nested(v, new_key, delimiter, array_sep).items())
    else:
        items.append((parent_key, obj))
    return dict(items)


def read_json_with_encoding(file_path, encodings=None):
    """
    尝试多种编码读取JSON文件
    :param file_path: 文件路径
    :param encodings: 尝试的编码列表
    :return: 文件对象、使用的编码
    """
    if encodings is None:
        encodings = ['utf-8', 'gbk', 'gb2312', 'utf-16', 'latin-1']
    for encoding in encodings:
        try:
            f = open(file_path, 'r', encoding=encoding)
            # 尝试读取一行验证编码
            f.read(1)
            f.seek(0)  # 重置文件指针
            print(f"使用编码 {encoding} 成功读取文件")
            return f, encoding
        except (UnicodeDecodeError, LookupError):
            continue
    raise ValueError(f"无法识别文件编码，尝试的编码：{encodings}")


def write_batch(csv_path, batch_data, all_headers, write_header, encoding='utf-8-sig'):
    """
    写入批次数据到CSV文件（默认utf-8-sig编码）
    """
    headers = sorted(all_headers)
    mode = 'w' if write_header else 'a'
    # newline='' 避免Windows下换行符问题
    with open(csv_path, mode, newline='', encoding=encoding) as f:
        writer = csv.DictWriter(f, fieldnames=headers)
        if write_header:
            writer.writeheader()
        writer.writerows(batch_data)


def json2csv_large(json_path, csv_path, batch_size=1000, csv_encoding='utf-8-sig'):
    """
    流式解析JSON数组文件并转换为CSV（优化编码处理）
    """
    batch_data = []
    all_headers = set()
    first_write = True

    try:
        # 检测JSON文件编码（可选，也可直接用read_json_with_encoding）
        try:
            json_encoding = detect_file_encoding(json_path)
            f, json_encoding = read_json_with_encoding(json_path, [json_encoding])
        except:
            f, json_encoding = read_json_with_encoding(json_path)

        print("开始解析JSON文件...")
        parser = ijson.items(f, 'item')
        for idx, item in enumerate(parser):
            flat_item = flatten_nested(item)
            all_headers.update(flat_item.keys())
            batch_data.append(flat_item)

            if (idx + 1) % batch_size == 0:
                print(f"已解析{idx + 1}行，准备写入...")
                write_batch(csv_path, batch_data, all_headers, first_write, csv_encoding)
                batch_data = []
                first_write = False

        if batch_data:
            print(f"解析完成，共{idx + 1}行，写入最后一批...")
            write_batch(csv_path, batch_data, all_headers, first_write, csv_encoding)

        f.close()
        print(f"转换完成！CSV文件已保存至：{csv_path}")

    except FileNotFoundError:
        print(f"错误：找不到JSON文件 {json_path}", file=sys.stderr)
        sys.exit(1)
    except ValueError as e:
        print(f"错误：{str(e)}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"错误：{str(e)}", file=sys.stderr)
        sys.exit(1)


if __name__ == '__main__':
    if len(sys.argv) == 3:
        json_path = sys.argv[1]
        csv_path = sys.argv[2]
    else:
        json_path = "data.json"
        csv_path = "output.csv"

    json2csv_large(
        json_path=json_path,
        csv_path=csv_path,
        batch_size=1000,
        csv_encoding='utf-8-sig'  # 优先使用utf-8-sig，也可改为gbk/gb2312
    )