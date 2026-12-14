from fastapi import FastAPI

from routes.userrouter import router as userrouter
from routes.productrouter import router as productrouter
from routes.orderrouter import router as orderrouter

app=FastAPI()
'''
usage:Root Request
API URL: http://127.0.0.1:8000/
Method Type:GET
'''
@app.get("/")
def root_req():
    return {'msg':'Application Root Request'}

app.include_router(userrouter)
app.include_router(productrouter)
app.include_router(orderrouter)