from flask_wtf import FlaskForm
from wtforms import DateField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Optional

class ContactoForm(FlaskForm):
    nombre = StringField("Nombre", validators=[DataRequired(message="Escribe tu nombre")])
    correo =StringField(
        "correo",
        validators=[
            DataRequired(message="Escribe tu correo"),
            Email(message="Introduce un correo válido, por ejemplo ana@correo.com")
        ]
    )
    enviar = SubmitField("Enviar")

class TareaForm(FlaskForm):
    titulo = StringField("Titulo", validators=[DataRequired(message="Escribe el titulo de la tarea")])
    fecha_limite = DateField("Fecha limite (opcional)", validators=[Optional()])
    enviar = SubmitField("Enviar")