from flask_wtf import FlaskForm
<<<<<<< HEAD
from wtforms import DateField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Optional, Length
=======
from wtforms import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email
>>>>>>> c5960277dd00e6efeb10770bd2a3c733539781f5

class ContactoForm(FlaskForm):
    nombre = StringField("Nombre", validators=[DataRequired(message="Escribe tu nombre")])
    correo =StringField(
        "correo",
        validators=[
            DataRequired(message="Escribe tu correo"),
            Email(message="Introduce un correo válido, por ejemplo ana@correo.com")
        ]
    )
<<<<<<< HEAD
    enviar = SubmitField("Enviar")

class TareaForm(FlaskForm):
    titulo = StringField("Titulo", validators=[DataRequired(message="Escribe un titulo"), Length(min=3, message="El titulo debe tener entre 3 y 120 caracteres")])
    fecha_limite = DateField("Fecha limite (opcional)", validators=[Optional()])
=======
>>>>>>> c5960277dd00e6efeb10770bd2a3c733539781f5
    enviar = SubmitField("Enviar")