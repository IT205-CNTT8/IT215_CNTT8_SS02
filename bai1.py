from fastapi import FastAPI

app = FastAPI()

# Dữ liệu mẫu
students = ["An", "Binh", "Cuong"]

# Legacy code (lỗi)
# @app.get("/getStudents")
# def get_students():
#     return "Danh sach sinh vien: " + str(students)

# Lỗi:
# - Trả về string, không phải JSON array nên frontend không parse được
# - Dùng str(list) làm mất cấu trúc dữ liệu
# - Endpoint đặt tên theo động từ, không đúng REST

@app.get("/students")
def get_students():
    # Trả trực tiếp list, FastAPI tự convert sang JSON array
    return students

# Luồng xử lý:
# Client gọi GET /students
# -> FastAPI gọi hàm get_students
# -> Trả về list
# -> Convert thành JSON ["An", "Binh", "Cuong"]