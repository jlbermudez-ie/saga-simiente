#!/usr/bin/env python3
"""Compila los capítulos de un libro en EPUB, DOCX o PDF.

Uso:
    python3 herramientas/compilar.py 1
    python3 herramientas/compilar.py 1 --formato epub docx
    python3 herramientas/compilar.py 1 --modo trabajo

Modos:
    lectura (por defecto)  Solo el texto. Quita las fichas de trabajo,
                           las notas de base real y los avisos de estado.
    trabajo                Conserva todo, para revisar con el contexto a la vista.

Requiere pandoc. Los archivos salen en salida/.
"""
import argparse, pathlib, re, subprocess, sys, datetime

RAIZ = pathlib.Path(__file__).resolve().parent.parent
NOTAS = ("Nota de trabajo", "Base real", "Propuesta:", "Personaje nuevo propuesto")
NUM_ROMANO = {"I": "Parte I", "II": "Parte II", "III": "Parte III"}


def leer_metadatos(libro: int) -> dict:
    """Lee metadatos.yaml del libro; si no existe, usa valores por defecto."""
    ruta = RAIZ / f"libros/libro-{libro}/metadatos.yaml"
    datos = {"title": f"Libro {libro}", "author": "", "lang": "es-MX"}
    if ruta.exists():
        for linea in ruta.read_text(encoding="utf-8").splitlines():
            if ":" in linea and not linea.lstrip().startswith("#"):
                clave, valor = linea.split(":", 1)
                datos[clave.strip()] = valor.strip().strip('"').strip("'")
    return datos


def partir_capitulo(texto: str) -> dict:
    """Separa un capítulo en título, campos de ficha, notas y cuerpo."""
    lineas = texto.splitlines()
    titulo = lineas[0].lstrip("# ").strip() if lineas else ""

    campos, notas = {}, []
    cuerpo_desde = len(lineas)
    for i, linea in enumerate(lineas[1:], start=1):
        if linea.strip() == "---":
            cuerpo_desde = i + 1
            break
        m = re.match(r"\*\*(.+?):\*\*\s*(.*)", linea.strip())
        if m:
            campos[m.group(1)] = m.group(2)
        elif linea.lstrip().startswith(">"):
            notas.append(linea)

    cuerpo = "\n".join(lineas[cuerpo_desde:]).strip()
    return {"titulo": titulo, "campos": campos, "notas": "\n".join(notas), "cuerpo": cuerpo}


def epigrafe(campos: dict) -> str:
    """Línea de contexto bajo el título: narrador y año."""
    quien = campos.get("Narradora") or campos.get("Narrador") or campos.get("Narradores") or ""
    parte = campos.get("Parte", "")
    anio = ""
    m = re.search(r"(año[^·]*)", parte)
    if m:
        anio = m.group(1).strip().rstrip(",")
    partes = [p for p in (quien, anio) if p]
    return "*" + " · ".join(partes) + "*" if partes else ""


def nombre_parte(campos: dict) -> str:
    m = re.match(r"\s*(I{1,3})\.\s*(.+?)(?:\s*·|$)", campos.get("Parte", ""))
    if not m:
        return ""
    return f"{NUM_ROMANO[m.group(1)]} — {m.group(2).strip()}"


def compilar(libro: int, modo: str, formatos: list[str]) -> list[pathlib.Path]:
    dir_cap = RAIZ / f"libros/libro-{libro}/capitulos"
    if not dir_cap.is_dir():
        sys.exit(f"No existe {dir_cap}")

    archivos = sorted(p for p in dir_cap.glob("*.md") if re.match(r"\d{2}-", p.name))
    if not archivos:
        sys.exit(f"No hay capítulos en {dir_cap}")

    meta = leer_metadatos(libro)
    bloques, parte_actual, saltados = [], None, []

    for archivo in archivos:
        cap = partir_capitulo(archivo.read_text(encoding="utf-8"))
        if not cap["cuerpo"]:
            saltados.append(archivo.name)
            continue

        parte = nombre_parte(cap["campos"])
        if parte and parte != parte_actual:
            bloques.append(f"# {parte}\n")
            parte_actual = parte

        bloques.append(f"## {cap['titulo']}\n")
        if modo == "lectura":
            linea = epigrafe(cap["campos"])
            if linea:
                bloques.append(linea + "\n")
        else:
            for clave, valor in cap["campos"].items():
                bloques.append(f"**{clave}:** {valor}  ")
            bloques.append("")
            if cap["notas"]:
                bloques.append(cap["notas"] + "\n")

        cuerpo = cap["cuerpo"]
        if modo == "lectura":
            # quita las notas de trabajo que quedaron dentro del cuerpo
            cuerpo = "\n".join(
                l for l in cuerpo.splitlines()
                if not (l.lstrip().startswith(">") and any(n in l for n in NOTAS))
            )
        bloques.append(cuerpo + "\n")

    salida = RAIZ / "salida"
    salida.mkdir(exist_ok=True)
    fuente = salida / f"libro-{libro}-{modo}.md"

    encabezado = [
        "---",
        f'title: "{meta["title"]}"',
        f'author: "{meta["author"]}"',
        f'lang: {meta["lang"]}',
        f'date: "{datetime.date.today().isoformat()}"',
        "---",
        "",
    ]
    fuente.write_text("\n".join(encabezado) + "\n".join(bloques), encoding="utf-8")

    generados = []
    for fmt in formatos:
        destino = salida / f"libro-{libro}-{modo}.{fmt}"
        cmd = ["pandoc", str(fuente), "-o", str(destino), "--toc", "--toc-depth=2"]
        if fmt == "epub":
            cmd += ["--split-level=2"]
        if fmt == "pdf":
            cmd += ["--pdf-engine=xelatex", "-V", "mainfont=DejaVu Serif"]
        try:
            subprocess.run(cmd, check=True, capture_output=True, text=True)
            generados.append(destino)
        except subprocess.CalledProcessError as e:
            print(f"Falló {fmt}: {e.stderr.strip().splitlines()[-1] if e.stderr else e}")

    print(f"Capítulos incluidos: {len(archivos) - len(saltados)}")
    if saltados:
        print(f"Saltados por estar vacíos: {', '.join(saltados)}")
    for g in generados:
        print(f"  {g.relative_to(RAIZ)}  ({g.stat().st_size // 1024} KB)")
    return generados


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Compila un libro de la saga.")
    ap.add_argument("libro", type=int, nargs="?", default=1)
    ap.add_argument("--modo", choices=["lectura", "trabajo"], default="lectura")
    ap.add_argument("--formato", nargs="+", default=["epub"],
                    choices=["epub", "docx", "pdf", "html"])
    args = ap.parse_args()
    compilar(args.libro, args.modo, args.formato)
