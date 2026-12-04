from flask import Flask, request, redirect, render_template_string
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)
usuaris = MongoClient("mongodb://localhost:27017")["admin_usuaris"]["usuaris"]

HTML = """
<h1>Usuaris</h1>
<form method="post" action="/guardar">
  <input type="hidden" name="id" value="{{ edit._id if edit else '' }}">
  <input name="nom" placeholder="Nom" value="{{ edit.nom if edit else '' }}" required>
  <input name="mail" type="email" placeholder="Mail" value="{{ edit.mail if edit else '' }}" required>
  <input name="data_naixement" type="date" value="{{ edit.data_naixement if edit else '' }}" required>
  <button>{{ 'Actualitzar' if edit else 'Afegir' }}</button>
</form>
<table border="1" cellpadding="5">
  <tr><th>Nom</th><th>Mail</th><th>Naixement</th><th></th></tr>
  {% for u in llista %}
  <tr>
    <td>{{ u.nom }}</td><td>{{ u.mail }}</td><td>{{ u.data_naixement }}</td>
    <td><a href="/?edit={{ u._id }}">Editar</a> | <a href="/esborrar/{{ u._id }}">Esborrar</a></td>
  </tr>
  {% endfor %}
</table>
"""

@app.route("/")
def index():
    edit_id = request.args.get("edit")
    edit = usuaris.find_one({"_id": ObjectId(edit_id)}) if edit_id else None
    return render_template_string(HTML, llista=usuaris.find(), edit=edit)

@app.route("/guardar", methods=["POST"])
def guardar():
    dades = {k: request.form[k] for k in ("nom", "mail", "data_naixement")}
    if request.form["id"]:
        usuaris.update_one({"_id": ObjectId(request.form["id"])}, {"$set": dades})
    else:
        usuaris.insert_one(dades)
    return redirect("/")

@app.route("/esborrar/<id>")
def esborrar(id):
    usuaris.delete_one({"_id": ObjectId(id)})
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
