from flask import Flask

app = Flask(__name__)
app.config['SECRET_KEY'] = 'super-secret-key-for-my-lab'

from app import views
from app.login.views import login_blueprint

# 3. Реєструємо Blueprint
app.register_blueprint(login_blueprint, url_prefix='/login')