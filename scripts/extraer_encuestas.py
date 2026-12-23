# -*- coding: utf-8 -*-
"""Consolida las encuestas docentes al alumnado y genera el fragmento LaTeX del CV.

Fuentes:
  1. Hoja `encuestas` de docencia_resumen_ag.xlsx (historico 2002/03 - 2024/25).
  2. PDFs de encuestas descargados de Politecnica Virtual, en
     <cursos_academicos>/<CCDD>_etsii/encuestas_<CCDD>/*.pdf

De cada PDF se toma la "Valoracion media" del bloque del profesor
(ALVARO GARCIA SANCHEZ), que es el dato que el CVN pide como
"Evaluacion sobre la calidad de la docencia, calificacion obtenida"
(030.010.000.280). Cuando una asignatura tiene varios grupos en un curso,
se promedia la valoracion de los grupos impartidos por el profesor.

Salida:
  - secs/actividad_docente/evaluacion_calidad_docencia.tex
  - informe por consola de huecos e incidencias (ficheros vacios, grupos de
    otros profesores, cursos sin encuestas descargadas).

Uso:
  python scripts/extraer_encuestas.py [--xlsx RUTA] [--cursos RUTA] [--solo-informe]
"""
from __future__ import annotations

import argparse
import csv
import glob
import os
import re
import subprocess
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SALIDA_TEX = ROOT / "secs" / "actividad_docente" / "evaluacion_calidad_docencia.tex"

XLSX_DEFECTO = (
    r"H:\Mi unidad\academico\gestion\vida_laboral\cv\certificados_cv"
    r"\docencia\docencia_resumen_ag.xlsx"
)
CURSOS_DEFECTO = r"H:\Mi unidad\academico\docencia\etsii\cursos_academicos"

PROFESOR = "ALVARO GARCIA SANCHEZ"


def escala(curso: str) -> int:
    """Escala de la encuesta institucional UPM: 1-5 hasta 2018/19, 0-10 desde 2021/22."""
    anio = int(curso.split("/")[0])
    return 5 if anio <= 18 else 10


# Codigo de asignatura de Politecnica Virtual -> (nombre, titulacion), con los
# nombres tal y como figuran en formacion_academica_impartida.tex.
ASIGNATURAS = {
    "55000601": ("Metodos Cuantitativos de Ingenieria de Organizacion I", "GITI"),
    "55000604": ("Metodos Cuantitativos de Ingenieria de Organizacion II", "GITI"),
    "55000645": ("Metodos de Ayuda a la Decision I", "GIO"),
    "55000028": ("Organizacion de Sistemas Productivos", "GITI"),
    "53001213": ("Redes de Suministro", "MUII"),
    "595000532": ("Tecnicas de Soporte a la Decision", "GISD"),
}

TITULACIONES = {
    "II76": "Ingeniero Industrial (plan 1976)",
    "II00": "Ingeniero Industrial (plan 2000)",
    "IOI03": "Ingeniero de Organización Industrial (plan 2003)",
    "MUIO": "Máster Universitario en Ingeniería de Organización",
    "MUII": "Máster Universitario en Ingeniería Industrial",
    "GITI": "Grado en Ingeniería en Tecnologías Industriales",
    "GIO": "Grado en Ingeniería de Organización",
    "GISD": "Grado en Ingeniería y Sistemas de Datos",
}

