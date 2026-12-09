"""Genera los datos de la RV-SDV (JSON, CSV y SQLite) a partir del bible.js de Sonido de Vida.

uso:  python -I herramientas/generar.py RUTA/A/bible.js

El texto vive en la app (sonidodevida.com) y se revisa allí; este repositorio se genera
siempre a partir de ella, nunca al revés.
"""
import csv, json, shutil, sqlite3, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
DATOS = RAIZ / "datos"
WEB = "https://sonidodevida.com/biblia"
PRE = "window.BIBLE = "

# (clave en bible.js, nombre público, código USFM)
LIBROS = [
    ("Genesis", "Génesis", "GEN"), ("Exodo", "Éxodo", "EXO"), ("Levitico", "Levítico", "LEV"),
    ("Numeros", "Números", "NUM"), ("Deuteronomio", "Deuteronomio", "DEU"), ("Josue", "Josué", "JOS"),
    ("Jueces", "Jueces", "JDG"), ("Rut", "Rut", "RUT"), ("1 Samuel", "1 Samuel", "1SA"),
    ("2 Samuel", "2 Samuel", "2SA"), ("1 Reyes", "1 Reyes", "1KI"), ("2 Reyes", "2 Reyes", "2KI"),
    ("1 Cronicas", "1 Crónicas", "1CH"), ("2 Cronicas", "2 Crónicas", "2CH"), ("Esdras", "Esdras", "EZR"),
    ("Nehemias", "Nehemías", "NEH"), ("Ester", "Ester", "EST"), ("Job", "Job", "JOB"),
    ("Salmos", "Salmos", "PSA"), ("Proverbios", "Proverbios", "PRO"), ("Eclesiastes", "Eclesiastés", "ECC"),
    ("Cantares", "Cantares", "SNG"), ("Isaias", "Isaías", "ISA"), ("Jeremias", "Jeremías", "JER"),
    ("Lamentaciones", "Lamentaciones", "LAM"), ("Ezequiel", "Ezequiel", "EZK"), ("Daniel", "Daniel", "DAN"),
    ("Oseas", "Oseas", "HOS"), ("Joel", "Joel", "JOL"), ("Amos", "Amós", "AMO"),
    ("Abdias", "Abdías", "OBA"), ("Jonas", "Jonás", "JON"), ("Miqueas", "Miqueas", "MIC"),
    ("Nahum", "Nahúm", "NAM"), ("Habacuc", "Habacuc", "HAB"), ("Sofonias", "Sofonías", "ZEP"),
    ("Hageo", "Hageo", "HAG"), ("Zacarias", "Zacarías", "ZEC"), ("Malaquias", "Malaquías", "MAL"),
    ("Mateo", "Mateo", "MAT"), ("Marcos", "Marcos", "MRK"), ("Lucas", "Lucas", "LUK"),
    ("Juan", "Juan", "JHN"), ("Hechos", "Hechos", "ACT"), ("Romanos", "Romanos", "ROM"),
    ("1 Corintios", "1 Corintios", "1CO"), ("2 Corintios", "2 Corintios", "2CO"), ("Galatas", "Gálatas", "GAL"),
    ("Efesios", "Efesios", "EPH"), ("Filipenses", "Filipenses", "PHP"), ("Colosenses", "Colosenses", "COL"),
    ("1 Tesalonicenses", "1 Tesalonicenses", "1TH"), ("2 Tesalonicenses", "2 Tesalonicenses", "2TH"),
    ("1 Timoteo", "1 Timoteo", "1TI"), ("2 Timoteo", "2 Timoteo", "2TI"), ("Tito", "Tito", "TIT"),
    ("Filemon", "Filemón", "PHM"), ("Hebreos", "Hebreos", "HEB"), ("Santiago", "Santiago", "JAS"),
    ("1 Pedro", "1 Pedro", "1PE"), ("2 Pedro", "2 Pedro", "2PE"), ("1 Juan", "1 Juan", "1JN"),
    ("2 Juan", "2 Juan", "2JN"), ("3 Juan", "3 Juan", "3JN"), ("Judas", "Judas", "JUD"),
    ("Apocalipsis", "Apocalipsis", "REV"),
]
FICHA = {
    "nombre": "Reina-Valera 1909 · edición Sonido de Vida",
    "abreviatura": "RV-SDV",
    "idioma": "es",
    "autor": "Adrián Zax",
    "editor": "Sonido de Vida",
    "web": "https://sonidodevida.com",
    "licencia": "CC BY 4.0",
    "cita": "Reina-Valera 1909, edición Sonido de Vida (RV-SDV), por Adrián Zax — sonidodevida.com. CC BY 4.0.",
}
slug = lambda k: k.lower().replace(" ", "-")


