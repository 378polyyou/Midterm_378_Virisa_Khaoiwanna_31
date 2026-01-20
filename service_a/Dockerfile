# ใช้ Python 3.10 แบบ slim (ขนาดเล็ก)
FROM python:3.10-slim

# กำหนด working directory เป็น /app
WORKDIR /app

# Copy ไฟล์ requirements และติดตั้ง dependencies
COPY requirments.txt .
RUN pip install --no-cache-dir -r requirments.txt

# Copy source code ของ service_a ทั้งหมดไปที่ container
COPY service_a/ .

# คำสั่งสร้าง Python code จากไฟล์ .proto
# -I. : ให้หาไฟล์ proto ใน current folder
# --python_out=. : output ไฟล์ python ปกติ (message types)
# --grpc_python_out=. : output ไฟล์ python gRPC (client/server stub)
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. proto/user.proto

# รันโปรแกรมหลัก
CMD ["python", "main.py"]