# Nombre sin tildes (clave de emparejamiento) -> nombre con tildes para el .tex.
NOMBRES = {
    "Metodos Avanzados en Optimizacion en Produccion y Logistica":
        "Métodos Avanzados en Optimización en Producción y Logística",
    "Advanced Simulation Methods": "Advanced Simulation Methods",
    "Metodos Cuantitativos de Organizacion Industrial":
        "Métodos Cuantitativos de Organización Industrial",
    "Metodos Matematicos de la Especialidad (Org. Ind.)":
        "Métodos Matemáticos de la Especialidad (Org. Ind.)",
    "Metodos Matematicos de la Especialidad (Fabricacion)":
        "Métodos Matemáticos de la Especialidad (Fabricación)",
    "Simulacion para el Diseno y la Operacion de Sistemas Logisticos":
        "Simulación para el Diseño y la Operación de Sistemas Logísticos",
    "Modelos Cuantitativos Globales de Sistemas Logisticos":
        "Modelos Cuantitativos Globales de Sistemas Logísticos",
    "Tecnicas de Simulacion de Sistemas Logisticos":
        "Técnicas de Simulación de Sistemas Logísticos",
    "Tecnicas y Modelos Cuantitativos de Ingenieria de Organizacion":
        "Técnicas y Modelos Cuantitativos de Ingeniería de Organización",
    "Simulacion de Sistemas Logisticos": "Simulación de Sistemas Logísticos",
    "Logistica Industrial": "Logística Industrial",
    "Redes de Suministro": "Redes de Suministro",
    "Metodos Cuantitativos de Ingenieria de Organizacion I":
        "Métodos Cuantitativos de Ingeniería de Organización I",
    "Metodos Cuantitativos de Ingenieria de Organizacion II":
        "Métodos Cuantitativos de Ingeniería de Organización II",
    "Organizacion de la Produccion": "Organización de la Producción",
    "Herramientas para el Tratamiento de Datos y la Gestion de la Informacion":
        "Herramientas para el Tratamiento de Datos y la Gestión de la Información",
    "Organizacion de Sistemas Productivos": "Organización de Sistemas Productivos",
    "Metodos de Ayuda a la Decision I": "Métodos de Ayuda a la Decisión I",
    "Metodos de Ayuda a la Decision II": "Métodos de Ayuda a la Decisión II",
    "Tecnicas de Soporte a la Decision": "Técnicas de Soporte a la Decisión",
}

# Asignaturas del historico de la hoja `encuestas` -> titulacion.
# None = depende del curso (ver consolida()).
HISTORICO = {
    "Metodos Avanzados en Optimizacion en Produccion y Logistica": "MUIO",
    "Advanced Simulation Methods": "MUIO",
    "Metodos Cuantitativos de Organizacion Industrial": None,
    "Metodos Matematicos de la Especialidad (Org. Ind.)": "II00",
    "Metodos Matematicos de la Especialidad (Fabricacion)": "II00",
    "Simulacion para el Diseno y la Operacion de Sistemas Logisticos": "II00",
    "Modelos Cuantitativos Globales de Sistemas Logisticos": "IOI03",
    "Tecnicas de Simulacion de Sistemas Logisticos": "IOI03",
    "Tecnicas y Modelos Cuantitativos en Ing. Org.": "MUIO",
    "Simulacion de Sistemas Logisticos": "MUIO",
    "Logistica Industrial": "MUII",
    "Redes de Suministro": "MUII",
    "Metodos Cuantitativos de Ingenieria de Organizacion I": "GITI",
    "Metodos Cuantitativos de Ingenieria de Organizacion II": "GITI",
    "Organizacion de la Produccion": "GITI",
    "Herramientas para el tratamiento de Datos y Gestion de la Informacion": "GITI",
    "Organizacion de Sistemas Productivos": "GITI",
    "Metodos de Ayuda a la Decision I": "GIO",
    "Metodos de Ayuda a la Decision II": "GIO",
    "Tecnicas de Soporte a la Decision": "GISD",
}

