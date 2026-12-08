# ============================================
# vazute.py  —  GABI
# Pagina cu filmele vazute, sortate dupa nota sau dupa data
# Adresa: /vazute?sortare=nota  sau  /vazute?sortare=data
# ============================================
from flask import render_template, request
from baza_de_date import conectare


def vazute():
    sortare = request.args.get("sortare", "data")

    if sortare == "nota":
        ordine = "nota DESC"
    else:
        ordine = "data_adaugare DESC"

    con = conectare()
    filme = con.execute(
        "SELECT * FROM filme WHERE vazut = 1 ORDER BY " + ordine
    ).fetchall()
    con.close()
    return render_template("vazute.html", filme=filme, sortare=sortare)
