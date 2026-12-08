# ============================================
# app.py  —  CLAUDE
# Fisierul principal: porneste aplicatia si leaga adresele de functii.
# Ruleaza:  python app.py   apoi deschide http://127.0.0.1:5000
#
#   baza_de_date.py ........ ANA     (conectare + tabelul filme)
#   adaugare.py ............ ANA     (pagina /adauga)
#   lista_si_evaluare.py ... GABI    (paginile / si /film/<id>)
#   vazute.py .............. GABI    (pagina /vazute + sortare)
#   pagini.py .............. CLAUDE  (HTML + CSS)
#   app.py ................. CLAUDE  (acest fisier)
# ============================================
from flask import Flask, redirect, request
from jinja2 import DictLoader

from baza_de_date import conectare, creeaza_tabel     # Ana
from adaugare import adauga                           # Ana
from lista_si_evaluare import index, film             # Gabi
from vazute import vazute                             # Gabi
import pagini                                         # Claude

app = Flask(__name__)

# Paginile HTML sunt in pagini.py, nu in folderul "templates"
app.jinja_loader = DictLoader({
    "baza.html": pagini.BAZA,
    "index.html": pagini.INDEX,
    "adauga.html": pagini.ADAUGA,
    "film.html": pagini.FILM,
    "vazute.html": pagini.VAZUTE,
    "eroare.html": pagini.EROARE,
})


# Stergere film (nu e pagina, doar o actiune)
def sterge(id):
    con = conectare()
    con.execute("DELETE FROM filme WHERE id = ?", (id,))
    con.commit()
    con.close()
    return redirect(request.referrer or "/")


# Legam fiecare adresa de functia ei
app.add_url_rule("/", view_func=index)
app.add_url_rule("/adauga", view_func=adauga, methods=["GET", "POST"])
app.add_url_rule("/film/<int:id>", view_func=film, methods=["GET", "POST"])
app.add_url_rule("/vazute", view_func=vazute)
app.add_url_rule("/sterge/<int:id>", view_func=sterge, methods=["POST"])

creeaza_tabel()   # la pornire ne asiguram ca exista tabelul

if __name__ == "__main__":
    app.run(debug=True)
