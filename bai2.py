from fastapi import FastAPI

app = FastAPI()

# Dữ liệu mẫu
students = [
    {"id": 1, "name": "An"},
    {"id": 2, "name": "Binh"},
    {"id": 3, "name": "Cuong"},
]
# Endpoint hiện tại: /student
# Sai vì:
# - Yêu cầu là /students nên gọi /students bị 404
# - Tên dùng số ít, không đúng ý nghĩa danh sách
# - return students[0] chỉ trả 1 sinh viên, sai nghiệp vụ

# API đúng phải là: GET /students
@app.get("/students")
def get_students():
    # Trả toàn bộ danh sách sinh viên
    return students