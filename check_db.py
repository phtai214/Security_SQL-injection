import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Taidtry@204",  # Đổi thành mật khẩu thật của bạn
    database="security_demo"
)

print("✅ Kết nối MySQL thành công!")
db.close()
