from fastapi import Depends, HTTPException
from helpers.utils import get_current_user

def has_permission(permission):
    def checker(cuurent_user= Depends(get_current_user)):
        user_permissions = [perm.name for perm in cuurent_user.permissions]
        for role in cuurent_user.roles:
            for perm in role.permissions:
                user_permissions.append(perm.name)
        if not permission in user_permissions:
            return HTTPException(status_code=403, detail="You dont have accsess")    
        return True
    return checker
