from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router=APIRouter(prefix='/products')
class ProductModel(BaseModel):
    pid:int  
    pname:str   
    price:float 
    category:str

products=[
	{"id": 1, "name": "Wireless Mouse", "description": "Ergonomic wireless mouse", "price": 24.99, "category": "Electronics", "in_stock": True},
	{"id": 2, "name": "Mechanical Keyboard", "description": "Compact mechanical keyboard", "price": 79.99, "category": "Electronics", "in_stock": True},
	{"id": 3, "name": "USB-C Hub", "description": "Seven-port USB-C hub", "price": 39.50, "category": "Electronics", "in_stock": True},
	{"id": 4, "name": "Desk Lamp", "description": "LED desk lamp with adjustable brightness", "price": 32.00, "category": "Home", "in_stock": True},
	{"id": 5, "name": "Insulated Water Bottle", "description": "Stainless steel 750 ml water bottle", "price": 21.95, "category": "Lifestyle", "in_stock": True},
	{"id": 6, "name": "Notebook Set", "description": "Three ruled hardcover notebooks", "price": 14.99, "category": "Stationery", "in_stock": True},
	{"id": 7, "name": "Bluetooth Speaker", "description": "Portable Bluetooth speaker", "price": 54.99, "category": "Electronics", "in_stock": False},
	{"id": 8, "name": "Travel Backpack", "description": "Water-resistant 20-liter backpack", "price": 64.00, "category": "Accessories", "in_stock": True},
	{"id": 9, "name": "Ceramic Coffee Mug", "description": "Minimalist ceramic mug, 350 ml", "price": 12.50, "category": "Home", "in_stock": True},
	{"id": 10, "name": "Running Shoes", "description": "Lightweight everyday running shoes", "price": 89.95, "category": "Sports", "in_stock": True},
	{"id": 11, "name": "Yoga Mat", "description": "Non-slip exercise mat", "price": 29.99, "category": "Sports", "in_stock": True},
	{"id": 12, "name": "Phone Stand", "description": "Adjustable aluminum phone stand", "price": 18.00, "category": "Accessories", "in_stock": True},
	{"id": 13, "name": "Wireless Headphones", "description": "Over-ear headphones with noise isolation", "price": 119.00, "category": "Electronics", "in_stock": False},
	{"id": 14, "name": "Cotton T-Shirt", "description": "Classic fit cotton T-shirt", "price": 19.99, "category": "Clothing", "in_stock": True},
	{"id": 15, "name": "Sunglasses", "description": "Polarized UV-protection sunglasses", "price": 44.50, "category": "Accessories", "in_stock": True},
	{"id": 16, "name": "Cutting Board", "description": "Bamboo kitchen cutting board", "price": 22.00, "category": "Kitchen", "in_stock": True},
	{"id": 17, "name": "French Press", "description": "Glass coffee press with steel filter", "price": 27.99, "category": "Kitchen", "in_stock": True},
	{"id": 18, "name": "External SSD", "description": "Portable 1 TB solid-state drive", "price": 109.99, "category": "Electronics", "in_stock": True},
	{"id": 19, "name": "Plant Pot", "description": "Matte ceramic indoor plant pot", "price": 16.75, "category": "Home", "in_stock": True},
	{"id": 20, "name": "Power Bank", "description": "10,000 mAh portable power bank", "price": 34.99, "category": "Electronics", "in_stock": True},
]
'''
usage: fetch all products
API URL: http://127.0.0.1:8000/products
Method Type:GET
Required Fields:None
Access Type:Public
'''
@router.get("/")
def get_products():
    return products



'''
usage: create new product
API URL: http://127.0.0.1:8000/products
Method Type:POST
Required Fields:pid,pname,price,category
Access Type:Public
'''
@router.post("/create")
def create_product(productmodel:ProductModel):
    #verify product already exist or not
    for prod in products:
        if prod['id']==productmodel.pid:
            raise HTTPException(status_code=404,detail="Product already exits")

    new_product=productmodel.model_dump()
    products.append(new_product) 
    return {"msg":"New Product Created Successfully","product":new_product}