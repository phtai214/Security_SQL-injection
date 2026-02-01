# 🔒 Security Demo - Web Application Vulnerability Demonstration

<div align="center">

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Flask](https://img.shields.io/badge/Flask-3.1.0-green.svg)
![MySQL](https://img.shields.io/badge/MySQL-8.0+-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**A comprehensive web security demonstration project showcasing common vulnerabilities and their mitigations**

[English](#english) | [Tiếng Việt](#tiếng-việt)

</div>

---

## English

### 📋 Overview

This is an educational Flask web application designed to demonstrate common web security vulnerabilities including:
- **SQL Injection** attacks
- **Cross-Site Scripting (XSS)** attacks
- **Insecure password storage** (plaintext vs hashed)
- **Authentication bypass** techniques

The application features a **toggle security mode** that allows users to switch between vulnerable and secure implementations, making it an excellent learning tool for cybersecurity students and developers.

### ⚠️ Important Notice

**This project is for educational purposes only!** 

The vulnerable mode intentionally contains security flaws to demonstrate how attacks work. **Never use this code in production environments or on public-facing servers.**

### ✨ Features

- 🔐 **User Authentication System** - Registration and login functionality
- 💬 **Comment System** - Post and delete comments
- 🔄 **Toggle Security Mode** - Switch between vulnerable and secure code
- 🎯 **SQL Injection Demo** - Demonstrates SQL injection attacks and prevention
- 🛡️ **XSS Demo** - Shows how XSS attacks work and how to prevent them
- 🔑 **Password Security** - Compares plaintext vs hashed password storage
- 📊 **Visual Feedback** - Clear indicators showing which security mode is active

### 🛠️ Technology Stack

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML, CSS, JavaScript
- **Security**: SHA-256 hashing, Parameterized queries

### 📦 Prerequisites

Before running this project, ensure you have:

- Python 3.7 or higher
- MySQL Server 8.0 or higher
- pip (Python package manager)

### 🚀 Installation & Setup

#### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/security-demo.git
cd security-demo
```

#### Step 2: Install Python Dependencies

```bash
pip install flask mysql-connector-python
```

#### Step 3: Configure MySQL Database

1. Start your MySQL server
2. Create the database:

```sql
CREATE DATABASE security_demo;
```

3. Update database credentials in `Flask.py` (lines 14-16):

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",              # Change to your MySQL username
    password="your_password",  # Change to your MySQL password
    database="security_demo"
)
```

4. Also update credentials in `check_db.py` if you want to test the connection

#### Step 4: Test Database Connection (Optional)

```bash
python check_db.py
```

#### Step 5: Run the Application

```bash
python Flask.py
```

The application will:
- Automatically create necessary database tables
- Add a default admin account
- Start the server at `http://localhost:5000`

### 🌐 Accessing the Application

Open your web browser and navigate to:
```
http://localhost:5000
```

**Default Login Credentials:**
- Username: `admin`
- Password: `admin123`

### 🎯 How to Use

#### 1. Testing SQL Injection (Vulnerable Mode)

When `SECURITY_MODE = False`:

1. Go to the login page
2. Try these SQL injection payloads in the username field:
   - `admin' OR 1=1 --`
   - `' OR '1'='1`
   - `admin'--`

These will bypass authentication!

#### 2. Testing XSS Attacks (Vulnerable Mode)

1. Log in to the application
2. Go to the comments section
3. Post a comment with JavaScript code:
   ```html
   <script>alert('XSS Attack!');</script>
   <img src=x onerror="alert('XSS')">
   ```

#### 3. Switching to Secure Mode

1. Click on "Security Mode" in the navigation
2. Toggle the security mode to `True`
3. Try the same attacks - they should be blocked!

#### 4. Password Storage Comparison

- **Vulnerable Mode**: Passwords stored in plaintext (check database)
- **Secure Mode**: Passwords hashed with SHA-256

### 📁 Project Structure

```
security-demo/
│
├── Flask.py              # Main application file
├── check_db.py          # Database connection tester
├── README.md            # This file
│
└── templates/
    ├── index.html       # Home page
    ├── login.html       # Login page
    ├── register.html    # Registration page
    ├── comments.html    # Comments page
    └── security_mode.html # Security mode toggle page
```

### 🔒 Security Features Demonstrated

| Vulnerability | Vulnerable Mode | Secure Mode |
|--------------|----------------|-------------|
| SQL Injection | String concatenation in queries | Parameterized queries |
| XSS | No input sanitization | HTML escaping |
| Password Storage | Plaintext | SHA-256 hashing |
| Session Management | Basic | Secure session handling |

### 🐛 Known Issues

- This is a demonstration project, not production-ready code
- Security implementations are simplified for educational purposes
- SHA-256 alone is not recommended for production password hashing (use bcrypt or Argon2)

### 📚 Learning Resources

To learn more about web security:

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

### 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

### 👨‍💻 Author

Created for educational purposes as part of Information Security coursework.

---

## Tiếng Việt

### 📋 Tổng Quan

Đây là một ứng dụng web Flask giáo dục được thiết kế để minh họa các lỗ hổng bảo mật web phổ biến bao gồm:
- Tấn công **SQL Injection** (Chèn mã SQL)
- Tấn công **Cross-Site Scripting (XSS)** (Chèn mã độc JavaScript)
- **Lưu trữ mật khẩu không an toàn** (plaintext so với mã hóa)
- Kỹ thuật **vượt qua xác thực**

Ứng dụng có tính năng **chuyển đổi chế độ bảo mật** cho phép người dùng chuyển đổi giữa các triển khai có lỗ hổng và an toàn, làm cho nó trở thành một công cụ học tập tuyệt vời cho sinh viên an ninh mạng và lập trình viên.

### ⚠️ Thông Báo Quan Trọng

**Dự án này chỉ dành cho mục đích giáo dục!**

Chế độ có lỗ hổng cố tình chứa các lỗi bảo mật để minh họa cách các cuộc tấn công hoạt động. **Không bao giờ sử dụng mã này trong môi trường production hoặc trên các máy chủ công khai.**

### ✨ Tính Năng

- 🔐 **Hệ Thống Xác Thực Người Dùng** - Chức năng đăng ký và đăng nhập
- 💬 **Hệ Thống Bình Luận** - Đăng và xóa bình luận
- 🔄 **Chuyển Đổi Chế Độ Bảo Mật** - Chuyển đổi giữa mã có lỗ hổng và an toàn
- 🎯 **Demo SQL Injection** - Minh họa tấn công SQL injection và cách phòng chống
- 🛡️ **Demo XSS** - Hiển thị cách tấn công XSS hoạt động và cách ngăn chặn
- 🔑 **Bảo Mật Mật Khẩu** - So sánh lưu trữ mật khẩu plaintext vs mã hóa
- 📊 **Phản Hồi Trực Quan** - Chỉ báo rõ ràng chế độ bảo mật nào đang hoạt động

### 🛠️ Công Nghệ Sử Dụng

- **Backend**: Flask (Python)
- **Database**: MySQL
- **Frontend**: HTML, CSS, JavaScript
- **Security**: SHA-256 hashing, Parameterized queries

### 📦 Yêu Cầu Hệ Thống

Trước khi chạy dự án, đảm bảo bạn có:

- Python 3.7 trở lên
- MySQL Server 8.0 trở lên
- pip (trình quản lý gói Python)

### 🚀 Cài Đặt & Thiết Lập

#### Bước 1: Clone Repository

```bash
git clone https://github.com/yourusername/security-demo.git
cd security-demo
```

#### Bước 2: Cài Đặt Thư Viện Python

```bash
pip install flask mysql-connector-python
```

#### Bước 3: Cấu Hình MySQL Database

1. Khởi động MySQL server
2. Tạo database:

```sql
CREATE DATABASE security_demo;
```

3. Cập nhật thông tin đăng nhập database trong `Flask.py` (dòng 14-16):

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",              # Đổi thành username MySQL của bạn
    password="your_password",  # Đổi thành password MySQL của bạn
    database="security_demo"
)
```

4. Cũng cập nhật thông tin trong `check_db.py` nếu bạn muốn test kết nối

#### Bước 4: Kiểm Tra Kết Nối Database (Tùy Chọn)

```bash
python check_db.py
```

#### Bước 5: Chạy Ứng Dụng

```bash
python Flask.py
```

Ứng dụng sẽ:
- Tự động tạo các bảng database cần thiết
- Thêm tài khoản admin mặc định
- Khởi động server tại `http://localhost:5000`

### 🌐 Truy Cập Ứng Dụng

Mở trình duyệt web và truy cập:
```
http://localhost:5000
```

**Thông Tin Đăng Nhập Mặc Định:**
- Tên đăng nhập: `admin`
- Mật khẩu: `admin123`

### 🎯 Cách Sử Dụng

#### 1. Test SQL Injection (Chế Độ Có Lỗ Hổng)

Khi `SECURITY_MODE = False`:

1. Vào trang đăng nhập
2. Thử các payload SQL injection trong trường username:
   - `admin' OR 1=1 --`
   - `' OR '1'='1`
   - `admin'--`

Các payload này sẽ vượt qua xác thực!

#### 2. Test Tấn Công XSS (Chế Độ Có Lỗ Hổng)

1. Đăng nhập vào ứng dụng
2. Vào phần bình luận
3. Đăng bình luận với mã JavaScript:
   ```html
   <script>alert('XSS Attack!');</script>
   <img src=x onerror="alert('XSS')">
   ```

#### 3. Chuyển Sang Chế Độ An Toàn

1. Click vào "Security Mode" trong menu
2. Chuyển đổi security mode sang `True`
3. Thử lại các tấn công - chúng sẽ bị chặn!

#### 4. So Sánh Lưu Trữ Mật Khẩu

- **Chế Độ Có Lỗ Hổng**: Mật khẩu lưu dạng plaintext (kiểm tra trong database)
- **Chế Độ An Toàn**: Mật khẩu được mã hóa bằng SHA-256

### 📁 Cấu Trúc Dự Án

```
security-demo/
│
├── Flask.py              # File ứng dụng chính
├── check_db.py          # File kiểm tra kết nối database
├── README.md            # File này
│
└── templates/
    ├── index.html       # Trang chủ
    ├── login.html       # Trang đăng nhập
    ├── register.html    # Trang đăng ký
    ├── comments.html    # Trang bình luận
    └── security_mode.html # Trang chuyển đổi chế độ bảo mật
```

### 🔒 Tính Năng Bảo Mật Được Minh Họa

| Lỗ Hổng | Chế Độ Có Lỗ Hổng | Chế Độ An Toàn |
|---------|-------------------|----------------|
| SQL Injection | Nối chuỗi trong queries | Parameterized queries |
| XSS | Không sanitize input | HTML escaping |
| Lưu Mật Khẩu | Plaintext | SHA-256 hashing |
| Quản Lý Session | Cơ bản | Xử lý session an toàn |

### 🐛 Vấn Đề Đã Biết

- Đây là dự án demo, không phải mã production-ready
- Các triển khai bảo mật được đơn giản hóa cho mục đích giáo dục
- Chỉ dùng SHA-256 không được khuyến nghị cho production (nên dùng bcrypt hoặc Argon2)

### 📚 Tài Nguyên Học Tập

Để học thêm về bảo mật web:

- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [XSS Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)

### 🤝 Đóng Góp

Mọi đóng góp đều được chào đón! Vui lòng tạo Pull Request.

### 📄 Giấy Phép

Dự án này được cấp phép theo giấy phép MIT - xem file LICENSE để biết chi tiết.

### 👨‍💻 Tác Giả

Được tạo ra cho mục đích giáo dục như một phần của khóa học Bảo Mật Hệ Thống Thông Tin.

---

<div align="center">

**⭐ If you find this project helpful, please give it a star! ⭐**

**⭐ Nếu bạn thấy dự án này hữu ích, hãy cho một ngôi sao! ⭐**

Made with ❤️ for learning cybersecurity

</div>