# Discrepancias ya comprobadas a mano entre la hoja `encuestas` y el certificado
# de docencia del DIOAEE que resume formacion_academica_impartida.tex. Se vuelcan
# como TO-DO en el .tex generado para que no se pierdan de vista.
NOTAS = [
    "[coherencia] La hoja `encuestas` recoge valoracion de Advanced Simulation "
    "Methods en 2011/2012, pero el certificado de docencia solo acredita esa "
    "asignatura en 2012/2013. Aclarar con el departamento.",
    "[coherencia] La hoja `encuestas` recoge valoracion de Logistica Industrial "
    "(MUII) en 2015/2016 y 2016/2017, pero el certificado de docencia solo "
    "acredita el curso 2016/2017. Aclarar con el departamento.",
    "[coherencia] La hoja `encuestas` recoge valoracion de Metodos Cuantitativos "
    "de Ingenieria de Organizacion I (GITI) en 2012/2013, curso que no figura "
    "en el certificado de docencia (que empieza en 2013/2014). Aclarar.",
    "[coherencia] La tabla de encuestas que figuraba comentada en el antiguo "
    "evaluacion_docente.tex difiere en una decima en algunos cursos respecto a "
    "la hoja `encuestas` (p. ej. SSL 2015/2016, MAD I 2016/2017). Se toma el "
    "xlsx como fuente unica.",
]

# Nombres que el CV escribe de otra forma que el xlsx.
RENOMBRA = {
    "Tecnicas y Modelos Cuantitativos en Ing. Org.":
        "Tecnicas y Modelos Cuantitativos de Ingenieria de Organizacion",
    "Herramientas para el tratamiento de Datos y Gestion de la Informacion":
        "Herramientas para el Tratamiento de Datos y la Gestion de la Informacion",
}

def acentua(nombre: str) -> str:
    """Nombre sin tildes -> nombre con tildes. Avisa si falta en NOMBRES."""
    if nombre not in NOMBRES:
        print("  AVISO: falta en NOMBRES la asignatura " + repr(nombre))
        return nombre
    return NOMBRES[nombre]


def plano(s: str) -> str:
    """Quita tildes y normaliza espacios, para emparejar nombres del xlsx."""
    tabla = str.maketrans("áéíóúÁÉÍÓÚñÑüÜ", "aeiouAEIOUnNuU")
    return re.sub(r"\s+", " ", s.translate(tabla)).strip()


# ---------------------------------------------------------------- PDFs

def texto_pdf(ruta: str) -> str:
    if os.path.getsize(ruta) == 0:
        raise ValueError("fichero vacio (0 bytes)")
    res = subprocess.run(["pdftotext", "-layout", "-enc", "UTF-8", ruta, "-"],
                         capture_output=True)
    txt = res.stdout.decode("utf-8", "replace")
    if not txt.strip():
        raise ValueError("PDF ilegible o danado")
    return txt


def lee_pdfs(raiz: str, incidencias: list[str]):
    """Devuelve {(curso, codigo): [(grupo, media, n_respuestas), ...]}."""
    datos = defaultdict(list)
    patron = os.path.join(raiz, "*_etsii", "encuestas_*", "*.pdf")
    rutas = sorted(glob.glob(patron))
    if not rutas:
        incidencias.append(
            "[PDF] No se ha encontrado ninguna carpeta encuestas_<curso> en "
            + raiz + ".")
    for ruta in rutas:
        nombre = os.path.basename(ruta)
        try:
            txt = texto_pdf(ruta)
        except Exception as exc:  # noqa: BLE001
            incidencias.append(
                "[PDF] " + nombre + ": " + str(exc) + ". Hay que descargarlo de nuevo.")
            continue

        cab = " ".join(txt.split("\n")[:3])
        m = re.search(
            r"CURSO\s+(\d{4})-(\d{2})\s*\|\s*(.+?)\s*\((\d+)\)\s*\|\s*([^|]*?)\s*\|",
            cab)
        if not m:
            incidencias.append("[PDF] " + nombre + ": cabecera no reconocida.")
            continue
        curso = m.group(1)[2:] + "/" + m.group(2)
        codigo = m.group(4)
        grupo = m.group(5).strip()

        bloque = re.search(
            r"Profesor/a\s+" + PROFESOR + r".{0,160}?Valoraci.n media:\s*([\d.,]+)",
            txt, re.S)
        if not bloque:
            incidencias.append(
                "[PDF] " + nombre + " (" + curso + ", grupo " + grupo + "): sin "
                "bloque de valoracion del profesor; grupo impartido por otro "
                "profesor o encuesta sin datos. No se computa.")
            continue
        media = float(bloque.group(1).replace(",", "."))
        resp = [int(x) for x in re.findall(r"Respuestas totales no nulas:\s*(\d+)", txt)]
        datos[(curso, codigo)].append((grupo, media, max(resp) if resp else 0))
    return datos


