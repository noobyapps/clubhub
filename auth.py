from fastapi import Depends, HTTPException
from jose import jwt

SECRET = "change-me"


def get_current_user(authorization: str = ""):
    token = authorization.replace("Bearer ", "")
    try:
        return jwt.decode(token, SECRET, algorithms=["HS256"])
    except Exception:
        raise HTTPException(status_code=401, detail="log in first")


def require_admin(user=Depends(get_current_user)):
    if not user.get("is_admin"):
        raise HTTPException(status_code=403, detail="admins only")
    return user
