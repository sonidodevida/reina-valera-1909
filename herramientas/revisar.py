"""Revisor de la RV-SDV: comprueba que cada diferencia con la Reina-Valera 1909 original está documentada.

Compara cada versículo de datos/json/rv-sdv.json con la RV 1909 de eBible.org (original/spaRV1909_vpl.txt,
dominio público) palabra a palabra. Cada cambio tiene que estar en original/cambios.tsv CON SU CITA:
aprobar una palabra en un versículo no la aprueba en otro.

uso:  python -I herramientas/revisar.py    → sale con 0 si todo está documentado; si no, lista lo que falta y sale con 1
"""
import collections, difflib, json, re, sys, unicodedata
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
REF = RAIZ / "original" / "spaRV1909_vpl.txt"
CAMBIOS = RAIZ / "original" / "cambios.tsv"
DATOS = RAIZ / "datos" / "json" / "rv-sdv.json"

sys.stdout.reconfigure(encoding="utf-8")
# en eBible el circunflejo solo marca la «ch» que suena «k» (Michâs); no es tilde
sin_circ = lambda w: unicodedata.normalize("NFC", "".join(c for c in unicodedata.normalize("NFD", w) if c != "̂"))
sin_tilde = lambda w: "".join(c for c in unicodedata.normalize("NFD", w) if unicodedata.category(c) != "Mn" or c == "̃")
palabras = lambda t: [w.lower() for w in re.findall(r"[^\W\d_]+", t)]
# ortografía actual que no cambia lo que se lee (no se documenta una por una)
NORMALES = {("fué", "fue"), ("dió", "dio"), ("vió", "vio"), ("fuí", "fui"), ("á", "a"), ("ó", "o"), ("é", "e"), ("ú", "u")}
# cambios.tsv nombra los libros sin tildes, como el archivo de origen de la app
CLAVE = lambda nombre: unicodedata.normalize("NFC", "".join(
    c for c in unicodedata.normalize("NFD", nombre) if unicodedata.category(c) != "Mn"))


def cambios():
    libros = json.loads(DATOS.read_text(encoding="utf-8"))["libros"]
    R = collections.OrderedDict()
    for linea in open(REF, encoding="utf-8-sig"):
        m = re.match(r"(\w{3}) (\d+):(\d+) (.*)", linea.rstrip("\n"))
        if m: R.setdefault(m.group(1), {})[(int(m.group(2)), int(m.group(3)))] = m.group(4)
    assert len(libros) == len(R) == 66
    for libro, rv in zip(libros, R.values()):
        nombre = CLAVE(libro["nombre"])
        for c, vs in enumerate(libro["capitulos"], 1):
            for v, t in enumerate(vs, 1):
                a = [sin_circ(w) for w in palabras(rv.get((c, v), ""))]
                b = palabras(t)
                sa, sb = [sin_tilde(w) for w in a], [sin_tilde(w) for w in b]
                for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sa, sb, autojunk=False).get_opcodes():
                    if op == "equal":   # mismas letras: mirar solo las tildes
                        for x, y in zip(a[i1:i2], b[j1:j2]):
                            if x != y and (x, y) not in NORMALES:
                                yield f"{nombre} {c}:{v}", x, y
                    else:
                        yield f"{nombre} {c}:{v}", " ".join(a[i1:i2]), " ".join(b[j1:j2])


def main():
    documentados = {tuple(l.split("\t")) for l in CAMBIOS.read_text(encoding="utf-8").splitlines()[1:]}
    todos = sorted(set(cambios()))
    faltan = [k for k in todos if k not in documentados]
    if faltan:
        print(f"{len(faltan)} diferencias con la RV 1909 sin documentar:\n")
        for cita, x, y in faltan[:200]:
            print(f"  {cita}:  «{x}» → «{y}»")
        sys.exit(1)
    print(f"OK: {len(todos)} diferencias con la RV 1909, todas documentadas en original/cambios.tsv")


main()
