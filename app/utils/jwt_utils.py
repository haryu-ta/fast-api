from datetime import datetime, timedelta, timezone
from fastapi import HTTPException
from jose import ExpiredSignatureError, JWTError, jwt

SECRET_KEY = "a68bb1463ba870eb1be07c00639e3eb691c99f0709e14aa63fad091be2c6781a"
ALGORITHM = "HS256"


def create_access_token(data: dict) -> str:
    """JWTアクセストークンを作成"""
    to_encode = data.copy()

    # 30分間有効なトークン
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)

    to_encode.update({"exp": expire})
    # openssl rand -hex 32 秘密鍵の作成
    encoded_jwt = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM,
    )
    return encoded_jwt


def verify_token(token: str) -> dict:
    """JWTトークンを検証してペイロードを返す"""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except JWTError:
        raise Exception("Invalid token")
