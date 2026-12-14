from fastapi import APIRouter
from fastapi import HTTPException
from typing import Optional
router=APIRouter(prefix='/products')
products=[
    {"id": 1, "name": "Wireless Mouse", "description": "Ergonomic wireless mouse", "price": 2074.17, "currency": "INR", "category": "Electronics", "stock": 50},
    {"id": 2, "name": "Mechanical Keyboard", "description": "Compact mechanical keyboard", "price": 6639.17, "currency": "INR", "category": "Electronics", "stock": 30},
    {"id": 3, "name": "USB-C Hub", "description": "Seven-port USB-C hub", "price": 3319.17, "currency": "INR", "category": "Electronics", "stock": 40},
    {"id": 4, "name": "Laptop Stand", "description": "Adjustable aluminum laptop stand", "price": 2863.50, "currency": "INR", "category": "Accessories", "stock": 25},
    {"id": 5, "name": "Noise-Canceling Headphones", "description": "Over-ear Bluetooth headphones", "price": 10789.17, "currency": "INR", "category": "Electronics", "stock": 18},
    {"id": 6, "name": "Webcam", "description": "1080p USB webcam with microphone", "price": 4564.17, "currency": "INR", "category": "Electronics", "stock": 22},
    {"id": 7, "name": "Portable SSD", "description": "1 TB external solid-state drive", "price": 8217.00, "currency": "INR", "category": "Storage", "stock": 15},
    {"id": 8, "name": "Desk Lamp", "description": "LED desk lamp with adjustable brightness", "price": 2386.25, "currency": "INR", "category": "Home Office", "stock": 35},
    {"id": 9, "name": "Notebook Set", "description": "Set of three lined notebooks", "price": 1036.67, "currency": "INR", "category": "Stationery", "stock": 60},
    {"id": 10, "name": "Insulated Water Bottle", "description": "750 ml stainless steel bottle", "price": 1825.17, "currency": "INR", "category": "Outdoor", "stock": 45},
    {"id": 11, "name": "Bluetooth Speaker", "description": "Portable waterproof Bluetooth speaker", "price": 4149.17, "currency": "INR", "category": "Electronics", "stock": 20},
    {"id": 12, "name": "Phone Charger", "description": "30 W USB-C fast charger", "price": 1659.17, "currency": "INR", "category": "Accessories", "stock": 55},
    {"id": 13, "name": "Phone Case", "description": "Protective shock-resistant phone case", "price": 1369.50, "currency": "INR", "category": "Accessories", "stock": 42},
    {"id": 14, "name": "Fitness Tracker", "description": "Activity tracker with heart-rate monitoring", "price": 5809.17, "currency": "INR", "category": "Fitness", "stock": 16},
    {"id": 15, "name": "Yoga Mat", "description": "Non-slip exercise mat", "price": 2075.00, "currency": "INR", "category": "Fitness", "stock": 28},
    {"id": 16, "name": "Coffee Maker", "description": "Programmable drip coffee maker", "price": 5390.85, "currency": "INR", "category": "Kitchen", "stock": 12},
    {"id": 17, "name": "Ceramic Mug", "description": "350 ml ceramic coffee mug", "price": 829.17, "currency": "INR", "category": "Kitchen", "stock": 70},
    {"id": 18, "name": "Backpack", "description": "Water-resistant 20-liter daypack", "price": 3652.00, "currency": "INR", "category": "Bags", "stock": 24},
    {"id": 19, "name": "Desk Organizer", "description": "Bamboo desktop organizer with compartments", "price": 1556.25, "currency": "INR", "category": "Home Office", "stock": 31},
    {"id": 20, "name": "HDMI Cable", "description": "2-meter 4K HDMI cable", "price": 995.17, "currency": "INR", "category": "Accessories", "stock": 65},
]

'''
usage:get all products
API URL: http://127.0.0.1:8000/products
Method Type:GET
'''
@router.get("/")
def get_products():
    return products



'''
usage: fetch products by category
API URL: http://127.0.0.1:8000/products/cat?category=toys
Method Type:GET
Required Fields: None
'''
@router.get("/cat")
def get_products_category(category:Optional[str]=None):
    if category:
        return [
            prod
            for prod in products
            if prod['category'].lower()==category.lower()
        ] 
    raise HTTPException(status_code=404,detail='No such product category')



'''
usage: fitler products by min and max prices
API URL: http://127.0.0.1:8000/products/filter?min=2000&max=3000
Method Type:GET
'''
@router.get("/filter")
def get_products_condition(min:float=0,max:float=0):
    result=[]
    for product in products:
        if min<=product['price']<=max:
            result.append(product)

    return result