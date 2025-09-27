from fastapi import APIRouter, status, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.auth import *
from permissions import has_permission
from schemas.auth_schema  import *
from helpers.utils import *

auth_route = APIRouter()

@auth_route.post("/register",status_code=status.HTTP_201_CREATED, response_model=UserSchema)
async def user_registration(user_data:UserRegisterSchema, db:Session=Depends(get_db)):
    user = is_authenticate(user_data.username)
    if  user:
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User alredy exists")
    hashed_pass = hash_password(user_data.password)
    new_user = User(username = user_data.username, password = hashed_pass)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@auth_route.post("/login", status_code=status.HTTP_200_OK)
async def user_login(user_data:UserLoginSchema, db:Session=Depends(get_db)):
    user = is_authenticate(user_data.username)
    if not user or not verify_password(user_data.password, user.password):
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid cret]dentials")
    return generate_token(user.id)

@auth_route.post("/logout",dependencies=[Depends(JWTBearer())], status_code=status.HTTP_200_OK)
async def user_logout(token:str,db:Session = Depends(get_db)):
    blocked = BlackListedToken(token=token)
    db.add(blocked)
    db.commit()
    db.refresh(blocked)
    return {"message":"logged out"}

@auth_route.get("/get_all_user", dependencies=[Depends(has_permission("read_users"))], response_model=list[UserSchema])
async def get_all_users(db:Session=Depends(get_db)):
    users = db.query(User).all()
    return users

@auth_route.post("/add-role-to-user", status_code = status.HTTP_200_OK)
async def add_role_to_user(user_id:int, role_id:int, db:Session=Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    role = db.query(Role).filter(Role.id == role_id).first()
    if user and role:
        user.roles.append(role)
        db.add(user)
        db.commit()
        db.refresh(user)
        return {"message": "role added to user"}
    return HTTPException(status_code = status.HTTP_400_BAD_REQUEST, detail = "User or role not found")
    

@auth_route.post("/add_role", dependencies = [Depends(has_permission("add_roles"))], status_code=status.HTTP_201_CREATED)
async def create_role(role_data:RoleCreateSchema, db:Session=Depends(get_db)):
    role = db.query(Role).filter(Role.name == role_data.name).first()
    if not role:
        role = Role(name = role_data.name)
    permissions = db.query(Permission).filter(Permission.id.in_(role_data.permissions)).all()
    role.permissions.extend(permissions)
    db.add(role)
    db.commit()
    db.refresh(role)
    return{"message":"role added successfully"}

