from flask import Blueprint,render_template
from flask_jwt_extended import JWTManager, get_jwt_identity, jwt_required
from ..models.user_model import User
from ..units.decorators import  admin_required


home_bp = Blueprint('home', __name__)

@home_bp.route('/')
@admin_required
def index():
    return "Home. go to /auth/login"

@home_bp.route('/dashboard')
@jwt_required()
def dashboard():
    user_id = get_jwt_identity()
    user = User.query.get(int(user_id))
    return render_template("dashboard.html", user=user)


@home_bp.route("/admin")
@admin_required
def admin_page():
    return render_template("admin.html")