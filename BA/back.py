from fastapi import FastAPI
from pydantic import BaseModel
from supabase import create_client

url = "https://auxfvlomzqqwmusshqol.supabase.co"
key ="sb_publishable_uygW_66KJcN8NacWl640Ww_D2n3FPXY"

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