from flask_wtf import FlaskForm
from wtforms import DateField, StringField, SubmitField
from wtforms.validators import DataRequired, Email, Optional, Length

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
    titulo = StringField("Titulo", validators=[DataRequired(message="Escribe un titulo"), Length(min=3, message="El titulo debe tener entre 3 y 120 caracteres")])
    fecha_limite = DateField("Fecha limite (opcional)", validators=[Optional()])
    enviar = SubmitField("Enviar")