import grpc
import sys
import os

# เพิ่ม path เพื่อให้ import proto ได้
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from proto import user_pb2
from proto import user_pb2_grpc

def get_user(user_id: int):
    # เชื่อมต่อไปยัง Service A ผ่าน gRPC
    # 'service_a' คือ hostname ที่กำหนดไว้ใน docker-compose.yml
    # '50051' คือ port ที่ Service A เปิดรอรับ gRPC request
    # insecure_channel ใช้สำหรับการเชื่อมต่อแบบไม่มี SSL (internal network)
    with grpc.insecure_channel('service_a:50051') as channel:
        # สร้าง Stub (Client object)
        stub = user_pb2_grpc.UserServiceStub(channel)
        
        # เรียก remote method 'GetUser' เหมือนเรียกฟังก์ชันปกติ
        # ส่ง UserRequest ที่มี user_id เข้าไป
        response = stub.GetUser(user_pb2.UserRequest(user_id=user_id))
        
        # แปลงข้อมูลจาก Response object เป็น Python Dictionary เพื่อส่งกลับ
        return {
            "user_id": response.user_id,
            "name": response.name,
            "email": response.email
        }
