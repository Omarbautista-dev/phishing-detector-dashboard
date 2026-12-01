#!/usr/bin/env python3
"""Convierte docs/INFORME-TECNICO-FINAL.md a DOCX con estilo institucional.

Uso: python3 tools/md_a_docx.py
Salida: docs/INFORME-TECNICO-FINAL.docx
"""
from __future__ import annotations

import re
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "docs" / "INFORME-TECNICO-FINAL.md"
DOCX = ROOT / "docs" / "INFORME-TECNICO-FINAL.docx"

VERDE = RGBColor(0x2A, 0x3C, 0x33)
VERDE2 = RGBColor(0x49, 0x68, 0x59)
MAGENTA = RGBColor(0x9D, 0x1B, 0x4C)
GRIS = RGBColor(0x55, 0x55, 0x55)

PORTADA = {
    "institucion": "Instituto Tecnológico de Comitán",
    "carrera": "Ingeniería en Sistemas Computacionales",
    "materia": "Ciberseguridad",
    "titulo": "Phishing Detector",
    "subtitulo": "Sistema de detección y análisis de phishing con módulo de seguridad en redes",
    "documento": "Informe técnico final · Competencia 4",
    "integrantes": ["Omar de Jesús Bautista Ramírez · 23700126", "John Villar · 23700194"],
    "docente": "Docente: José Flavio Guillén Vera",
    "fecha": "Comitán de Domínguez, Chiapas · 1 de diciembre de 2026",
}

PIE_TEXTO = "Phishing Detector · Informe técnico final · "


def sombrear(celda, hex_color: str) -> None:
    tcPr = celda._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def borde_inferior(par) -> None:
    pPr = par._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "6")
    bottom.set(qn("w:space"), "4")
    bottom.set(qn("w:color"), "2A3C33")
    pbdr.append(bottom)
    pPr.append(pbdr)


def numero_pagina(par) -> None:
    run = par.add_run()
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    run._r.addnext(fld)


def configurar_estilos(doc: Document) -> None:
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.line_spacing = 1.15
    normal.paragraph_format.space_after = Pt(6)

    for nombre, tam, color, before, after in (
        ("Heading 1", 16, VERDE, 14, 6),
        ("Heading 2", 13, VERDE, 12, 4),
        ("Heading 3", 11.5, MAGENTA, 10, 3),
    ):
        st = doc.styles[nombre]
        st.font.name = "Calibri"
        st.font.size = Pt(tam)
        st.font.bold = True
        st.font.color.rgb = color
        st.paragraph_format.space_before = Pt(before)
        st.paragraph_format.space_after = Pt(after)
        st.paragraph_format.keep_with_next = True


def runs_con_formato(par, texto: str) -> None:
    partes = re.split(r"(\*\*.+?\*\*|\*.+?\*|`.+?`)", texto)
    for parte in partes:
        if not parte:
            continue
        if parte.startswith("**") and parte.endswith("**"):
            r = par.add_run(parte[2:-2]); r.bold = True
        elif parte.startswith("`") and parte.endswith("`"):
            r = par.add_run(parte[1:-1]); r.font.name = "Consolas"
            r.font.size = Pt(9.5); r.font.color.rgb = MAGENTA
        elif parte.startswith("*") and parte.endswith("*"):
            r = par.add_run(parte[1:-1]); r.italic = True
        else:
            par.add_run(parte)


def portada(doc: Document) -> None:
    for _ in range(2):
        doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(PORTADA["institucion"]); r.bold = True; r.font.size = Pt(18); r.font.color.rgb = VERDE
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(PORTADA["carrera"]); r.font.size = Pt(12); r.font.color.rgb = GRIS
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(PORTADA["materia"]); r.font.size = Pt(12); r.font.color.rgb = GRIS
    doc.add_paragraph()

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(PORTADA["titulo"]); r.bold = True; r.font.size = Pt(34); r.font.color.rgb = MAGENTA
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(PORTADA["subtitulo"]); r.font.size = Pt(13); r.italic = True; r.font.color.rgb = VERDE2
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(PORTADA["documento"]); r.bold = True; r.font.size = Pt(12); r.font.color.rgb = VERDE
    doc.add_paragraph()

    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Integrantes"); r.bold = True; r.font.size = Pt(11)
    for nombre in PORTADA["integrantes"]:
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(nombre).font.size = Pt(11)
    doc.add_paragraph()
    for linea in (PORTADA["docente"], PORTADA["fecha"]):
        p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(linea).font.size = Pt(10.5)
    doc.add_paragraph()
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("Proyecto desarrollado en entorno de laboratorio con datos simulados.")
    r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GRIS
    doc.add_page_break()