def escribir_json(ruta, obj, compacto=False):
    ruta.parent.mkdir(parents=True, exist_ok=True)
    txt = json.dumps(obj, ensure_ascii=False, separators=(",", ":")) if compacto else json.dumps(obj, ensure_ascii=False, indent=1)
    ruta.write_text(txt + "\n", encoding="utf-8", newline="\n")


def main():
    origen = Path(sys.argv[1])
    texto = origen.read_text(encoding="utf-8")
    assert texto.startswith(PRE)
    B = json.loads(texto[len(PRE):].rstrip().rstrip(";"))
    assert [k for k, _, _ in LIBROS] == list(B), "los libros de bible.js no coinciden con la lista"

    if DATOS.exists():
        shutil.rmtree(DATOS)
    filas, libros = [], []
    for orden, (clave, nombre, usfm) in enumerate(LIBROS, 1):
        s = slug(clave)
        caps = B[clave]
        for c, vs in enumerate(caps, 1):
            url = f"{WEB}/{s}/{c}"
            for v, t in enumerate(vs, 1):
                assert t and t == t.strip() and "  " not in t, f"{nombre} {c}:{v} vacío o con espacios"
                filas.append((orden, usfm, nombre, c, v, t, url))
            escribir_json(DATOS / "json" / s / f"{c}.json", {
                "libro": nombre, "id": usfm, "capitulo": c, "escuchar": url,
                "versiculos": [{"versiculo": v, "texto": t} for v, t in enumerate(vs, 1)],
            })
        libro = {"orden": orden, "id": usfm, "nombre": nombre, "slug": s,
                 "testamento": "AT" if orden <= 39 else "NT", "capitulos": caps}
        libros.append(libro)
        escribir_json(DATOS / "json" / f"{s}.json", {**FICHA, "libro": libro})

    escribir_json(DATOS / "json" / "rv-sdv.json", {**FICHA, "libros": libros}, compacto=True)
    escribir_json(DATOS / "json" / "libros.json", [
        {k: l[k] for k in ("orden", "id", "nombre", "slug", "testamento")} | {"capitulos": len(l["capitulos"])}
        for l in libros])

    (DATOS / "csv").mkdir(parents=True)
    with open(DATOS / "csv" / "rv-sdv.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["orden", "id", "libro", "capitulo", "versiculo", "texto", "escuchar"])
        w.writerows(filas)

    (DATOS / "sqlite").mkdir(parents=True)
    db = sqlite3.connect(DATOS / "sqlite" / "rv-sdv.sqlite")
    db.executescript("""
        CREATE TABLE ficha (clave TEXT PRIMARY KEY, valor TEXT);
        CREATE TABLE libros (orden INTEGER PRIMARY KEY, id TEXT UNIQUE, nombre TEXT, slug TEXT, testamento TEXT, capitulos INTEGER);
        CREATE TABLE versiculos (orden INTEGER, id TEXT, libro TEXT, capitulo INTEGER, versiculo INTEGER, texto TEXT, escuchar TEXT,
                                 PRIMARY KEY (orden, capitulo, versiculo));
        CREATE VIRTUAL TABLE busqueda USING fts5(texto, content='versiculos', tokenize='unicode61 remove_diacritics 2');
    """)
    db.executemany("INSERT INTO ficha VALUES (?,?)", FICHA.items())
    db.executemany("INSERT INTO libros VALUES (?,?,?,?,?,?)",
                   [(l["orden"], l["id"], l["nombre"], l["slug"], l["testamento"], len(l["capitulos"])) for l in libros])
    db.executemany("INSERT INTO versiculos VALUES (?,?,?,?,?,?,?)", filas)
    db.execute("INSERT INTO busqueda(rowid, texto) SELECT rowid, texto FROM versiculos")
    db.commit()
    db.execute("VACUUM")
    db.close()
    print(f"{len(libros)} libros · {sum(len(l['capitulos']) for l in libros)} capítulos · {len(filas)} versículos")


if __name__ == "__main__":
    main()
