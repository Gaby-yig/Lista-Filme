# ============================================
# lista_si_evaluare.py  —  GABI
# Pagina principala (filmele de vazut) si pagina unui film (nota + recenzie)
# Adrese: /   si   /film/<id>
# ============================================
from flask import render_template, request, redirect
from baza_de_date import conectare


# Lista filmelor pe care inca nu le-am vazut
def index():
    con = conectare()
    filme = con.execute(
        "SELECT * FROM filme WHERE vazut = 0 ORDER BY data_adaugare DESC"
    ).fetchall()
    con.close()
    return render_template("index.html", filme=filme)


# Detaliile unui film + formular de evaluare
def film(id):
    con = conectare()
    f = con.execute("SELECT * FROM filme WHERE id = ?", (id,)).fetchone()

    if f is None:
        con.close()
        return render_template("eroare.html", mesaj="Filmul nu exista."), 404

    eroare = None
    if request.method == "POST":
        nota = request.form.get("nota", "")
        recenzie = request.form.get("recenzie", "").strip()

        # Validare
        if nota not in ["1", "2", "3", "4", "5"]:
            eroare = "Alege o nota de la 1 la 5."
        elif len(recenzie) > 300:
            eroare = "Recenzia poate avea maxim 300 de caractere."
        else:
            con.execute(
                "UPDATE filme SET vazut = 1, nota = ?, recenzie = ? WHERE id = ?",
                (int(nota), recenzie, id))
            con.commit()
            con.close()
            return redirect("/vazute")

    con.close()
    return render_template("film.html", film=f, eroare=eroare)
