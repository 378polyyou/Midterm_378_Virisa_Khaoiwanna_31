378_วีริศา เขียววรรณา
# Project Structure
Midterm_378_Virisa_Khaoiwanna_31/
├── service_a/                  # Service สำหรับให้บริการข้อมูล (Provider)
│   ├── proto/
│   │   └── user.proto          # ไฟล์กำหนดโครงสร้างข้อมูลและ Service Interface สำหรับ gRPC
│   ├── Dockerfile              # คำสั่งสร้าง Image สำหรับ Service A
│   ├── grpc_server.py          # โค้ดส่วน Server ของ gRPC
│   └── main.py                 # โค้ดหลัก FastAPI และสั่งรัน gRPC Server
├── service_b/                  # Service สำหรับเรียกใช้ข้อมูล (Consumer)
│   ├── proto/
│   │   └── user.proto          # ไฟล์ proto ที่เหมือนกับ Service A
│   ├── Dockerfile              # คำสั่งสร้าง Image สำหรับ Service B
│   ├── grpc_client.py          # โค้ดส่วน Client เชื่อมต่อ gRPC
│   └── main.py                 # โค้ดหลัก FastAPI ที่มี Endpoint รับ Request จากผู้ใช้
├── docker-compose.yml          # ไฟล์ควบคุมการรัน Docker Containers ทั้งหมด
├── requirments.txt             # รายชื่อ Library ที่จำเป็น
└── readme.txt                  # ไฟล์อธิบายโปรเจคนี้

# การทำงานของโปรเจค (Project Explanation)
โปรเจคนี้คือระบบ Microservices อย่างง่ายที่สื่อสารกันด้วย gRPC โดยประกอบไปด้วย 2 Services หลัก:

1. **Service A (gRPC Server):**
   - ทำหน้าที่เป็น "ผู้ให้บริการ" (Provider) ข้อมูล User
   - รัน gRPC Server บนพอร์ต 50051 เพื่อรอรับ Request จาก Service อื่น
   - รัน FastAPI บนพอร์ต 8000 (สำหรับ Health Check หรือตรวจสอบสถานะ)

2. **Service B (gRPC Client / REST API):**
   - ทำหน้าที่เป็น "ผู้เรียกใช้" (Consumer) หรือเป็น Frontend Gateway
   - เปิด FastAPI (REST API) บนพอร์ต 8001 เพื่อให้ User เข้าถึงผ่าน Browser ได้
   - เมื่อ User เรียก Endpoint `/user/{id}` Service B จะทำการ:
     1. รับ Request จาก Browser
     2. แปลง Request และส่งต่อไปยัง Service A ผ่าน protocol gRPC (ที่เร็วกว่า HTTP ปกติ)
     3. รับผลลัพธ์จาก Service A และส่งกลับให้ User เป็น JSON

# วิธีการรัน (How to run)
1. เปิด Terminal ในโฟลเดอร์หลักของโปรเจค
2. รันคำสั่ง:
   docker-compose up --build
3. รอจนกว่า Docker จะสร้าง Image และรัน Container เสร็จสิ้น (ขึ้นสถานะ Started)

# การใช้งานและผลลัพธ์ที่คาดหวัง (Usage & Expected Output)
1. เปิด Web Browser
2. เข้าไปที่ URL: http://localhost:8001/user/1
3. ผลลัพธ์ที่หน้าจอควรจะเป็น JSON ดังนี้:
   {
       "user_id": 1,
       "name": "User 1",
       "email": "user1@example.com"
   }

# คำอธิบายเพิ่มเติม
- **gRPC**: ใช้สำหรับการสื่อสารระหว่าง Service (Service B -> Service A) ซึ่งมีประสิทธิภาพสูง
- **RESTful API**: ใช้สำหรับการสื่อสารระหว่าง User กับ Service B (User -> Service B) เพื่อความง่ายในการเข้าถึงผ่าน Web
- **Docker Compose**: ช่วยจำลองสภาพแวดล้อมและ Network ให้ทั้ง 2 Service มองเห็นกันผ่านชื่อ Hostname (`service_a`) ได้
