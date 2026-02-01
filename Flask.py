from flask import Flask, render_template, request, redirect, session, g
import mysql.connector
import hashlib

app = Flask(__name__)
app.secret_key = 'your_secret_key'
DATABASE = 'security_demo'
SECURITY_MODE = False   # False = Có Lỗ Hổng, True = Đã Phòng Chống

def get_db():
    if not hasattr(g, '_database'):
        g._database = mysql.connector.connect(
            host="localhost",  
            user="root",  
            password="Taidtry@204",  
            database="security_demo" 
        )
    return g._database

def init_db():
    with app.app_context():
        db = get_db()
        cursor = db.cursor()
        
        # Tạo bảng users nếu chưa tồn tại
        cursor.execute('''CREATE TABLE IF NOT EXISTS users (id INT AUTO_INCREMENT PRIMARY KEY, username VARCHAR(255), password VARCHAR(255))''')
        
        # Tạo bảng comments nếu chưa tồn tại
        try:
            cursor.execute('''CREATE TABLE IF NOT EXISTS comments (id INT AUTO_INCREMENT PRIMARY KEY, user_id INT, content TEXT, FOREIGN KEY (user_id) REFERENCES users(id))''')
        except Exception as e:
            print("Error creating comments table:", e)
            # Thử tạo bảng comments mà không có foreign key
            cursor.execute('''CREATE TABLE IF NOT EXISTS comments (id INT AUTO_INCREMENT PRIMARY KEY, user_id INT, content TEXT)''')
        
        # Thêm tài khoản mặc định nếu chưa có
        try:
            cursor.execute('SELECT COUNT(*) FROM users')
            result = cursor.fetchone()
            count = result[0] if result else 0
            
            if count == 0:
                cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)', ('admin', 'admin123'))
                print("Added default admin account")
        except Exception as e:
            print("Error adding default user:", e)
        
        db.commit()

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    return render_template('index.html', security_mode=SECURITY_MODE)

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        cursor = db.cursor()
        
        if SECURITY_MODE:
            password_hashed = hashlib.sha256(password.encode()).hexdigest()
        else:
            password_hashed = password  # Lưu plaintext (lỗi bảo mật)
        
        cursor.execute('INSERT INTO users (username, password) VALUES (%s, %s)', (username, password_hashed))
        db.commit()
        return redirect('/login')
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    global SECURITY_MODE
    error_message = None
    
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        db = get_db()
        cursor = db.cursor(buffered=True)
        
        if SECURITY_MODE:
            password_hashed = hashlib.sha256(password.encode()).hexdigest()
            cursor.execute('SELECT * FROM users WHERE username = %s AND password = %s', (username, password_hashed))
        else:
            # Sửa lại cú pháp SQL Injection cho MySQL
            try:
                # Cách đơn giản hơn để tạo câu truy vấn dễ bị tấn công
                query = f"SELECT * FROM users WHERE username = '{username}' OR 1=1 -- ' AND password = '{password}'"
                print("Executing query:", query)  # In ra câu truy vấn để debug
                cursor.execute(query)
            except Exception as e:
                print("SQL Error:", e)
                error_message = "Lỗi SQL: " + str(e)
        
        user = cursor.fetchone()
        if user:
            session['user_id'] = user[0]
            # Thêm thông tin đăng nhập thành công vào session
            session['login_success'] = True
            session['secure_login'] = SECURITY_MODE
            return redirect('/comments')
        else:
            print("No user found")
            error_message = "Đăng nhập không thành công. Vui lòng kiểm tra lại thông tin."
    
    return render_template('login.html', error=error_message)

@app.route('/comments', methods=['GET', 'POST'])
def comments():
    if 'user_id' not in session:
        return redirect('/login')
    
    error_message = None
    db = get_db()
    cursor = db.cursor()
    
    # Lấy tên người dùng hiện tại
    cursor.execute('SELECT username FROM users WHERE id = %s', (session['user_id'],))
    username_result = cursor.fetchone()
    username = username_result[0] if username_result else "User"

    # Gửi bình luận mới
    if request.method == 'POST':
        content = request.form['content']
        user_id = session['user_id']
        
        # Lưu nội dung gốc vào cơ sở dữ liệu, không escape trong chế độ lỗ hổng
        # Việc escape sẽ được xử lý khi hiển thị
        try:
            cursor.execute('INSERT INTO comments (user_id, content) VALUES (%s, %s)', (user_id, content))
            db.commit()
        except Exception as e:
            print("Error adding comment:", e)
            error_message = "Không thể thêm bình luận: " + str(e)

    # Lấy tất cả bình luận từ cơ sở dữ liệu
    comments_data = []
    try:
        cursor.execute('SELECT comments.id, users.username, comments.content, comments.user_id FROM comments JOIN users ON comments.user_id = users.id ORDER BY comments.id DESC')
        comments_data = cursor.fetchall()
    except Exception as e:
        print("Error fetching comments:", e)
        error_message = "Không thể tải bình luận: " + str(e)

    # Lấy thông tin đăng nhập thành công từ session
    login_success = session.pop('login_success', False)
    secure_login = session.pop('secure_login', False)

    return render_template('comments.html', comments=comments_data, error=error_message, security_mode=SECURITY_MODE, current_user_id=session['user_id'], username=username, login_success=login_success, secure_login=secure_login)

@app.route('/delete_comment/<int:comment_id>', methods=['POST'])
def delete_comment(comment_id):
    if 'user_id' not in session:
        return redirect('/login')
    
    db = get_db()
    cursor = db.cursor()
    
    # Kiểm tra xem người dùng có quyền xóa bình luận không
    cursor.execute('SELECT user_id FROM comments WHERE id = %s', (comment_id,))
    result = cursor.fetchone()
    
    if result and (result[0] == session['user_id'] or session['user_id'] == 1):  # Người dùng là chủ bình luận hoặc admin (id=1)
        try:
            cursor.execute('DELETE FROM comments WHERE id = %s', (comment_id,))
            db.commit()
        except Exception as e:
            print("Error deleting comment:", e)
    
    return redirect('/comments')

@app.route('/security_mode')
def security_mode():
    return render_template('security_mode.html', security_mode=SECURITY_MODE)

@app.route('/toggle_security')
def toggle_security():
    global SECURITY_MODE
    SECURITY_MODE = not SECURITY_MODE
    return redirect('/')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect('/login')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
