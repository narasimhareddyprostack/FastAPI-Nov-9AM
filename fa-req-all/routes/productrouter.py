from fastapi import APIRouter,HTTPException,Header
from models.product import ProductModel
from typing import Optional
router=APIRouter(prefix='/products')
products=[
    {"pid": 1, "name": "Wireless Mouse", "price": 24.99, "category": "Accessories"},
    {"pid": 2, "name": "Mechanical Keyboard", "price": 89.99, "category": "Accessories"},
    {"pid": 3, "name": "USB-C Hub", "price": 39.99, "category": "Adapters"},
    {"pid": 4, "name": "Laptop Stand", "price": 32.50, "category": "Accessories"},
    {"pid": 5, "name": "Noise-Canceling Headphones", "price": 129.99, "category": "Audio"},
    {"pid": 6, "name": "Webcam", "price": 59.99, "category": "Vpideo"},
    {"pid": 7, "name": "Portable SSD", "price": 109.99, "category": "Storage"},
    {"pid": 8, "name": "Bluetooth Speaker", "price": 49.99, "category": "Audio"},
    {"pid": 9, "name": "Smartphone Stand", "price": 14.99, "category": "Accessories"},
    {"pid": 10, "name": "Wireless Charger", "price": 27.99, "category": "Charging"},
    {"pid": 11, "name": "Monitor Light Bar", "price": 44.99, "category": "Accessories"},
    {"pid": 12, "name": "Gaming Mouse Pad", "price": 19.99, "category": "Accessories"},
    {"pid": 13, "name": "Ethernet Adapter", "price": 18.50, "category": "Adapters"},
    {"pid": 14, "name": "Portable Power Bank", "price": 34.99, "category": "Charging"},
    {"pid": 15, "name": "Ergonomic Office Chair", "price": 249.99, "category": "Furniture"},
    {"pid": 16, "name": "27-inch Monitor", "price": 219.99, "category": "Displays"},
    {"pid": 17, "name": "Desk Organizer", "price": 22.00, "category": "Accessories"},
    {"pid": 18, "name": "USB Microphone", "price": 74.99, "category": "Audio"},
    {"pid": 19, "name": "Cable Management Kit", "price": 12.99, "category": "Accessories"},
    {"pid": 20, "name": "Laptop Backpack", "price": 64.99, "category": "Bags"},
]
'''

Rest API -2
---------------
usage: Fetch all products
API URL: http://127.0.0.1:8000/products 
Method Type:GET
Requried Fields:None 
Access Type:public
'''
@router.get("/")
def get_products():
    return products  


'''
Rest API -3
---------------
usage: Fetch product by pid
API URL: http://127.0.0.1:8000/products/1
Method Type:GET
Requried Fields:None 
Access Type:public
'''
@router.get("/{ppid}")
def get_product(ppid:int):
    for product in products:
        if product['pid']==ppid:
            return product

    raise HTTPException(status_code=404,detail="Product Not Available")      


'''
Rest API - 4
---------------
Usage: Create New Product
API URL: http://127.0.0.1:8000/products/create
Method Type: POST
Required Fields: pid, pname, price, category
Access Type: Public
'''

@router.post("/create")
def create_product(productmodel: ProductModel):

    # Step 1: Check whether product ID already exists
    for product in products:
        if product['pid'] == productmodel.pid:
            raise HTTPException(
                status_code=409,
                detail="Product Already Exists"
            )

    # Step 2: Convert Pydantic model into dictionary
    new_product = productmodel.model_dump()

    # Step 3: Add new product to products list
    products.append(new_product)

    # Step 4: Return success response
    return {
        'msg': 'New Product Created Successfully',
        'product': new_product
    }



'''
Rest API -5
---------------
usage: get product details by pid 
API URL: http://127.0.0.1:8000/products/1/details 
Method Type:GET 
Requried Fields:None
Access Type:public
'''
@router.get("/{ppid}/details")
def get_product_details(ppid:int,user_name:Optional['str']=Header(default=None)):
    for product in products:
        if product['pid']==ppid:
            return {"product":product,
                    "user Name":user_name
                   }

    raise HTTPException(status_code=404,detail="Product not found")