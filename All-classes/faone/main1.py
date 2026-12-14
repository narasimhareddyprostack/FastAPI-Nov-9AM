from fastapi import FastAPI
#create fastapi - app
app=FastAPI()
'''
Usage:  application root request
API URL: http://localhost:8000/
Method Type:GET
Required Fields: None
Access Type: Public
'''
@app.get("/")
def root_req():
    return {'msg':'Application Root Request'}
'''
Usage: About Page
API URL: http://localhost:8000/about
Method Type:GET
Required Fields: None
Access Type: Public
'''
@app.get("/about")
def about():
    return {'msg':'About Page'}