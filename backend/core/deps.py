from typing import Annotated
from fastapi import HTTPException, status
from fastapi.params import Depends
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from core.security import decode_access_token

bearer_scheme = HTTPBearer(auto_error=False)


def get_current_user_id(
        cred: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)]
):
    if cred is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未登录",
            headers={"WWW-Authenticate": "Bearer"}
        )
    token = cred.credentials
    user_id, aud = decode_access_token(token)
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="登录已失效，请重新登陆",
            headers={"WWW-Authenticate": "Bearer"}
        )
    if aud != "user":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无权访问",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return user_id

def get_current_merchant_id(
        cred: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer_scheme)]
):
    if cred is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="未登录",
            headers={"WWW-Authenticate": "Bearer"}
        )
    token = cred.credentials
    merchant_id, aud = decode_access_token(token)
    if merchant_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="登录已失效，请重新登陆",
            headers={"WWW-Authenticate": "Bearer"}
        )
    if aud != "merchant":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="无权访问",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return merchant_id

CurrentUserId = Annotated[int, Depends(get_current_user_id)]
CurrentMerchantId = Annotated[int, Depends(get_current_merchant_id)]
