import uvicorn
from fastapi import FastAPI
from grpc_client import get_user

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Service B is running"}

# Endpoint นี้รับ request แบบ REST API (HTTP GET)
# แล้วไปเรียกข้อมูลจาก Service A อีกทีผ่าน gRPC
@app.get("/user/{user_id}")
def read_user(user_id: int):
    # เรียกฟังก์ชันที่หุ้ม gRPC client ไว้
    # ผลลัพธ์ที่ได้จะถูกแปลงเป็น JSON โดยอัตโนมัติด้วย FastAPI
    return get_user(user_id)

if __name__ == "__main__":
    # Service B รันบนพอร์ต 8001
    uvicorn.run(app, host="0.0.0.0", port=8001)
