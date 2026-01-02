import bcrypt


def hash_password_bcrypt(password: str) -> str:
    """bcryptでパスワードをハッシュ化"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password_bcrypt(password: str, hashed: str) -> bool:
    """bcryptでパスワードを検証"""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def calcDevide(val1: int, val2: int) -> int:
    if val2 == 0:
        raise ValueError("val2 cannot be zero")
    return val1 // val2
