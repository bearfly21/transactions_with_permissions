from pydantic import BaseModel, model_validator

class UserLoginSchema(BaseModel):
    username:str
    password:str


class UserRegisterSchema(UserLoginSchema):
    confirm_password:str
    
    @model_validator(mode="before")
    def validate_passwords(self):
        if self["password"] != self["confirm_password"]:
            raise ValueError("passwords not match")
        return self
    
class UserSchema(BaseModel):
    id:int
    username:str


class RoleCreateSchema(BaseModel):
    name:str
    permissions:list[int]