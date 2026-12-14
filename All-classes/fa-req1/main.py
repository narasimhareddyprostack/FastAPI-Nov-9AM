from fastapi import FastAPI

app = FastAPI()

products = [
    {"pid": 1, "pname": "Wireless Mouse", "price": 25.99, "category": "Electronics"},
    {"pid": 2, "pname": "Mechanical Keyboard", "price": 79.99, "category": "Electronics"},
    {"pid": 3, "pname": "USB-C Hub", "price": 34.50, "category": "Electronics"},
    {"pid": 4, "pname": "Cotton T-Shirt", "price": 18.99, "category": "Clothing"},
    {"pid": 5, "pname": "Running Shoes", "price": 64.95, "category": "Footwear"},
    {"pid": 6, "pname": "Coffee Mug", "price": 12.49, "category": "Kitchen"},
    {"pid": 7, "pname": "Desk Lamp", "price": 29.99, "category": "Home"},
    {"pid": 8, "pname": "Backpack", "price": 45.00, "category": "Accessories"},
    {"pid": 9, "pname": "Water Bottle", "price": 22.75, "category": "Sports"},
    {"pid": 10, "pname": "Yoga Mat", "price": 27.50, "category": "Fitness"},
    {"pid": 11, "pname": "Notebook", "price": 8.99, "category": "Stationery"},
    {"pid": 12, "pname": "Bluetooth Speaker", "price": 49.99, "category": "Electronics"},
    {"pid": 13, "pname": "Denim Jeans", "price": 54.25, "category": "Clothing"},
    {"pid": 14, "pname": "Toaster", "price": 39.95, "category": "Appliances"},
    {"pid": 15, "pname": "Sunglasses", "price": 19.99, "category": "Accessories"},
    {"pid": 16, "pname": "Indoor Plant", "price": 16.50, "category": "Garden"},
    {"pid": 17, "pname": "Power Bank", "price": 31.99, "category": "Electronics"},
    {"pid": 18, "pname": "Cookware Set", "price": 89.99, "category": "Kitchen"},
    {"pid": 19, "pname": "Board Game", "price": 24.99, "category": "Toys"},
    {"pid": 20, "pname": "Wall Clock", "price": 21.75, "category": "Home"},
]

'''
usage: Get all Products
Rest aPI URL: http://127.0.0.1:8000/products
Method Type:GET
Required Fields: None
Access Type: Public
'''

@app.get("/products")
def get_products():
    return products


'''
usage: Get product by Id
Rest aPI URL: http://127.0.0.1:8000/products/101
Rest aPI URL: http://127.0.0.1:8000/products/102
Method Type:GET
Required Fields: None
Access Type: Public
'''
@app.get("/products/{pid}")
def get_productdetails(pid:int):
    product=list(filter(lambda product:product['pid']==pid,products))
    return product


'''
usage: Get all  Products based on categroy
Rest aPI URL: http://127.0.0.1:8000/category/stationary
Method Type:GET
Required Fields: None
Access Type: Public
'''

@app.get("/category/{cat_name}")
def get_products_by_category(cat_name:str):
    cat_products=list(filter(lambda p:p['category']==cat_name,products))
    return cat_products