# ---------------------------------------------------------------- xlsx

def lee_xlsx(ruta: str, incidencias: list[str]):
    """Devuelve {(curso, asignatura): (media, titulacion)} del historico."""
    try:
        import openpyxl
    except ImportError:
        sys.exit("Falta openpyxl: pip install openpyxl")
    wb = openpyxl.load_workbook(ruta, data_only=True)
    ws = wb["encuestas"]
    filas = [[("" if c is None else str(c).strip()) for c in r]
             for r in ws.iter_rows(values_only=True)]

    cab = filas[2]
    # Bloque de valoraciones: columnas 8 a 31 de la hoja (2002/03 en adelante).
    cursos = {j: cab[j] for j in range(7, 31)
              if j < len(cab) and re.fullmatch(r"\d{2}/\d{2}", cab[j])}
    # Red de seguridad por si alguna columna se queda sin rotulo de curso.
    for j in range(8, 31):
        if j not in cursos and (j - 1) in cursos and (j + 1) in cursos:
            ant = cursos[j - 1]
            sig = "%02d/%02d" % (int(ant[:2]) + 1, int(ant[3:]) + 1)
            cursos[j] = sig
            incidencias.append(
                "[xlsx] La columna " + str(j + 1) + " de la hoja `encuestas` no "
                "tiene rotulo de curso; se asume 20" + sig[:2] + "/20" + sig[3:] +
                ". Conviene rotularla en el fichero.")
            break

    datos = {}
    for i in range(6, len(filas)):
        r = filas[i]
        asig = plano(r[6]) if len(r) > 6 else ""
        if asig not in HISTORICO:
            continue
        for j, curso in cursos.items():
            v = r[j] if j < len(r) else ""
            if not re.fullmatch(r"\d+(\.\d+)?", v):
                continue
            tit = HISTORICO[asig]
            if tit is None:  # Metodos Cuantitativos de Organizacion Industrial
                tit = "II76" if curso == "02/03" else "II00"
            datos[(curso, RENOMBRA.get(asig, asig))] = (float(v), tit)
    return datos


# ---------------------------------------------------------------- fusion

def consolida(hist, pdfs):
    filas = {}
    for (curso, asig), (media, tit) in hist.items():
        filas[(curso, asig)] = dict(curso=curso, asignatura=asig, titulacion=tit,
                                    media=media, grupos=1, respuestas="",
                                    fuente="xlsx")
    # Los PDFs son la fuente primaria: si hay PDF, manda sobre el xlsx.
    for (curso, codigo), grupos in pdfs.items():
        if codigo not in ASIGNATURAS:
            continue
        asig, tit = ASIGNATURAS[codigo]
        media = round(sum(g[1] for g in grupos) / len(grupos), 2)
        filas[(curso, asig)] = dict(curso=curso, asignatura=asig, titulacion=tit,
                                    media=media, grupos=len(grupos),
                                    respuestas=sum(g[2] for g in grupos),
                                    fuente="pdf")
    return sorted(filas.values(),
                  key=lambda f: (int(f["curso"][:2]), f["titulacion"], f["asignatura"]))


# ---------------------------------------------------------------- LaTeX

def num(x: float) -> str:
    s = ("%.2f" % x).rstrip("0").rstrip(".")
    return s.replace(".", ",")


