from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client

url = "https://auxfvlomzqqwmusshqol.supabase.co"
key ="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImF1eGZ2bG9tenFxd211c3NocW9sIiwicm9sZSI6ImFub24iLCJpYXQiOjE3ODM2NzQyNjAsImV4cCI6MjA5OTI1MDI2MH0.uSM9RlXHLjwi6JKnFKYaxiIvLOOVS62UIsYAWfkFlTQ"

supabase = create_client(url, key)

app = FastAPI()

class Student(BaseModel):
    name: str
    age: int
    department: str

@app.post("/student")
def add_student(data: Student):

    try:
        result = supabase.table("students").insert({
            "name": data.name,
            "age": data.age,
            "department": data.department
        }).execute()

        return {
            "success": True,
            "data": result.data
        }

    except Exception as e:
        print("ERROR:", e)
        return {
            "success": False,
            "error": str(e)
        }
