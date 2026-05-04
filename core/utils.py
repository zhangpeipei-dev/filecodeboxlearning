import datetime
import os
import hashlib

async def get_now():
    """
    获取当前时间
    :return:
    """
    return datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8)))

def is_password_hashed(password: str) -> bool:
    """
    检查密码是否已经是哈希格式
    """
    return password.startswith("sha256$") and len(password.split("$")) == 3


def hash_password(password: str) -> str:
    salt = os.urandom(16).hex()
    password_hash = hashlib.sha256(f"{salt}{password}".encode()).hexdigest()
    return f"sha256${salt}${password_hash}"