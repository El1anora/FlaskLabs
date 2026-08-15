from flask import Blueprint, render_template, request, flash, redirect, session, url_for, make_response
login_blueprint = Blueprint('login', __name__, template_folder='templates')

@login_blueprint.route('/profile', methods=['POST', 'GET'])
def profile():
    # Отримуємо ім'я користувача із сесії
    username = session.get('username')
#  перевірка на входження в сесію
    if 'username' not in session:
        flash("Будь ласка, увійдіть до системи.", "error")
        return redirect(url_for('login.login'))
    if request.method == 'POST':
        action = request.form.get('action') # Дізнаємося, яка форма відправлена
        
        # Створюємо базову відповідь - просто редирект на цю ж сторінку профілю
        response = make_response(redirect(url_for('login.profile')))

        # Дія: Додавання кукі
        if action == 'add':
            key = request.form.get('cookie_key')
            value = request.form.get('cookie_value')
            max_age = request.form.get('cookie_age') # Термін дії в секундах
            
            # Якщо час вказано, конвертуємо в число, інакше ставимо None
            max_age = int(max_age) if max_age else None 
            
            response.set_cookie(key, value, max_age=max_age)
            flash(f"Кукі '{key}' успішно додано!", "success")

        # Дія: Видалення одного кукі за ключем
        elif action == 'delete_one':
            if 'delete_key' not in request.form and not request.form.get('delete_key'):
                flash("Будь ласка, введіть ключ кукі для видалення.", "error")
            elif 'delete_key' in request.form:
                key = request.form.get('delete_key')
                response.delete_cookie(key)
                flash(f"Кукі '{key}' видалено!", "info")

        # Дія: Видалення всіх кукі
        elif action == 'delete_all':
            # request.cookies містить словник всіх поточних кукі
            for key in request.cookies:
                response.delete_cookie(key)
            flash("Всі кукі успішно видалено!", "warning")

        # Відправляємо сформовану відповідь у браузер
        return response

    # 3. Обробка GET-запиту (просто відображення сторінки)
    current_cookies = request.cookies
    
    return render_template('login/profile.html', 
                           username=session['username'], 
                           cookies=current_cookies)

@login_blueprint.route('/login', methods=['GET', 'POST'])
def login():
    # якщо користувач ввійшов по пост то даємо йому форму реєстрації
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username == 'admin' and password == '1234':
            session['username'] = username
            flash("успішно", "success")
            return redirect(url_for('login.profile'))
        else:
            flash("Неа, попробуй ще раз", "error")
            return render_template("login/login.html")
    return render_template("login/login.html")

@login_blueprint.route('/logout', methods=['POST', 'GET'])
def logout():
    session.pop('username', None)
    flash("Ви вийшли з системи.", "success")
    return redirect(url_for('login.login'))

@login_blueprint.route('/theme/<color>')
def change_theme(color):
    if color in ['light', 'dark']:
        session['theme'] = color
        flash(f"Тема змінена на {color}.", "success")

    previous_page = request.referrer or url_for('main')
    return redirect(previous_page)