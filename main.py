from fastapi import FastAPI,HTTPException

app = FastAPI()

employees =[
    {"id":1,"name":"Soumyadeep","Department":"AI"},
    {"id":2,"name":"Surya","Department":"Design"},
    {"id":3,"name":"Soumyadeep","Department":"AI"}
]




@app.get("/")
def home():
    return {"message": "Welcome to Employee Management API"}


@app.get("/employees")
def get_employees():
    return employees

@app.get("/employees/{employee_id}")
def get_employee_id(employee_id:int):
    for employee in employees:
        if(employee["id"] == employee_id):
            return employee
        
    raise HTTPException(
        status_code=404,
        detail="Employee not Found"
    )

    
