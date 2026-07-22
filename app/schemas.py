from pydantic import BaseModel, EmailStr,ConfigDict
class Createuser(BaseModel):
    email:EmailStr
    password:str
    model_config = ConfigDict(from_attributes=True)


class Userout(BaseModel):
    id:int
    email:EmailStr
    model_config = ConfigDict(from_attributes=True)

class Userlogin(BaseModel):
    email:EmailStr
    password:str
    model_config = ConfigDict(from_attributes=True)