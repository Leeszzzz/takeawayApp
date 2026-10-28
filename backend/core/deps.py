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
    user_id = decode_access_token(token)
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="登录已失效，请重新登陆",
            headers={"WWW-Authenticate": "Bearer"}
        )
    return user_id

CurrentUserId = Annotated[int, Depends(get_current_user_id)]