from fastapi import APIRouter
router=APIRouter(prefix="/order")
'''
usage:Get Order by ID
API URL: http://127.0.0.1:8000/order/101
Method Type:GET
Requird Fields: None
'''
@router.get("/{order_Id}")
def get_orderdetails(order_Id:int):
    return {"msg":"Fetching order details"}