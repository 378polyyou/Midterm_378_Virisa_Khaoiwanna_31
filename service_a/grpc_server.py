from concurrent import futures
import grpc
import logging
import sys
import os

# เพิ่มไดเรกทอรีปัจจุบันลงใน path เพื่อให้สามารถ import modules ได้ถูกต้อง
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import คลาสที่ถูกสร้างอัตโนมัติจากไฟล์ .proto
# user_pb2: ประกอบด้วย message classes (UserRequest, UserResponse)
# user_pb2_grpc: ประกอบด้วย Client และ Server classes
from proto import user_pb2
from proto import user_pb2_grpc

# สร้างคลาส UserService ที่สืบทอดมาจาก UserServiceServicer ที่ถูก generate มา
class UserService(user_pb2_grpc.UserServiceServicer):
    
    # ฟังก์ชันนี้จะถูกเรียกเมื่อ Client เรียกใช้ RPC method 'GetUser'
    def GetUser(self, request, context):
        # ดึง user_id จาก request ที่ส่งมา
        user_id = request.user_id
        
        # จำลองการดึงข้อมูลจาก Database (ในงานจริงควร query DB ที่นี่)
        # สร้างและคืนค่า UserResponse ตอบกลับไป
        return user_pb2.UserResponse(
            user_id=user_id,
            name=f"User {user_id}",
            email=f"user{user_id}@example.com"
        )

# ฟังก์ชันสำหรับเริ่มรัน gRPC Server
def serve():
    port = '50051'
    # สร้าง gRPC server โดยใช้ ThreadPoolExecutor เพื่อรองรับหลาย request พร้อมกัน (max 10 threads)
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    
    # ลงทะเบียน UserService ของเราเข้าไปใน server
    user_pb2_grpc.add_UserServiceServicer_to_server(UserService(), server)
    
    # กำหนดพอร์ตที่จะเปิดรับ connection (insecure port คือไม่มี SSL/TLS)
    server.add_insecure_port('[::]:' + port)
    
    print(f"gRPC Server started, listening on {port}")
    server.start()
    
    # รอจนกว่า server จะถูกสั่งหยุด
    server.wait_for_termination()

if __name__ == '__main__':
    logging.basicConfig()
    serve()
