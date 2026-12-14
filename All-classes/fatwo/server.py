from fastapi import FastAPI
app=FastAPI()

employees=[
    {'eid':101,'ename':'RG'},
    {'eid':102,'ename':'SG'},
    {'eid':103,'ename':'PG'},
    {'eid':104,'ename':'Modi'}
]

'''
usage: Application Root Request
API URL: http://127.0.0.1:8000/
Method Type:GET
Required Fields: None
Access Type:Public
'''
@app.get("/")
def root_req():
    return {'msg':'Application Root Request'}

'''
usage: create new employee
API URL: http://127.0.0.1:8000/create
Method Type:POST
Required Fields: ---
Access Type:Public
'''
@app.post("/create")
def create_emp():
    return {'msg':'New Emloyee Created Successfully'}


'''
usage: fetch all employees
API URL: http://127.0.0.1:8000/read
Method Type:GET
Required Fields: None
Access Type:Public
'''
@app.get("/read")
def get_employees():
    return employees