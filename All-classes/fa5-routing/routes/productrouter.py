from fastapi import APIRouter
router=APIRouter(prefix="/product")
'''
usage: create new product
API URL: http://127.0.0.1:8000/product/create
Method Type:POST
Required Fields:----
'''
@router.post("/create")
def create_product():
    return {'msg':'New Product Created successfully'}