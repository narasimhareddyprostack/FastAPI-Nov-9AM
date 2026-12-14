from fastapi import APIRouter
router=APIRouter(prefix="/user")

'''
usage:fetch all users
API URL: http://127.0.0.1:8000/user/all
Method Type:GET
Requried Fields:None
'''
@router.get("/all")
def get_users():
    return {"msg":"Fetching User Details"}