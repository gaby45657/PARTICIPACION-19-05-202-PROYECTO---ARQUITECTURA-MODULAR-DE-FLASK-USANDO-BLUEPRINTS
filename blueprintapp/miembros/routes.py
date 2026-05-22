# routes.py
# este archivo se encarga de definir las rutas del modulo,
# es decir, las URL a las que se puede acceder y la logica que 
# se ejecuta cuando se accede a ellas. Ademas, se encarga de renderizar las plantillas HTML correspondientes a cada ruta.

# Librerias a usar en el modulo
from flask import request,render_template,redirect,url_for,Blueprint

# Referencia a la base de datos
from blueprintapp.app import db
# Modelos con los que interactura el modulo
from blueprintapp.miembros.models import Miembro

bp_miembro = Blueprint('bp_miembro',__name__,template_folder='templates')

# LISTAR MIEMBROS
@bp_miembro.route("/")
def index():
    miembros = Miembro.query.all()
    return render_template('miembro/index.html',miembros=miembros)
# CREAR MIEMBRO
@bp_miembro.route("/create",methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('miembro/create.html')
    elif request.method == 'POST':
        nombre = request.form.get('nombre')
        email = request.form.get('email')
        # Crear un objeto miembro
        miembro = Miembro(nombre=nombre,email=email)
        # Insertar en la bd a traves del ORM
        db.session.add(miembro)
        db.session.commit()
        # Redireccion al listado de miembros
        return redirect(url_for('bp_miembro.index'))

# ACTUALIZAR MIEMBRO
@bp_miembro.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    # Buscar miembro por ID
    miembro = Miembro.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('miembro/update.html', miembro=miembro)
    elif request.method == 'POST':
        miembro.nombre = request.form.get('nombre')
        miembro.email = request.form.get('email')
        # Guardar cambios
        db.session.commit()
        return redirect(url_for('bp_miembro.index'))

# ELIMINAR MIEMBRO
@bp_miembro.route("/delete/<int:id>")
def delete(id):
    # Buscar miembro por id
    miembro = Miembro.query.get_or_404(id)
    # Eliminar registro
    db.session.delete(miembro)
    db.session.commit()
    # Redireccionar
    return redirect( url_for('bp_miembro.index'))

      
        


