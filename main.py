'''
    1. Tạo môi trường ảo
    2. Cài đặt thư viện
    3. Khởi tạo FastAPI
    4. Chạy chương trình
'''
from fastapi import FastAPI, status, HTTPException
from pydantic import BaseModel, Field, field_validator

courses = [
    {"id": 1, "code": "PY101", "name": "Python Basic", "duration": 30, "fee": 3000000},
    {"id": 2, "code": "API101", "name": "FastAPI Basic", "duration": 24, "fee": 2500000},
    {"id": 3, "code": "JV101", "name": "Java Basic", "duration": 40, "fee": 4000000}
]

class CourseRequest(BaseModel):
    code: str = Field(min_length=1)
    name: str = Field(min_length=1)
    duration: int = Field(gt=0)
    fee: int = Field(ge=0)
    
    
    @field_validator("name", "code")
    @classmethod
    def strip_string(cls, value: str, info):
        stripped = value.strip()
        if not stripped:
            raise ValueError(f"{info.field_name} must not be empty or whitespace")
        return stripped

app = FastAPI()

# =============== Courses ===================
@app.get("/courses", tags=["Courses"], status_code=status.HTTP_200_OK)
def get_courses(keyword: str = None, min_fee: int = None, max_fee: int = 4000000):
    if keyword is not None:
        returned_courses = []
        
        for course in courses:
            if (keyword.lower() in course["name"].lower()) or (keyword.lower() in course["code"].lower()):
                if min_fee and course["fee"] >= min_fee:
                    pass
        
        return {
            "status": "success",
            "message": "Lấy danh sách khoá học thành công",
            "data": returned_courses
        }
        
    return {
        "status": "success",
        "message": "Lấy danh sách khoá học thành công",
        "data": courses
    }

@app.get("/courses/{course_id}", tags=["Courses"], status_code=status.HTTP_200_OK)
def get_course_by_id(course_id: int):
    for course in courses:
        if course["id"] == course_id:
            return {
                "status": "success",
                "message": "Lấy khoá học thành công",
                "data": course
            }

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")

@app.post("/courses", tags=["Courses"], status_code=status.HTTP_201_CREATED)
def create_course(course_request: CourseRequest):
    for course in courses:
        if course["code"] == course_request.code:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Code already exists")
        
    new_course = {
        "id": len(courses) + 1,
        "code": course_request.code,
        "name": course_request.name,
        "duration": course_request.duration,
        "fee": course_request.fee
    }
    
    courses.append(new_course)
    
    return {
        "status": "success",
        "message": "Tạo mới dữ liệu thành công",
        "data": new_course
    }

@app.put("/courses/{course_id}", tags=["Courses"], status_code=status.HTTP_200_OK)
def update_course(course_id: int, course_request: CourseRequest):
    for index, course in enumerate(courses):
        if course["id"] == course_id:
            courses[index].update(course_request)
            
            return {
                "status": "success",
                "message": "Cập nhật khoá học thành công"
            }
            
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Course not found")