def curso_largo(c: str) -> str:
    return "20" + c[:2] + "/20" + c[3:]


def genera_tex(filas, incidencias) -> str:
    por_curso = defaultdict(list)
    for f in filas:
        por_curso[f["curso"]].append(f)

    medias = []
    for curso in sorted(por_curso, key=lambda c: int(c[:2])):
        fs = por_curso[curso]
        e = escala(curso)
        m = sum(f["media"] for f in fs) / len(fs)
        medias.append((curso, m, e, m * 10.0 / e))
    global10 = sum(x[3] for x in medias) / len(medias)

    L = []
    ad = L.append
    ad("% Generado por scripts/extraer_encuestas.py. No editar a mano:")
    ad("% relanzar el script tras actualizar las carpetas encuestas_<curso>.")
    ad("%")
    ad("% Campos CVN del item 030.010 (Formacion academica impartida):")
    ad("%   030.010.000.280 Calificacion obtenida       -> columna \"Valoracion\"")
    ad("%   030.010.000.290 Calificacion maxima posible -> columna \"Max.\"")
    ad("%   030.010.000.300 Entidad de evaluacion       -> UPM / UC3M")
    ad("%   030.010.000.320 Tipo de evaluacion          -> \"Encuesta\" (CVN_EVALUATION_A, id 290)")
    ad("%")
    ad("% Incidencias detectadas en la ultima generacion:")
    for inc in incidencias:
        ad("% TO-DO " + inc)
    ad("")
    ad("\\textbf{Tipo de evaluación:} Encuesta institucional de satisfacción del")
    ad("alumnado sobre la docencia impartida.\\\\")
    ad("\\textbf{Entidad de evaluación:} Universidad Politécnica de Madrid, Escuela")
    ad("Técnica Superior de Ingenieros Industriales (Madrid, España). En los cursos")
    ad("2003/2004 y 2004/2005 la evaluación correspondió a la Universidad Carlos III")
    ad("de Madrid, Escuela Politécnica Superior (Leganés, Madrid, España), con")
    ad("resultados positivos que no se conservan desglosados por asignatura.\\\\")
    ad("\\textbf{Escala:} 1 a 5 hasta el curso 2018/2019 y 0 a 10 desde 2021/2022, por")
    ad("cambio del sistema institucional de encuestas de la UPM.\\\\")
    ad("\\textbf{Dato consignado:} valoración media obtenida por el profesor en la")
    ad("encuesta de cada asignatura. Cuando la asignatura tuvo varios grupos")
    ad("impartidos por el profesor en el mismo curso, se consigna la media de los")
    ad("grupos.\\\\")
    ad("\\textbf{Documentación acreditativa:} informes de encuesta emitidos por la UPM")
    ad("(Politécnica Virtual) y certificados de la Secretaría de la ETSII.")
    ad("")
    ad("\\bigskip")
    ad("")
    ad("{\\small")
    ad("\\begin{longtable}{@{}llp{7.6cm}rr@{}}")
    cabecera = ("\\textbf{Curso} & \\textbf{Titulación} & \\textbf{Asignatura} & "
                "\\textbf{Valoración} & \\textbf{Máx.} \\\\")
    ad("\\hline")
    ad(cabecera)
    ad("\\hline")
    ad("\\endfirsthead")
    ad("\\hline")
    ad(cabecera)
    ad("\\hline")
    ad("\\endhead")
    for curso in sorted(por_curso, key=lambda c: int(c[:2])):
        e = escala(curso)
        for f in por_curso[curso]:
            ad(curso_largo(f["curso"]) + " & " + f["titulacion"] + " & " +
               acentua(f["asignatura"]) + " & " + num(f["media"]) + " & " +
               str(e) + " \\\\")
    ad("\\hline")
    ad("\\end{longtable}")
    ad("}")
    ad("")
    usadas = [k for k in TITULACIONES if any(f["titulacion"] == k for f in filas)]
    ad("\\textbf{Titulaciones:} " +
       "; ".join(k + ": " + TITULACIONES[k] for k in usadas) + ".")
    ad("")
    ad("\\bigskip")
    ad("")
    ad("\\textbf{Resumen por curso.} Media de las asignaturas evaluadas en cada")
    ad("curso, normalizada sobre 10 para hacer comparables las dos escalas:")
    ad("")
    ad("{\\small")
    ad("\\begin{longtable}{@{}lrrr@{}}")
    cab2 = ("\\textbf{Curso} & \\textbf{Asignaturas} & \\textbf{Media} & "
            "\\textbf{Media sobre 10} \\\\")
    ad("\\hline")
    ad(cab2)
    ad("\\hline")
    ad("\\endfirsthead")
    ad("\\hline")
    ad(cab2)
    ad("\\hline")
    ad("\\endhead")
    for curso, m, e, m10 in medias:
        ad(curso_largo(curso) + " & " + str(len(por_curso[curso])) + " & " +
           num(m) + " / " + str(e) + " & " + num(m10) + " \\\\")
    ad("\\hline")
    ad("\\textbf{Media de los " + str(len(medias)) + " cursos evaluados} & & & "
       "\\textbf{" + num(global10) + "} \\\\")
    ad("\\hline")
    ad("\\end{longtable}")
    ad("}")
    ad("")
    return "\n".join(L) + "\n"


