import os
from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, url_for
from flask_bootstrap import Bootstrap5
from flask_mail import Mail, Message
<<<<<<< HEAD
from flask_wtf.csrf import CSRFProtect

from models import Tarea, Usuario, db
from forms import ContactoForm, TareaForm
=======
from flask_sqlalchemy import SQLAlchemy

from forms import ContactoForm
>>>>>>> c5960277dd00e6efeb10770bd2a3c733539781f5

load_dotenv()

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY")
<<<<<<< HEAD
app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get ("DATABASE_URL", "sqlite:///site.db")
=======
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///site.db"
>>>>>>> c5960277dd00e6efeb10770bd2a3c733539781f5
app.config["MAIL_SERVER"] = "smtp.example.com"
app.config["MAIL_PORT"] = 587
app.config["MAIL_DEFAULT_SENDER"] = "proyecto@ejemplo.com"
app.config["MAIL_SUPPRESS_SEND"] = True

bootstrap = Bootstrap5(app)
<<<<<<< HEAD
csrf = CSRFProtect(app)
db.init_app(app)
mail = Mail(app)

=======
db = SQLAlchemy(app)
mail = Mail(app)

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False)
    correo = db.Column(db.String(120), unique=True, nullable=False)

    def __repr__(self):
        return f"Usuario('{self.nombre}', '{self.correo}')"
>>>>>>> c5960277dd00e6efeb10770bd2a3c733539781f5
 
with app.app_context():
    db.create_all()

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/about")
def about():
    return render_template("about.html", proyecto="Mi primera app con flask")

@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    form = ContactoForm()
    if form.validate_on_submit():
        existence = Usuario.query.filter_by(correo=form.correo.data).first()
        if existence:
            flash("El correo ya esta en la base de datos", "danger")
        else:
            usuario = Usuario(nombre=form.nombre.data, correo=form.correo.data)
            db.session.add(usuario)
            db.session.commit()
            mensaje = Message(
                subject="Confirmacion de registro",
                recipients=[usuario.correo], 
                body=f"Hola {usuario.nombre}, Tu registro se guardo correctamente."
                )
            mail.send(mensaje)
            print(f"Correo de prueba para:", usuario.correo)
            flash(f'Registro guardado con exito, {usuario.nombre}', category="success")
            return redirect(url_for("contacto"))
    return render_template("contacto.html", form=form)

@app.route("/usuarios")
def usuarios():
    lista=Usuario.query.order_by(Usuario.id).all()
    return render_template("usuarios.html", usuarios=lista)

<<<<<<< HEAD
@app.route("/tareas/nueva", methods=["GET", "POST"])
def nueva_tarea():
    form = TareaForm()
    if form.validate_on_submit():
        tarea = Tarea(titulo=form.titulo.data, fecha_limite=form.fecha_limite.data)
        db.session.add(tarea)
        db.session.commit()
        flash(f'Tarea "{tarea.titulo}" guardada.', "success")
        return redirect(url_for("lista_tareas"))
    return render_template("nueva_tarea.html", form=form)

@app.route("/tareas")
def lista_tareas():
    lista = Tarea.query.order_by(Tarea.id).all()
    return render_template("lista_tareas.html", tareas=lista)

@app.route("/tareas/<int:id>")
def detalle_tarea(id):
    tarea = db.get_or_404(Tarea, id)
    return render_template("detalle_tarea.html", tarea=tarea)

@app.route("/tareas/<int:id>/editar", methods=["GET", "POST"])
def editar_tarea(id):
    tarea = db.get_or_404(Tarea, id)
    form = TareaForm(obj=tarea)
    if form.validate_on_submit():
        tarea.titulo = form.titulo.data
        tarea.fecha_limite = form.fecha_limite.data
        db.session.commit()
        flash(f"Cambios guardados.", "success")
        return redirect(url_for("lista_tareas"))
    return render_template("editar_tarea.html", form=form, tarea=tarea)

@app.route("/tareas/<int:id>/eliminar", methods=["POST"])
def eliminar_tarea(id):
    tarea = db.get_or_404(Tarea, id)
    db.session.delete(tarea)
    db.session.commit()
    flash(f'Tarea eliminada.', "success")
    return redirect(url_for("lista_tareas"))

@app.route("/tareas/<int:id>/completar", methods=["POST"])
def completar_tarea(id):
    """Marca una tarea como completada, siempre que ya tenga una fecha limite."""
    tarea = db.get_or_404(Tarea, id)
    if tarea.fecha_limite is None:
        flash("Necesita una fecha limite.", "warning")
        return redirect(url_for("detalle_tarea", id=id))
    tarea.completada = True
    db.session.commit()
    flash("¡Tarea completada!", "success")
    return redirect(url_for("lista_tareas"))

@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404

=======
>>>>>>> c5960277dd00e6efeb10770bd2a3c733539781f5
if __name__ == "__main__":
    app.run(debug=True)
