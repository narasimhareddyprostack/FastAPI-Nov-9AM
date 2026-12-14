from fastapi import FastAPI
app=FastAPI()
'''
Rest API-1
----------
Usage: create new employee
API URL: http://127.0.0.1:8000/emp/create 
Method Type:POST 
Required fields: ---
Access Type:Public
'''
@app.post("/emp/create")
def create_emp():
    return {'msg':'Employee Created successfully'}

'''
Rest API-2
----------
Usage: update  employee
API URL: http://127.0.0.1:8000/emp/update 
Method Type:PUT
Required fields: ---
Access Type:Public
'''
@app.put("/emp/update")
def update_emp():
    return {'msg':'updated sucessfully'}

