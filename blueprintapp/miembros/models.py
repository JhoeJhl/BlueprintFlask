from blueprintapp.app import db

class Miembro(db.Model):
    __tablename__ = "miembros"

    #nombre de los campos
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String, nullable = False)
    email = db.Column(db.String, nullable = False)

    def __repr__(self):
        return f"Nombre: {self.nombre} Correo Electronico: {self.email}"
    
