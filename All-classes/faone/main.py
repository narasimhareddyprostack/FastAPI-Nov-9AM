from fastapi import FastAPI
#create fastapi - app
app=FastAPI()

@app.get("/")
def root_req():
    return {'msg':'Application Root Request','avail':True}

@app.get("/about")
def about():
    return {'msg':'About Page'}

@app.get("/contact")
def contact_page():
    return {'msg':'Contact Page'}