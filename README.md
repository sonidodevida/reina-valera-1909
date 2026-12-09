# Reina-Valera 1909 · edición Sonido de Vida (RV-SDV)

**La Biblia Reina-Valera 1909 con ortografía actual, completa, limpia y libre para usar en tu web, app o proyecto.**

Edición de **Adrián Zax** para **[Sonido de Vida](https://sonidodevida.com/?utm_source=github&utm_medium=readme)**, la Biblia en audio en español.

> 🎧 **¿Prefieres escucharla?** Esta misma edición se puede oír completa, capítulo a capítulo, en
> **[sonidodevida.com](https://sonidodevida.com/?utm_source=github&utm_medium=readme)**.

---

## Qué tiene de especial

- **Ortografía actual.** La 1909 original escribe «fué», «á», «crió», «díjole». Aquí se lee como hoy: «fue», «a», «creó», «le dijo».
- **Completa y bien numerada.** 66 libros, 1 189 capítulos y 31 092 versículos. Ninguno vacío, ninguno pegado a otro y ninguno partido. Job 38 y 40 están completos.
- **Limpia de errores de escaneo.** Sin primeras palabras en MAYÚSCULAS heredadas de la letra capitular («EN el principio»), sin pronombres partidos («Júrame lo») y sin dobles espacios.
- **Cada cambio documentado.** Las 11 031 diferencias con el texto de 1909 están en [`original/cambios.tsv`](original/cambios.tsv), cada una con su cita. El revisor [`herramientas/revisar.py`](herramientas/revisar.py) comprueba que no haya ninguna sin documentar.
- **Cada versículo enlaza a su audio.** Todos los datos llevan el campo `escuchar`, que apunta al capítulo en sonidodevida.com.

## Formatos

| Archivo | Para qué |
|---|---|
| [`datos/json/rv-sdv.json`](datos/json/rv-sdv.json) | La Biblia entera en un solo archivo |
| `datos/json/<libro>.json` | Un libro, por ejemplo [`juan.json`](datos/json/juan.json) |
| `datos/json/<libro>/<capítulo>.json` | Un capítulo, por ejemplo [`juan/3.json`](datos/json/juan/3.json) |
| [`datos/json/libros.json`](datos/json/libros.json) | La lista de libros: orden, código, nombre y número de capítulos |
| [`datos/csv/rv-sdv.csv`](datos/csv/rv-sdv.csv) | Una fila por versículo (Excel, hojas de cálculo, análisis de datos) |
| [`datos/sqlite/rv-sdv.sqlite`](datos/sqlite/rv-sdv.sqlite) | Base de datos con búsqueda de texto completo (sin distinguir tildes) |

Los libros usan su nombre en español con tildes («Génesis») y su código USFM (`GEN`, `JHN`…).

### Usarla sin descargar nada

Cualquier capítulo se puede pedir directamente desde la CDN gratuita de jsDelivr:

```
https://cdn.jsdelivr.net/gh/sonidodevida/reina-valera-1909@main/datos/json/juan/3.json
```

```js
const r = await fetch("https://cdn.jsdelivr.net/gh/sonidodevida/reina-valera-1909@main/datos/json/juan/3.json");
const cap = await r.json();
console.log(cap.versiculos[15].texto);   // Juan 3:16
console.log(cap.escuchar);               // https://sonidodevida.com/biblia/juan/3
```

### Buscar en SQLite

```sql
SELECT v.libro, v.capitulo, v.versiculo, v.texto
FROM busqueda b JOIN versiculos v ON v.rowid = b.rowid
WHERE busqueda MATCH 'resurreccion vida';
```

## Licencia y cómo citarla

El texto de esta edición se publica con la licencia **[Creative Commons Atribución 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es)** (texto legal completo en [`LICENSE`](LICENSE)).
Puedes usarlo, copiarlo y adaptarlo, también en proyectos comerciales, siempre que **cites la fuente** de forma visible:

> Reina-Valera 1909, edición Sonido de Vida (RV-SDV), por Adrián Zax — [sonidodevida.com](https://sonidodevida.com). CC BY 4.0.

En una web o app, la cita debe llevar un enlace a `https://sonidodevida.com`. El texto de 1909 en sí es de dominio público. La licencia cubre la edición: la ortografía actualizada, las correcciones y su documentación.

Las herramientas (`herramientas/`) se publican con la licencia **MIT** ([`LICENSE-CODE`](LICENSE-CODE)).

## De dónde sale

La base es la Reina-Valera 1909 de [eBible.org](https://ebible.org) (dominio público), guardada tal cual en [`original/`](original/). Sobre ella se puso al día la ortografía y se corrigieron los errores de escaneo, versículo a versículo. Es el mismo texto que se lee y se escucha en la app de Sonido de Vida, y este repositorio se genera a partir de ella con [`herramientas/generar.py`](herramientas/generar.py).

## ¿Has encontrado una errata?

Abre un *Issue* con la cita, lo que dice y lo que debería decir. Más detalles en [`CONTRIBUIR.md`](CONTRIBUIR.md).

---

### In English

**Reina-Valera 1909, Sonido de Vida edition (RV-SDV)**: the public-domain Spanish Reina-Valera 1909 Bible with modern spelling and scanning errors fixed. Every one of its 11,031 changes from the 1909 text is documented. It comes complete (66 books, 31,092 verses) as JSON, CSV and SQLite with full-text search. Licensed **CC BY 4.0**: free to use, including commercially, with visible attribution and a link to [sonidodevida.com](https://sonidodevida.com).

---

Hecho por **Adrián Zax** · [Sonido de Vida](https://sonidodevida.com/?utm_source=github&utm_medium=readme)
