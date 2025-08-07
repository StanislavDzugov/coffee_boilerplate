from pydantic import BaseModel, ConfigDict


class UserDTO(BaseModel):
    id: int
    username: str
    is_active: bool

    class Config:
        model_config = ConfigDict(from_attributes=True)
