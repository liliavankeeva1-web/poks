from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os
from datetime import datetime
import urllib.parse

BOOKINGS_FILE = 'bookings.json'
PASSWORD = '7777'

def get_bookings():
    if not os.path.exists(BOOKINGS_FILE):
        return []
    with open(BOOKINGS_FILE, 'r', encoding='utf-8') as f:
        return json.load(f)

def save_bookings(bookings):
    with open(BOOKINGS_FILE, 'w', encoding='utf-8') as f:
        json.dump(bookings, f, ensure_ascii=False, indent=4)

class MyServer(BaseHTTPRequestHandler):
    
    def send(self, text):
        self.send_response(200)
        self.send_header('Content-type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(text.encode())
    
    def redirect(self, url):
        self.send_response(302)
        self.send_header('Location', url)
        self.end_headers()
    
    def do_GET(self):
        if self.path == '/':
            self.send('''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Автосервис</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 0;
            min-height: 100vh;
        }
        .header {
            background: white;
            padding: 15px 40px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .header a {
            color: #333;
            text-decoration: none;
            margin-right: 20px;
            font-size: 18px;
        }
        .container {
            max-width: 1200px;
            margin: 50px auto;
            padding: 0 20px;
        }
        .hero {
            background: white;
            border-radius: 20px;
            padding: 50px;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .hero h1 {
            font-size: 48px;
            color: #333;
            margin-bottom: 20px;
        }
        .hero p {
            font-size: 20px;
            color: #666;
            margin-bottom: 30px;
        }
        .btn {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px 40px;
            border-radius: 50px;
            text-decoration: none;
            font-size: 18px;
            display: inline-block;
        }
        .services {
            background: white;
            border-radius: 20px;
            padding: 40px;
            margin-top: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .services h2 {
            text-align: center;
            margin-bottom: 30px;
            color: #333;
        }
        .grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 20px;
        }
        .card {
            background: #f8f9fa;
            padding: 20px;
            border-radius: 15px;
            text-align: center;
        }
        .card h3 {
            color: #667eea;
            margin-bottom: 10px;
        }
        .footer {
            text-align: center;
            color: white;
            margin-top: 50px;
        }
    </style>
</head>
<body>
    <div class="header">
        <a href="/">Главная</a>
        <a href="/booking">Записаться</a>
        <a href="/admin">Админка</a>
    </div>
    <div class="container">
        <div class="hero">
            <h1>Автосервис "Мастер+"</h1>
            <p>Профессиональный ремонт и обслуживание автомобилей</p>
            <a href="/booking" class="btn">Записаться онлайн</a>
        </div>
        <div class="services">
            <h2>Наши услуги</h2>
            <div class="grid">
                <div class="card"><h3>Диагностика</h3><p>Компьютерная диагностика</p></div>
                <div class="card"><h3>Замена масла</h3><p>Масло и фильтры</p></div>
                <div class="card"><h3>Ремонт ходовой</h3><p>Подвеска и тормоза</p></div>
                <div class="card"><h3>Шиномонтаж</h3><p>Сезонная смена резины</p></div>
            </div>
        </div>
        <div class="footer">
            <p>Работаем 24/7</p>
        </div>
    </div>
</body>
</html>
''')
        
        elif self.path == '/booking':
            self.send('''
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>Запись</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            margin: 0;
            padding: 0;
        }
        .header {
            background: white;
            padding: 15px 40px;
        }
        .header a {
            color: #333;
            text-decoration: none;
            margin-right: 20px;
        }
        .container {
            max-width: 500px;
            margin: 50px auto;
            padding: 0 20px;
        }
        .form-box {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        }
        .form-box h1 {
            text-align: center;
            margin-bottom: 30px;
            color: #333;
        }
        input, select {
            width: 100%;
            padding: 12px;
            margin-bottom: 20px;
            border: 2px solid #e0e0e0;
            border-radius: 10px;
            font-size: 16px;
        }
        button {
            width: 100%;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 15px;
            border: none;
            border-radius: 10px;
            font-size: 18px;
            cursor: pointer;
        }
        .back {
            display: block;
            text-align: center;
            margin-top: 20px;
            color: white;
        }
    </style>
</head>
<body>
    <div class="header">
        <a href="/">Главная</a>
        <a href="/booking">Записаться</a>
        <a href="/admin">Админка</a>
    </div>
    <div class="container">
        <div class="form-box">
            <h1>Запись на ремонт</h1>
            <form method="POST" action="/create">
                <input type="text" name="name" placeholder="Ваше имя" required>
                <input type="text" name="phone" placeholder="Телефон" required>
                <input type="text" name="car" placeholder="Автомобиль" required>
                <select name="service" required>
                    <option value="">Выберите услугу</option>
                    <option>Диагностика</option>
                    <option>Замена масла</option>
                    <option>Ремонт ходовой</option>
                    <option>Шиномонтаж</option>
                </select>
                <input type="date" name="date" required>
                <input type="time" name="time" required>
                <button type="submit">Записаться</button>
            </form>
        </div>
        <a href="/" class="back">← На главную</a>
    </div>
</body>
</html>
''')
        
        elif self.path == '/admin':
            cookie = self.headers.get('Cookie', '')
            if 'admin=yes' in cookie:
                bookings = get_bookings()
                html = '<!DOCTYPE html><html><head><meta charset="UTF-8"><title>Админка</title><style>body{font-family:Arial;padding:20px;}table{border-collapse:collapse;width:100%;}th,td{border:1px solid #ddd;padding:10px;}th{background:#667eea;color:white;}</style></head><body><h1>Заявки</h1><a href="/logout">Выйти</a><br><br>'
                if len(bookings) == 0:
                    html += '<p>Нет заявок</p>'
                else:
                    html += '<table><tr><th>ID</th><th>Имя</th><th>Телефон</th><th>Авто</th><th>Услуга</th><th>Дата</th><th>Время</th><th>Создано</th></tr>'
                    for b in bookings:
                        html += f'<tr><td>{b["id"]}</td><td>{b["name"]}</td><td>{b["phone"]}</td><td>{b["car"]}</td><td>{b["service"]}</td><td>{b["date"]}</td><td>{b["time"]}</td><td>{b["created_at"]}</td></tr>'
                    html += '</table>'
                html += '</body></html>'
                self.send(html)
            else:
                self.send('''
<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>Вход</title><style>
body{font-family:Arial;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);margin:0;padding:0;min-height:100vh;display:flex;align-items:center;justify-content:center;}
.login{background:white;padding:50px;border-radius:20px;text-align:center;}
input{padding:10px;margin:10px;width:200px;}
button{padding:10px 30px;background:#667eea;color:white;border:none;border-radius:5px;cursor:pointer;}
</style></head>
<body>
<div class="login">
<h1>Вход администратора</h1>
<form method="POST" action="/login">
<input type="password" name="password" placeholder="Пароль">
<button type="submit">Войти</button>
</form>
</div>
</body>
</html>
''')
        
        elif self.path == '/logout':
            self.redirect('/')
            self.send_header('Set-Cookie', 'admin=no; Max-Age=0')
        
        else:
            self.send('404 Not Found')
    
    def do_POST(self):
        length = int(self.headers['Content-Length'])
        data = urllib.parse.parse_qs(self.rfile.read(length).decode())
        
        if self.path == '/create':
            bookings = get_bookings()
            new = {
                'id': len(bookings) + 1,
                'name': data['name'][0],
                'phone': data['phone'][0],
                'car': data['car'][0],
                'service': data['service'][0],
                'date': data['date'][0],
                'time': data['time'][0],
                'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            bookings.append(new)
            save_bookings(bookings)
            
            self.send(f'''
<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>Успех</title><style>
body{{font-family:Arial;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);margin:0;padding:0;min-height:100vh;display:flex;align-items:center;justify-content:center;}}
.card{{background:white;padding:50px;border-radius:20px;text-align:center;}}
.btn{{display:inline-block;margin-top:20px;padding:10px 30px;background:#667eea;color:white;text-decoration:none;border-radius:5px;}}
</style></head>
<body>
<div class="card">
<h1 style="color:green;">✅ Записано!</h1>
<p>Спасибо, {data['name'][0]}! Заявка №{new['id']}</p>
<p>Мы перезвоним вам по номеру {data['phone'][0]}</p>
<a href="/" class="btn">На главную</a>
</div>
</body>
</html>
''')
        
        elif self.path == '/login':
            if data['password'][0] == PASSWORD:
                self.send_response(302)
                self.send_header('Location', '/admin')
                self.send_header('Set-Cookie', 'admin=yes; Path=/')
                self.end_headers()
            else:
                self.send('''
<!DOCTYPE html>
<html>
<head><meta charset="UTF-8"><title>Ошибка</title></head>
<body style="font-family:Arial;text-align:center;margin-top:100px;">
<h1 style="color:red;">❌ Неверный пароль!</h1>
<a href="/admin">Попробовать снова</a>
</body>
</html>
''')

if __name__ == '__main__':
    port = 5000
    server = HTTPServer(('localhost', port), MyServer)
    print('='*50)
    print('✅ СЕРВЕР РАБОТАЕТ')
    print(f'🌐 http://localhost:{port}')
    print(f'🔑 Пароль: {PASSWORD}')
    print('='*50)
    server.serve_forever()