# ---------------------------------------------------------------- main

def main() -> int:
    p = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--xlsx", default=XLSX_DEFECTO)
    p.add_argument("--cursos", default=CURSOS_DEFECTO)
    p.add_argument("--csv", help="volcar el detalle consolidado tambien a este CSV")
    p.add_argument("--solo-informe", action="store_true",
                   help="no escribir el .tex, solo mostrar el informe")
    args = p.parse_args()

    if sys.stdout.encoding and sys.stdout.encoding.lower().replace("-", "") != "utf8":
        sys.stdout.reconfigure(encoding="utf-8")

    incidencias: list[str] = list(NOTAS)
    pdfs = lee_pdfs(args.cursos, incidencias)
    hist = lee_xlsx(args.xlsx, incidencias)
    filas = consolida(hist, pdfs)
    if not filas:
        sys.exit("No se ha consolidado ninguna encuesta; revisa las rutas.")

    con_datos = {f["curso"] for f in filas}
    esperados = ["%02d/%02d" % (a, a + 1) for a in range(2, 26)]
    sin_datos = [c for c in esperados if c not in con_datos]
    if sin_datos:
        incidencias.append(
            "[huecos] Sin encuestas registradas en: "
            + ", ".join(curso_largo(c) for c in sin_datos) + ".")

    solo_xlsx = sorted({f["curso"] for f in filas if f["fuente"] == "xlsx"},
                       key=lambda c: int(c[:2]))
    if solo_xlsx:
        incidencias.append(
            "[fuente] Cursos tomados del xlsx, sin PDF de respaldo en "
            "cursos_academicos: " + ", ".join(curso_largo(c) for c in solo_xlsx) + ".")

    print("Filas consolidadas: %d (%d desde PDF, %d desde el xlsx)" % (
        len(filas),
        sum(1 for f in filas if f["fuente"] == "pdf"),
        sum(1 for f in filas if f["fuente"] == "xlsx")))
    print("Cursos con datos: %d" % len(con_datos))
    print("\nINCIDENCIAS")
    for inc in incidencias:
        print("  - " + inc)

    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as fh:
            w = csv.DictWriter(fh, fieldnames=list(filas[0].keys()))
            w.writeheader()
            w.writerows(filas)
        print("\nCSV: " + args.csv)

    if not args.solo_informe:
        SALIDA_TEX.write_text(genera_tex(filas, incidencias), encoding="utf-8")
        print("\nEscrito: " + str(SALIDA_TEX))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
