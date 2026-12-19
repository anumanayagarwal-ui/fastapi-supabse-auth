from fastapi import Depends, HTTPException
from auth import get_current_user


def require_admin(current_user=Depends(get_current_user)):

    user_role = current_user.app_metadata.get("role")

    if user_role != "admin":
        raise HTTPException(
            status_code=403,
            detail="You are not authorized to access this resource"
        )

    return current_user