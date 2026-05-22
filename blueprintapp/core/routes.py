from flask import request, render_template, redirect, url_for, Blueprint
# conexión a la base de datos
from blueprintapp.app import db

# modelos con los que interactura el modulo
bp_core = Blueprint('bp_core',__name__,template_folder='templates')

# asociamos la ruta "/" a la función index
@bp_core.route("/")
def index():
    return render_template('core/index.html')