def tabla(doc: Document, filas: list[list[str]]) -> None:
    filas = [f for f in filas if f]
    if not filas:
        return
    ncols = max(len(f) for f in filas)
    t = doc.add_table(rows=len(filas), cols=ncols)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, fila in enumerate(filas):
        fila_xml = t.rows[i]._tr
        trPr = fila_xml.get_or_add_trPr()
        cant_split = OxmlElement("w:cantSplit")
        trPr.append(cant_split)
        if i == 0:
            header = OxmlElement("w:tblHeader")
            trPr.append(header)
        for j in range(ncols):
            celda = t.cell(i, j)
            texto = fila[j] if j < len(fila) else ""
            celda.text = ""
            par = celda.paragraphs[0]
            par.paragraph_format.space_after = Pt(1)
            runs_con_formato(par, texto)
            for r in par.runs:
                r.font.size = Pt(9)
                if i == 0:
                    r.bold = True
                    r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
            if i == 0:
                sombrear(celda, "2A3C33")
            elif i % 2 == 0:
                sombrear(celda, "EEF0DC")
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def render() -> None:
    doc = Document()
    configurar_estilos(doc)
    sec = doc.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    sec.top_margin = sec.bottom_margin = Cm(2.3)
    sec.left_margin = sec.right_margin = Cm(2.3)
    sec.different_first_page_header_footer = True

    # Pie de página con número
    pie = sec.footer.paragraphs[0]
    pie.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = pie.add_run(PIE_TEXTO)
    r.font.size = Pt(8); r.font.color.rgb = GRIS
    numero_pagina(pie)

    portada(doc)

    lineas = MD.read_text(encoding="utf-8").splitlines()
    i = 0
    en_codigo = False
    codigo: list[str] = []
    while i < len(lineas):
        linea = lineas[i].rstrip()
        if linea.startswith("```"):
            if en_codigo:
                p = doc.add_paragraph()
                p.paragraph_format.left_indent = Cm(0.4)
                r = p.add_run("\n".join(codigo))
                r.font.name = "Consolas"; r.font.size = Pt(9)
                codigo, en_codigo = [], False
            else:
                en_codigo = True
            i += 1
            continue
        if en_codigo:
            codigo.append(linea); i += 1; continue

        if not linea.strip():
            i += 1; continue

        if linea.startswith("# "):
            doc.add_heading(linea[2:].strip(), level=1); i += 1; continue
        if linea.startswith("## "):
            doc.add_heading(linea[3:].strip(), level=2); i += 1; continue
        if linea.startswith("### "):
            doc.add_heading(linea[4:].strip(), level=3); i += 1; continue

        if linea.startswith("|"):
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                fila = [c.strip() for c in lineas[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in fila if c):
                    filas.append(fila)
                i += 1
            tabla(doc, filas)
            continue

        m = re.match(r"!\[(.*?)\]\((.+?)\)", linea.strip())
        if m:
            caption, ruta = m.group(1), m.group(2)
            img = (MD.parent / ruta).resolve()
            if img.exists():
                from PIL import Image
                with Image.open(img) as im:
                    w, h = im.size
                ancho = min(16.4, 12.5 * (w / h))  # limita la altura a ~12.5 cm
                doc.add_picture(str(img), width=Cm(ancho))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
                p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                r = p.add_run(caption); r.italic = True; r.font.size = Pt(9); r.font.color.rgb = GRIS
            i += 1; continue

        if linea.startswith("> "):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.6)
            p.paragraph_format.right_indent = Cm(0.3)
            runs_con_formato(p, linea[2:])
            for r in p.runs:
                r.italic = True
                r.font.color.rgb = VERDE2
            i += 1; continue

        if re.match(r"^[-*] ", linea):
            p = doc.add_paragraph(style="List Bullet")
            p.paragraph_format.space_after = Pt(2)
            runs_con_formato(p, linea[2:])
            i += 1; continue

        if re.match(r"^\d+\. ", linea):
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Cm(0.75)
            p.paragraph_format.first_line_indent = Cm(-0.5)
            p.paragraph_format.space_after = Pt(2)
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            runs_con_formato(p, linea)
            i += 1; continue

        if linea.strip() == "<!-- pagebreak -->":
            doc.add_page_break(); i += 1; continue

        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        runs_con_formato(p, linea)
        i += 1

    doc.save(DOCX)
    print("DOCX generado:", DOCX)


if __name__ == "__main__":
    render()
