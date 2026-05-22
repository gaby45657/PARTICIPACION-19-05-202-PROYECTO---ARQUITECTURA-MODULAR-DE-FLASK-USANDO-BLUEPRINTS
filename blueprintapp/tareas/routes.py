# routes.py
# este archivo se encarga de definir las rutas del modulo,
# es decir, las URL a las que se puede acceder y la logica que 
# se ejecuta cuando se accede a ellas. Ademas, se encarga de renderizar las plantillas HTML correspondientes a cada ruta.

# Librerias a usar en el modulo
from flask import request,render_template,redirect,url_for,Blueprint

# Referencia a la base de datos
from blueprintapp import miembros
from blueprintapp.app import db
# Modelos con los que interactura el modulo
from blueprintapp.miembros.models import Miembro
from blueprintapp.tareas.models import Tarea

bp_tarea = Blueprint('bp_tarea',__name__,template_folder='templates')

# LISTAR TAREAS
@bp_tarea.route("/")
def index():
    tareas = Tarea.query.all()
    return render_template('tareas/index.html',tareas=tareas)

# CREAR TAREA
@bp_tarea.route("/create",methods=['GET','POST'])
def create():
    if request.method == 'GET':
        return render_template('tareas/create.html')
    elif request.method == 'POST':
        descripcion = request.form.get('descripcion')
        completado = True if 'completado' in request.form.keys() else False
        # Crear un objeto tarea
        tarea = Tarea(descripcion=descripcion,completado=completado)
        # Insertar en la bd a traves del ORM
        db.session.add(tarea)
        db.session.commit()
        # Redireccion al listado de tareas
        return redirect(url_for('bp_tarea.index'))

# ACTUALIZAR TAREA
@bp_tarea.route("/update/<int:id>", methods=['GET', 'POST'])
def update(id):
    # Buscar tarea por ID
    tarea = Tarea.query.get_or_404(id)
    if request.method == 'GET':
        return render_template('tareas/update.html', tarea=tarea)
    elif request.method == 'POST':
        tarea.descripcion = request.form.get('descripcion')
        tarea.completado = True if 'completado' in request.form.keys() else False   
        # Guardar cambios
        db.session.commit()
        return redirect(url_for('bp_tarea.index'))

# ELIMINAR TAREA
@bp_tarea.route("/delete/<int:id>")
def delete(id):
    # Buscar tarea por id
    tarea = Tarea.query.get_or_404(id)
    # Eliminar registro
    db.session.delete(tarea)
    db.session.commit()
    # Redireccionar
    return redirect( url_for('bp_tarea.index'))

      
        


