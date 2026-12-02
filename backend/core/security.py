import datetime
import bcrypt
import jwt

SECRET_KEY = "Leesz6789111315171192122322527293133"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7
BCRYPT_MAX_BYTES = 72


def hash_password(plain: str):
    raw = plain.encode('utf-8')
    if len(raw) > BCRYPT_MAX_BYTES:
        raise ValueError("密码过长")
    return bcrypt.hashpw(raw, bcrypt.gensalt()).decode('utf-8')


def verify_password(plain: str, hashed: str):
    raw = plain.encode('utf-8')
    if len(raw) > BCRYPT_MAX_BYTES:
        return False
    return bcrypt.checkpw(raw, hashed.encode('utf-8'))


def create_user_access_token(user_id: int):
    now = datetime.datetime.now(datetime.timezone.utc)
    payload = {
        "sub": str(user_id),
        "aud": str("user"),
        "iat": now,
        "exp": now + datetime.timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def create_merchant_access_token(merchant_id: int):
    now = datetime.datetime.now(datetime.timezone.utc)
    payload = {
        "sub": str(merchant_id),
        "aud": str("merchant"),
        "iat": now,
        "exp": now + datetime.timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM],
            options={"verify_aud": False} # 放在下层检测
        )
        return int(payload["sub"]), str(payload["aud"])
    except (jwt.PyJWTError, KeyError, TypeError, ValueError):
        return None, None
