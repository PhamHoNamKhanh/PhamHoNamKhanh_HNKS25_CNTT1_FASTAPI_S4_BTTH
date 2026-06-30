from fastapi import FastAPI , Query
app = FastAPI()
courses = [
    {
        "id": 1,
        "name": "Python Basic",
        "category": "backend",
        "price": 3000000,
        "mode": "online"
    },
    {
        "id": 2,
        "name": "Java Web",
        "category": "backend",
        "price": 5000000,
        "mode": "offline"
    },
    {
        "id": 3,
        "name": "Web Frontend",
        "category": "frontend",
        "price": 4000000,
        "mode": "online"
    }
]
@app.get("/courses")
async def get_course():
    return{"message": "Lấy danh sách khóa học thành công",
           "data": courses}
    
@app.get("/courses/search")
async def search_course(mode: str = Query(default=""), category : str = Query(default="")):
    if mode and category:
        courses_list = [course for course in courses if course["mode"] == mode and course["category"] == category]
    elif mode:
        courses_list = [course for course in courses if course["mode"] == mode]
    elif category:
        courses_list = [course for course in courses if course["category"] == category]
    return courses_list

@app.get("/courses/{course_id}")
async def get_course_id(course_id:int):
    for course in courses:
        if course["id"] == course_id:
            return course