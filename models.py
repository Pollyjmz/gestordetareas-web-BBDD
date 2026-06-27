from sqlalchemy import Column, Integer, String, Boolean
import db

''' Creamos una clase llamada Tarea 
Esta clase va a ser nuestro modelo de datos de la tarea
(el cual nos servirá luego para la base de datos) Esta clase va a almacenar toda la
información referente a una tarea '''

class Tarea(db.Base):
    __tablename__ = "tarea"
    id = Column(Integer, primary_key=True) # Identificador único de cada tarea
    contenido = Column(String(200), nullable=False) # Contenido de la tarea
    hecha = Column(Boolean) # Booleano indica si una tarea ha sido hecha o no

    def __init__(self, contenido, hecha):
      self.contenido = contenido
      self.hecha = hecha
# Recordemos que el id no es necesario crearlo manualmente, lo añade la base de datos automaticamente

    def __repr__(self):
        return f"Tarea {self.id}: {self.contenido} ({self.hecha})"

    def __str__(self):
        return f"Tarea {self.id}: {self.contenido} ({self.hecha})"