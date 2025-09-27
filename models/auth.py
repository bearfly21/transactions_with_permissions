from database import BaseModel
from sqlalchemy import Integer, String, ForeignKey, Table, Column
from sqlalchemy.orm import Mapped, mapped_column, relationship

from models.app import Transaction


user_permissions = Table(
    "user_permissions",
    BaseModel.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("permission_id", Integer, ForeignKey("permissions.id"), primary_key=True)
    )

user_roles = Table(
    "user_roles",
    BaseModel.metadata,
    Column("user_id", Integer, ForeignKey("users.id"), primary_key=True),
    Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True)
    )

role_permissions = Table(
    "role_permissions",
    BaseModel.metadata,
    Column("role_id", Integer, ForeignKey("roles.id"), primary_key=True),
    Column("permission_id", Integer, ForeignKey("permissions.id"), primary_key=True)
    )


class User(BaseModel):
    __tablename__ = "users"
    
    id:Mapped[int] = mapped_column(Integer, primary_key = True)
    username:Mapped[str] = mapped_column(String, unique = True, nullable=False)
    password:Mapped[str] = mapped_column(String, nullable= False)
    
    permissions:Mapped[list["Permission"]] = relationship("Permission", secondary=user_permissions, back_populates="users")
    roles:Mapped[list["Role"]] = relationship("Role", secondary=user_roles, back_populates="users")
    transactions:Mapped[list["Transaction"]] = relationship("Transaction", back_populates = "user")


class Permission(BaseModel):
    __tablename__ = "permissions"
    
    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    name:Mapped[str] = mapped_column(String, nullable=False, unique=True)
    description:Mapped[str] = mapped_column(String, nullable=False)
        
    users:Mapped[list["User"]] = relationship("User", secondary=user_permissions, back_populates="permissions")    
    roles:Mapped[list["Role"]] = relationship("Role", secondary=role_permissions, back_populates="permissions")

class Role(BaseModel):
    __tablename__ = "roles"
    
    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    name:Mapped[str] = mapped_column(String, nullable=False, unique=True)
    description:Mapped[str] = mapped_column(String, nullable=True)
    
    users:Mapped[list["User"]] = relationship("User", secondary=user_roles, back_populates="roles")    
    permissions:Mapped[list["Permission"]] = relationship("Permission", secondary=role_permissions, back_populates="roles")

class BlackListedToken(BaseModel):
    __tablename__ = "blacklisted_token"
    
    id:Mapped[int] = mapped_column(Integer, primary_key=True)
    token:Mapped[str] = mapped_column(String, nullable=False, unique=True)
