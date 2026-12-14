from fastapi import FastAPI
from routes.productrouter import router as productrouter
app=FastAPI()
'''
Rest API -1
---------------
usage: Application Root Request
API URL: http://127.0.0.1:8000/
Method Type:GET
Requried Fields:None 
Access Type:public
'''
@app.get("/")
def root_req():
    return {"msg":"Application Root Request"}

app.include_router(productrouter)