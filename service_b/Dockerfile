# ใช้ Base Image เดียวกัน
FROM python:3.10-slim

WORKDIR /app

COPY requirments.txt .
RUN pip install --no-cache-dir -r requirments.txt

# Copy source code ของ service_b
COPY service_b/ .

# สร้าง Python code จากไฟล์ .proto (ต้องทำเหมือนกันทั้ง Client และ Server)
RUN python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. proto/user.proto

CMD ["python", "main.py"]
