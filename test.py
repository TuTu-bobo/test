import datetime
import random


def get_datetime_and_random():
    """
    获取当前日期和随机数
    
    返回:
        tuple: (日期字符串, 随机数)
    """
    # 获取当前日期，格式为 YYYYMMDD
    current_date = datetime.datetime.now().strftime("%Y%m%d")
    
    # 生成随机数（这里示例用 1-9999 的随机整数，你可以根据需要调整范围）
    random_num = random.randint(1, 9999)
    
    return current_date, random_num


if __name__ == "__main__":
    # 获取日期和随机数
    date_str, rand_num = get_datetime_and_random()
    
    # 打印 日期_随机数
    print(f"{date_str}_{rand_num}")
