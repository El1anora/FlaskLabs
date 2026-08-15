from flask import redirect, render_template, request, session, url_for
from app import app

@app.route('/')
def main():
    return render_template("home.html")
@app.route('/resume')
def resume():
    return render_template("resume.html")
@app.route('/contact')
def contact():
    return render_template("contact.html")

@app.route('/theme/<string:color_scheme>')
def change_theme(color_scheme):
    if color_scheme in ['light', 'dark']:
        session['theme'] = color_scheme
    # Отримуємо попередню сторінку (request.referrer). 
    # Якщо її з якоїсь причини немає, направляємо на головну 
    previous_page = request.referrer or url_for('main')
    return redirect(previous_page)