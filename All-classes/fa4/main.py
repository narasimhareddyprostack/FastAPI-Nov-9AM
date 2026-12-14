from fastapi import FastAPI
app=FastAPI()

'''
Rest API-1
-----------
usage: create new emp
API URL: http://127.0.0.1:8000/emp/
Method Type:POST
Required fields: ---
Access Type:Public
'''
@app.post("/emp")
def create_emp():
    return {'msg':'Employee Created sucessfully'}


'''
Rest API-2
-----------
usage: fetch all employees
API URL: http://127.0.0.1:8000/emp/
Method Type:GET
Required fields: ---
Access Type:Public
'''
@app.get("/emp")
def get_employees():
    return {'msg':'Fetch all employees'}

'''
Rest API-3
-----------
usage: update  emp
API URL: http://127.0.0.1:8000/emp/
Method Type:PUT
Required fields: ---
Access Type:Public    
'''
@app.put("/emp")
def update_emp():
    return {'msg':'employee updated successfully'}


'''
Rest API-4
-----------
usage: delete  emp
API URL: http://127.0.0.1:8000/emp/
Method Type:DELETE
Required fields: ---
Access Type:Public
'''

@app.delete("/emp")
def delete_emp():
    return {'msg':'Employee Deleted'}