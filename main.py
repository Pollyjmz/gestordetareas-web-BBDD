from flask import Flask, render_template, request, redirect,url_for
from models import Tarea
import db


app = Flask(__name__)
@app.route('/')
def home() :
    todas_tareas = db.session.query(Tarea).all()
    print(todas_tareas)
    return render_template('index.html', todas_tareas = todas_tareas)


@app.route('/crear_tarea',methods=["POST"] )
def crear_tarea() :
    contenido = request.form['contenido_tarea']
    print(contenido)
    tarea = Tarea(contenido=contenido,hecha= False)
    db.session.add(tarea)
    db.session.commit()
    return redirect (url_for('home'))


@app.route('/eliminar-tarea/<id>')
def eliminar_tarea(id) :
    db.session.query(Tarea).filter_by(id=int(id)).delete()
    db.session.commit()
    return redirect (url_for('home'))

@app.route('/tarea-hecha/<id>')
def tarea_hecha(id) :
    tarea = db.session.query(Tarea).filter_by(id=int(id)).first()
    tarea.hecha = not (tarea.hecha)
    db.session.commit()
    return redirect (url_for('home'))


if __name__ == '__main__':
    db.Base.metadata.create_all(db.engine)  #modelo de datos
    app.run(debug=True)
