from fastapi import FastAPI,HTTPException
from typing import Optional
products = [
    {"pid": 1, "pname": "Wireless Mouse", "price": 25.99, "category": "Electronics"},
    {"pid": 2, "pname": "Mechanical Keyboard", "price": 79.99, "category": "Electronics"},
    {"pid": 3, "pname": "USB-C Hub", "price": 100, "category": "Electronics"},
    {"pid": 4, "pname": "Cotton T-Shirt", "price": 18.99, "category": "Clothing"},
    {"pid": 5, "pname": "Running Shoes", "price": 64.95, "category": "Footwear"},
    {"pid": 6, "pname": "Coffee Mug", "price": 12.49, "category": "Kitchen"},
    {"pid": 7, "pname": "Jas Lamp", "price": 29.99, "category": "Home"},
    {"pid": 8, "pname": "Jaswanth Backpack", "price": 45.00, "category": "Accessories"},
    {"pid": 9, "pname": "Water Bottle", "price": 22.75, "category": "Sports"},
    {"pid": 10, "pname": "Yoga Mat Jas", "price": 27.50, "category": "Fitness"},
    {"pid": 11, "pname": "Notebook", "price": 8.99, "category": "Stationery"},
    {"pid": 12, "pname": "Bluetooth Speaker", "price": 49.99, "category": "Electronics"},
    {"pid": 13, "pname": "Water Jeans", "price": 54.25, "category": "Clothing"},
    {"pid": 14, "pname": "Toaster", "price": 39.95, "category": "Appliances"},
    {"pid": 15, "pname": "Sunglasses", "price": 19.99, "category": "Accessories"},
    {"pid": 16, "pname": "Indoor Plant", "price": 16.50, "category": "Garden"},
    {"pid": 17, "pname": "Power Bank", "price": 31.99, "category": "Electronics"},
    {"pid": 18, "pname": "Cookware Set", "price": 89.99, "category": "Kitchen"},
    {"pid": 19, "pname": "Board Game", "price": 24.99, "category": "Toys"},
    {"pid": 20, "pname": "Wall Clock", "price": 21.75, "category": "Home"},
]

app=FastAPI()
'''
Rest API -1
--------------------
usage : Get product using product ID
Rest API URL: http://127.0.0.1:8000/products/{pid}
Method Type:GET
Required Fields: None
Access Type:Public

'''
@app.get("/products/{pid}")
def get_product(pid:int):
    for product in products:
        if product['pid']==pid:
            return product 
    raise HTTPException(status_code=404,detail="Product Not Found")

'''
Rest API -2
--------------------
usage :Get products using category in path
Rest API URL: http://127.0.0.1:8000/category/Toys
Method Type:GET
Required Fields: None
Access Type:Public
'''
@app.get("/category/{cat_name}")
def get_products_category(cat_name:str):
    """ cat_products=[product 
                  for product in products 
                  if product['category'].lower() == cat_name.lower()
                  ] """
    cat_products=list(filter(lambda p:p['category'].lower()==cat_name.lower(),products))
    if len(cat_products)==0:
        raise HTTPException(status_code=404,detail="No Products")
    return cat_products

'''
Rest API -3
--------------------
usage :Get products below a maximum price
Rest API URL: http://127.0.0.1:8000/products/price/1000
Method Type:GET
Required Fields: None
Access Type:Public
'''
@app.get("/products/price/{max_price}")
def get_products_price(max_price:int):
    #result_list=[p for p in products if p['price']<=max_price]
    result_list=list(filter(lambda p:p['price']<=max_price,products))
    
    if len(result_list) ==0:
        raise HTTPException(status_code=404,detail="No Products")
    
    return result_list

'''
Rest API-4
-------------------------------------
Usage: Search product by keyword
API URL: http://127.0.0.1:8000/search/watch
Method Type:GET
Required Fields: None 
Access Type:Public 
'''
@app.get("/search/{keyword}")
def get_products_keyword(keyword:Optional[str]=None):
    if keyword:
        filtered_products=list(filter(lambda p:keyword.lower() in p['pname'].lower(),products))
        return filtered_products
        """ return [
                product 
                for product in products 
                if keyword.lower() in product['pname'].lower()
                ]  """

    raise HTTPException(status_code=404,detail="No such products")


'''

Rest API-5
-------------------------------------
Usage: Get product discount using product ID
API URL: http://127.0.0.1:8000/products/1/discount
Method Type:GET
Required Fields: None 
Access Type:Public 

'''
@app.get("/products/{pid}/discount")
def get_product_discount(pid:int,discount:int=10):
    for product in products:
        if product['pid']==pid:
            final_price=product['price']-(product['price']*discount/100)
            return {
                "Product Id": product['pid'],
                "Product Name":product['pname'],
                "Original Price":product['price'],
                "Discounted Price":final_price
            } 

    raise HTTPException(status_code=404,detail="No Such Product with PID")