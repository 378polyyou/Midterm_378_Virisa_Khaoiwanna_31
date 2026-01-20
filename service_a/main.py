import threading
import uvicorn
from fastapi import FastAPI
from grpc_server import serve as start_grpc_server

# สร้าง instance ของ FastAPI
app = FastAPI()

# Route นี้สำหรับเช็คสถานะเบื้องต้นผ่าน HTTP (REST API)
@app.get("/")
def read_root():
    return {"message": "Service A is running"}

# Event handler ที่จะทำงานเมื่อ FastAPI เริ่มต้นทำงาน
@app.on_event("startup")
def startup_event():
    # เราต้องรัน gRPC server แยกออกมาอีก Thread หนึ่ง
    # เพราะ uvicorn (FastAPI) ก็บล็อก main thread เหมือนกัน
    # ถ้าไม่แยก thread จะทำให้รันได้แค่อย่างเดียว
    thread = threading.Thread(target=start_grpc_server)
    
    # daemon=True หมายถึงถ้า Main program ปิด, thread นี้จะปิดตามทันที
    thread.daemon = True
    thread.start()

# จุดเริ่มต้นของโปรแกรม
if __name__ == "__main__":
    # สั่งรัน FastAPI ด้วย Uvicorn บนพอร์ต 8000
    uvicorn.run(app, host="0.0.0.0", port=8000)
