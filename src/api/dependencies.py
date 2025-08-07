from fastapi import Header, HTTPException, status

from dtos.user import UserDTO


async def get_current_user(
    x_user_id: int = Header(..., alias="X-User-Id"),
    x_username: str = Header(..., alias="X-Username"),
    x_user_active: bool = Header(..., alias="X-User-Active"),
) -> UserDTO:
    user = UserDTO(id=x_user_id, username=x_username, is_active=x_user_active)
    if not user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN, detail="Inactive user"
        )
    return user
