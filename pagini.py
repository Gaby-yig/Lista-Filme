# ============================================
# pagini.py  —  CLAUDE
# Toate paginile HTML (sabloane Jinja) si stilul CSS, puse in variabile text.
# app.py le incarca cu DictLoader.
# ============================================

BAZA = """
<!-- baza.html — CLAUDE
     Sablonul comun: meniul de navigare. Celelalte pagini il "extind". -->
<!DOCTYPE html>
<html lang="ro">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Lista de filme</title>
    <style>
/* stil.css — CLAUDE */

body {
    font-family: Arial, sans-serif;
    margin: 0;
    background: #f4f4f4;
}

nav {
    background: #222;
    padding: 12px;
}
nav a {
    color: white;
    margin-right: 15px;
    text-decoration: none;
}

main {
    max-width: 700px;
    margin: 20px auto;
    padding: 0 15px;
}

.card {
    background: white;
    padding: 12px;
    margin-bottom: 10px;
    border-radius: 6px;
}

.butoane {
    margin-top: 8px;
    display: flex;
    gap: 8px;
}

form label {
    display: block;
    margin-top: 10px;
}
input, select, textarea {
    width: 100%;
    padding: 8px;
    box-sizing: border-box;
}

button, .buton {
    margin-top: 10px;
    padding: 8px 14px;
    background: #2a7ae2;
    color: white;
    border: none;
    border-radius: 4px;
    text-decoration: none;
    cursor: pointer;
}
.butoane button { margin-top: 0; }
.butoane .buton { margin-top: 0; }
.sterge { background: #d33; }

.eroare { color: #d33; font-weight: bold; }
.stele  { color: orange; margin-left: 8px; }
.activ  { font-weight: bold; }

/* Responsive: pe telefon meniul se pune pe coloana */
@media (max-width: 500px) {
    nav a {
        display: block;
        margin: 5px 0;
    }
}

    </style>
</head>
<body>
    <nav>
        <a href="/">De văzut</a>
        <a href="/adauga">Adaugă film</a>
        <a href="/vazute">Văzute</a>
    </nav>

    <main>
        {% block continut %}{% endblock %}
    </main>
</body>
</html>
"""

# ----- pagina 1, filmele de vazut -----
INDEX = """
<!-- index.html — CLAUDE
     Pagina 1: filmele de văzut -->
{% extends "baza.html" %}
{% block continut %}
<h1>Filme de văzut</h1>

{% if filme %}
    {% for f in filme %}
    <div class="card">
        <strong>{{ f.titlu }}</strong>
        {% if f.an %}({{ f.an }}){% endif %}
        <div class="butoane">
            <a class="buton" href="/film/{{ f.id }}">Am văzut</a>
            <form action="/sterge/{{ f.id }}" method="post">
                <button class="sterge">Șterge</button>
            </form>
        </div>
    </div>
    {% endfor %}
{% else %}
    <p>Lista e goală. <a href="/adauga">Adaugă un film</a>.</p>
{% endif %}
{% endblock %}
"""

# ----- pagina 2, formularul de adaugare -----
ADAUGA = """
<!-- adauga.html — CLAUDE
     Pagina 2: formular de adăugare -->
{% extends "baza.html" %}
{% block continut %}
<h1>Adaugă film</h1>

{% if eroare %}<p class="eroare">{{ eroare }}</p>{% endif %}

<form method="post">
    <label>Titlu *</label>
    <input type="text" name="titlu" value="{{ titlu }}">

    <label>An (opțional)</label>
    <input type="text" name="an" value="{{ an }}">

    <button>Adaugă</button>
</form>
{% endblock %}
"""

# ----- pagina 3, detaliile filmului + nota -----
FILM = """
<!-- film.html — CLAUDE
     Pagina 3: detaliile filmului + nota și recenzia -->
{% extends "baza.html" %}
{% block continut %}
<h1>{{ film.titlu }} {% if film.an %}({{ film.an }}){% endif %}</h1>

{% if film.vazut %}
    <p>Notă: {{ "★" * film.nota }}</p>
    <p>{{ film.recenzie }}</p>
{% else %}
    <p>Ai văzut filmul? Dă-i o notă:</p>

    {% if eroare %}<p class="eroare">{{ eroare }}</p>{% endif %}

    <form method="post">
        <label>Notă (1–5) *</label>
        <select name="nota">
            <option value="">-- alege --</option>
            {% for n in range(1, 6) %}
            <option value="{{ n }}">{{ n }}</option>
            {% endfor %}
        </select>

        <label>Recenzie scurtă (max 300 caractere)</label>
        <textarea name="recenzie" rows="4"></textarea>

        <button>Marchează ca văzut</button>
    </form>
{% endif %}
{% endblock %}
"""

# ----- pagina 4, filmele vazute -----
VAZUTE = """
<!-- vazute.html — CLAUDE
     Pagina 4: filmele văzute, cu sortare -->
{% extends "baza.html" %}
{% block continut %}
<h1>Filme văzute</h1>

<p>Sortează după:
    <a href="/vazute?sortare=data" {% if sortare == "data" %}class="activ"{% endif %}>dată</a> |
    <a href="/vazute?sortare=nota" {% if sortare == "nota" %}class="activ"{% endif %}>notă</a>
</p>

{% if filme %}
    {% for f in filme %}
    <div class="card">
        <a href="/film/{{ f.id }}"><strong>{{ f.titlu }}</strong></a>
        <span class="stele">{{ "★" * f.nota }}</span>
        {% if f.recenzie %}<p>{{ f.recenzie }}</p>{% endif %}
    </div>
    {% endfor %}
{% else %}
    <p>N-ai văzut încă niciun film din listă.</p>
{% endif %}
{% endblock %}
"""

# ----- pagina de eroare -----
EROARE = """
<!-- eroare.html — CLAUDE -->
{% extends "baza.html" %}
{% block continut %}
<h1>Oops!</h1>
<p class="eroare">{{ mesaj }}</p>
<a href="/">Înapoi la listă</a>
{% endblock %}
"""


# Ii spunem lui Flask ca paginile sunt in variabilele de mai sus
