#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
motor_entregables_tributaria.py — MOTOR DOCUMENTAL ULAGOS PARA GESTION-TRIBUTARIA-2026
Nivelado con DESARROLLO-Y-GESTION-TERRITORIAL-2026 y PROYECTOS-2026:
  - Comparador de Regimenes LIR (Art. 14 A, Art. 14 D N°3 y Art. 14 D N°8 + Art. 21 / Art. 31).
  - Informe Word institucional ULagos (.docx) reutilizando formato_ulagos.py.
  - Libro Excel con formulas activas (.xlsx) y Presentacion PowerPoint (.pptx) de tono fluido.
  - Empaquetado ZIP oficial limpio (Word + Excel + PPTX, sin apuntes .txt) + cronometro oral.
"""

import io
import os
import random
import zipfile

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
from openpyxl import Workbook
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from pptx import Presentation
from pptx.util import Cm, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

import formato_ulagos as fu

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TPL_DIR = os.path.join(BASE_DIR, "ulagos_tpl")

NAVY = RGBColor(15, 41, 74)
BLUE_ULA = RGBColor(0, 84, 159)
TEAL = RGBColor(15, 118, 110)
SLATE_DK = RGBColor(15, 23, 42)
SLATE_MD = RGBColor(51, 65, 85)
ICE_BG = RGBColor(241, 245, 249)
GREEN_BG = RGBColor(240, 253, 244)
BORDER_GR = RGBColor(203, 213, 225)
WHITE = RGBColor(255, 255, 255)
AMBER = RGBColor(217, 119, 6)


def _fmt_clp(val):
    v = float(val)
    if v < 0:
        return f"-${abs(int(round(v))):,}".replace(",", ".")
    return f"${int(round(v)):,}".replace(",", ".")


def _fmt_dec(val, dec=2):
    return f"{float(val):,.{dec}f}".replace(",", "_").replace(".", ",").replace("_", ".")


def calcular_comparativa_regimenes(
    ingresos_anuales: float,
    gastos_aceptados: float,
    gastos_rechazados: float,
    pct_retiro_socios: float = 50.0,
    tasa_igc_media: float = 20.0,
    tasa_14d3: float = 25.0,
) -> dict:
    base_operacional = max(0.0, float(ingresos_anuales) - float(gastos_aceptados))
    gr = max(0.0, float(gastos_rechazados))
    r_igc = max(0.0, float(tasa_igc_media)) / 100.0
    p_ret = max(0.0, min(100.0, float(pct_retiro_socios))) / 100.0
    t_d3 = float(tasa_14d3) / 100.0

    # 1. Art. 14 A Semi Integrado (27%, credito parcial 65%)
    rli_14a = base_operacional
    idpc_14a = rli_14a * 0.27
    imp_art21_14a = gr * 0.40
    retiro_14a = max(0.0, rli_14a - idpc_14a) * p_ret
    base_igc_14a = retiro_14a / (1.0 - 0.27) if retiro_14a > 0 else 0.0
    igc_neto_14a = (base_igc_14a * r_igc) - (base_igc_14a * 0.27 * 0.65)
    carga_tot_14a = idpc_14a + imp_art21_14a + max(0.0, igc_neto_14a)

    # 2. Art. 14 D N°3 Pro Pyme General (25% / 12,5%, credito 100%)
    rli_14d3 = base_operacional
    idpc_14d3 = rli_14d3 * t_d3
    imp_art21_14d3 = gr * 0.40
    retiro_14d3 = max(0.0, rli_14d3 - idpc_14d3) * p_ret
    base_igc_14d3 = retiro_14d3 / (1.0 - t_d3) if retiro_14d3 > 0 else 0.0
    igc_neto_14d3 = (base_igc_14d3 * r_igc) - (base_igc_14d3 * t_d3)
    carga_tot_14d3 = idpc_14d3 + imp_art21_14d3 + max(0.0, igc_neto_14d3)

    # 3. Art. 14 D N°8 Pro Pyme Transparente (IDPC 0%, 100% directo a socios)
    base_14d8 = base_operacional + gr
    igc_neto_14d8 = base_14d8 * r_igc
    carga_tot_14d8 = igc_neto_14d8

    df = pd.DataFrame([
        {
            "Regimen": "Art. 14 A — Semi Integrado",
            "Tasa IDPC": "27,0%",
            "Credito Socios": "65% (parcial)",
            "Base Imponible ($)": round(rli_14a),
            "IDPC Empresa ($)": round(idpc_14a),
            "Impuesto Art. 21 (40%) ($)": round(imp_art21_14a),
            "IGC Neto Socios ($)": round(igc_neto_14a),
            "Carga Tributaria Total ($)": round(carga_tot_14a),
            "Tasa Efectiva (%)": round((carga_tot_14a / max(base_operacional + gr, 1.0)) * 100.0, 2),
        },
        {
            "Regimen": "Art. 14 D N°3 — Pro Pyme General",
            "Tasa IDPC": f"{tasa_14d3:.1f}%".replace(".", ","),
            "Credito Socios": "100% (integrado)",
            "Base Imponible ($)": round(rli_14d3),
            "IDPC Empresa ($)": round(idpc_14d3),
            "Impuesto Art. 21 (40%) ($)": round(imp_art21_14d3),
            "IGC Neto Socios ($)": round(igc_neto_14d3),
            "Carga Tributaria Total ($)": round(carga_tot_14d3),
            "Tasa Efectiva (%)": round((carga_tot_14d3 / max(base_operacional + gr, 1.0)) * 100.0, 2),
        },
        {
            "Regimen": "Art. 14 D N°8 — Pro Pyme Transparente",
            "Tasa IDPC": "0,0%",
            "Credito Socios": "Tributación directa 100%",
            "Base Imponible ($)": round(base_14d8),
            "IDPC Empresa ($)": 0,
            "Impuesto Art. 21 (40%) ($)": 0,
            "IGC Neto Socios ($)": round(igc_neto_14d8),
            "Carga Tributaria Total ($)": round(carga_tot_14d8),
            "Tasa Efectiva (%)": round((carga_tot_14d8 / max(base_operacional + gr, 1.0)) * 100.0, 2),
        },
    ])
    mejor = df.sort_values("Carga Tributaria Total ($)").iloc[0]
    peor = df.sort_values("Carga Tributaria Total ($)").iloc[-1]
    return {
        "df": df,
        "mejor_regimen": str(mejor["Regimen"]),
        "carga_mejor": int(mejor["Carga Tributaria Total ($)"]),
        "peor_regimen": str(peor["Regimen"]),
        "carga_peor": int(peor["Carga Tributaria Total ($)"]),
        "ahorro_max": int(peor["Carga Tributaria Total ($)"] - mejor["Carga Tributaria Total ($)"]),
        "inputs": {
            "ingresos_anuales": ingresos_anuales,
            "gastos_aceptados": gastos_aceptados,
            "gastos_rechazados": gastos_rechazados,
            "pct_retiro_socios": pct_retiro_socios,
            "tasa_igc_media": tasa_igc_media,
            "tasa_14d3": tasa_14d3,
        },
    }


def exportar_excel_regimenes_tributarios(calc: dict, nombre_caso: str = "Andes Data Analytics SpA") -> bytes:
    wb = Workbook()
    wb.remove(wb.active)
    wb.properties.creator = ""
    wb.properties.lastModifiedBy = ""
    wb.properties.title = f"Seleccion Regimen Tributario - {nombre_caso}"

    fill_tit = PatternFill("solid", fgColor="1E293B")
    fill_hdr = PatternFill("solid", fgColor="334155")
    fill_tot = PatternFill("solid", fgColor="E2E8F0")
    fill_ok = PatternFill("solid", fgColor="DCFCE7")
    fill_wh = PatternFill("solid", fgColor="FFFFFF")

    f_tit = Font(name="Calibri", size=12, bold=True, color="FFFFFF")
    f_sub = Font(name="Calibri", size=10, italic=True, color="334155")
    f_hdr = Font(name="Calibri", size=10, bold=True, color="FFFFFF")
    f_bld = Font(name="Calibri", size=10, bold=True, color="0F172A")
    f_reg = Font(name="Calibri", size=10, color="1E293B")
    borde = Border(
        left=Side(style="thin", color="CBD5E1"), right=Side(style="thin", color="CBD5E1"),
        top=Side(style="thin", color="CBD5E1"), bottom=Side(style="thin", color="CBD5E1"),
    )

    ws = wb.create_sheet("Comparativa Regimenes LIR")
    ws.merge_cells("A1:E1")
    ws["A1"] = f"ANALISIS Y SELECCION DE REGIMEN TRIBUTARIO (LIR) — {nombre_caso.upper()}"
    ws["A1"].fill, ws["A1"].font = fill_tit, f_tit
    ws.row_dimensions[1].height = 25

    ws.merge_cells("A2:E2")
    ws["A2"] = "Comparativa con formulas activas: Art. 14 A (Semi Integrado) vs. Art. 14 D N°3 (Pro Pyme General) vs. Art. 14 D N°8 (Transparente)"
    ws["A2"].font = f_sub

    inp = calc["inputs"]
    params = [
        ("Ingresos Percibidos / Devengados Anuales ($)", inp["ingresos_anuales"], '$#,##0'),
        ("Gastos Necesarios Aceptados Art. 31 LIR ($)", inp["gastos_aceptados"], '$#,##0'),
        ("Gastos Rechazados Art. 21 LIR ($)", inp["gastos_rechazados"], '$#,##0'),
        ("Porcentaje de Retiro de Utilidades por Socios", inp["pct_retiro_socios"] / 100.0, "0.0%"),
        ("Tasa Media Global Complementario Socios (IGC)", inp["tasa_igc_media"] / 100.0, "0.0%"),
        ("Tasa IDPC Pro Pyme General (14 D N°3)", inp["tasa_14d3"] / 100.0, "0.0%"),
    ]
    ws.cell(4, 1, "Parametro Base del Caso").fill = fill_hdr
    ws.cell(4, 1).font = f_hdr
    ws.cell(4, 2, "Valor Editable").fill = fill_hdr
    ws.cell(4, 2).font = f_hdr
    for i, (lbl, val, nf) in enumerate(params, start=5):
        c1, c2 = ws.cell(i, 1, lbl), ws.cell(i, 2, val)
        c1.font, c2.font = f_bld, f_reg
        c1.border, c2.border = borde, borde
        c2.number_format = nf
        c2.alignment = Alignment(horizontal="right")

    hdrs = ["Concepto Tributario", "Art. 14 A (Semi Integrado)", "Art. 14 D N°3 (Pro Pyme Gral.)", "Art. 14 D N°8 (Transparente)", "Criterio Legal LIR"]
    for c_i, h in enumerate(hdrs, start=1):
        ch = ws.cell(12, c_i, h)
        ch.fill, ch.font, ch.border = fill_hdr, f_hdr, borde
        ch.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[12].height = 26

    filas_mod = [
        ("Base Imponible Operacional ($)", "=MAX(0,$B$5-$B$6)", "=MAX(0,$B$5-$B$6)", "=MAX(0,$B$5-$B$6)+$B$7", "Art. 29-33 / Art. 14 D LIR"),
        ("Tasa IDPC Empresa", 0.27, "=$B$10", 0.0, "14A 27% | 14D3 25%/12,5% | 14D8 0%"),
        ("Impuesto Primera Categoria (IDPC) ($)", "=ROUND(B13*B14,0)", "=ROUND(C13*C14,0)", "=0", "Tributacion a nivel empresa"),
        ("Impuesto Unico Art. 21 inc. 1° (40%) ($)", "=ROUND($B$7*0.4,0)", "=ROUND($B$7*0.4,0)", "=0", "Gasto rechazado no atribuido"),
        ("Utilidad Liquida Disponible para Retiro ($)", "=MAX(0,B13-B15)", "=MAX(0,C13-C15)", "=D13", "Base para retiros / asignacion"),
        ("Retiro / Asignacion Efectiva a Socios ($)", "=ROUND(B17*$B$8,0)", "=ROUND(C17*$B$8,0)", "=D13", "En 14D8 se asigna el 100%"),
        ("IGC Neto a Pagar / (Devolucion) Socios ($)", "=ROUND((B18/(1-B14))*$B$9-(B18/(1-B14))*B14*0.65,0)", "=ROUND((C18/(1-C14))*$B$9-(C18/(1-C14))*C14,0)", "=ROUND(D18*$B$9,0)", "14A credito 65% | 14D3 100%"),
        ("CARGA TRIBUTARIA TOTAL COMBINADA ($)", "=B15+B16+MAX(0,B19)", "=C15+C16+MAX(0,C19)", "=MAX(0,D19)", "Empresa + Socios (flujo caja)"),
        ("Tasa Efectiva sobre Resultado Real (%)", "=IF(($B$5-$B$6+$B$7)>0,B20/($B$5-$B$6+$B$7),0)", "=IF(($B$5-$B$6+$B$7)>0,C20/($B$5-$B$6+$B$7),0)", "=IF(($B$5-$B$6+$B$7)>0,D20/($B$5-$B$6+$B$7),0)", "Indicador de eficiencia fiscal"),
    ]
    for off, (con, f_b, f_c, f_d, crit) in enumerate(filas_mod, start=13):
        es_tot = off in (20, 21)
        for ci, v in enumerate([con, f_b, f_c, f_d, crit], start=1):
            cel = ws.cell(off, ci, v)
            cel.border = borde
            cel.font = f_bld if (es_tot or ci == 1) else f_reg
            cel.fill = fill_ok if off == 20 else (fill_tot if es_tot else fill_wh)
            if ci in (2, 3, 4):
                cel.alignment = Alignment(horizontal="right", vertical="center")
                cel.number_format = "0.00%" if off in (14, 21) else '$#,##0;-$#,##0;"$0"'
            else:
                cel.alignment = Alignment(horizontal="left", vertical="center")

    for idx_c, w in [(1, 44), (2, 24), (3, 25), (4, 24), (5, 34)]:
        ws.column_dimensions[get_column_letter(idx_c)].width = w

    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    return buf.getvalue()


def generar_informe_word_tributaria(calc: dict, nombre_caso: str, integrantes: list, docente: str) -> bytes:
    inp = calc["inputs"]
    doc, _ = fu.crear_documento_ulagos(
        titulo=f"Informe de Selección de Régimen Tributario: {nombre_caso}",
        subtitulo="Análisis comparado de los regímenes Art. 14 A, Art. 14 D N°3 y Art. 14 D N°8 de la Ley sobre Impuesto a la Renta",
        asignatura="Gestión Tributaria para la Toma de Decisiones",
        docente=docente,
        integrantes=integrantes,
        ciudad_fecha="Osorno, diciembre de 2026",
    )

    fu.agregar_titulo(doc, "1. Resumen ejecutivo y recomendación", nivel=1)
    fu.agregar_parrafo(
        doc,
        f"Este informe evalúa la conveniencia tributaria y financiera de los tres regímenes vigentes de la Ley sobre Impuesto a la Renta para {nombre_caso}, "
        f"considerando ingresos anuales por {_fmt_clp(inp['ingresos_anuales'])}, gastos necesarios aceptados (Art. 31 LIR) por {_fmt_clp(inp['gastos_aceptados'])} "
        f"y gastos rechazados (Art. 21 LIR) por {_fmt_clp(inp['gastos_rechazados'])}. Con una política de retiros del {_fmt_dec(inp['pct_retiro_socios'],1)}% y "
        f"una tasa media de Impuesto Global Complementario de {_fmt_dec(inp['tasa_igc_media'],1)}%, la alternativa de menor carga combinada es {calc['mejor_regimen']} "
        f"con {_fmt_clp(calc['carga_mejor'])}, logrando un ahorro estimado de {_fmt_clp(calc['ahorro_max'])} frente a {calc['peor_regimen']}."
    )

    fu.agregar_titulo(doc, "2. Cuadro comparativo de carga tributaria (Empresa + Socios)", nivel=1)
    df = calc["df"]
    enc = ["Régimen Tributario", "Tasa IDPC", "Crédito Socios", "IDPC Empresa", "Art. 21 (40%)", "IGC Neto Socios", "Carga Total", "Tasa Ef."]
    filas = [
        [
            r["Regimen"], r["Tasa IDPC"], r["Credito Socios"],
            _fmt_clp(r["IDPC Empresa ($)"]), _fmt_clp(r["Impuesto Art. 21 (40%) ($)"]),
            _fmt_clp(r["IGC Neto Socios ($)"]), _fmt_clp(r["Carga Tributaria Total ($)"]),
            f"{_fmt_dec(r['Tasa Efectiva (%)'],2)}%",
        ]
        for _, r in df.iterrows()
    ]
    fu.agregar_tabla(doc, enc, filas, col_izq=(0, 2), fuente_pt=8.0)

    fu.agregar_titulo(doc, "3. Análisis normativo y gestión de riesgos (Art. 31 y Art. 21 LIR)", nivel=1)
    fu.agregar_vinetas(doc, [
        "Gastos necesarios (Art. 31 LIR): solo son deducibles los desembolsos con aptitud de generar renta en el mismo o futuros ejercicios, vinculados al giro y acreditados fehacientemente ante el SII.",
        "Gastos rechazados (Art. 21 LIR): los desembolsos sin respaldo o ajenos al giro soportan el impuesto único del 40% en 14 A y 14 D N°3, encareciendo fuertemente la tasa efectiva.",
        "Integración del crédito: en Art. 14 A el socio debe restituir el 35% del crédito IDPC (imputa 65%), en 14 D N°3 el crédito es 100% integrado y en 14 D N°8 se libera caja a nivel empresa tributando todo en cabeza de los socios.",
        "Control mensual de IVA (DL N° 825): conciliar RCV con Formulario 29, excluir vehículos Art. 23 N°4 y revisar la calificación de servicios afectos o exentos bajo la Ley N° 21.420.",
    ])

    fu.agregar_bibliografia_apa(doc, [
        ("Ministerio de Hacienda. (1974). ", "Decreto Ley N° 824: Ley sobre Impuesto a la Renta (Arts. 14, 21 y 31)", ". Diario Oficial de la República de Chile."),
        ("Ministerio de Hacienda. (1974). ", "Decreto Ley N° 825: Ley sobre Impuesto a las Ventas y Servicios", ". Diario Oficial de la República de Chile."),
        ("Servicio de Impuestos Internos [SII]. (2020). ", "Ley N° 21.210 de Modernización Tributaria y Circulares sobre Regímenes Pro Pyme", ". Gobierno de Chile."),
        ("Servicio de Impuestos Internos [SII]. (2024). ", "Ley N° 21.713 sobre Cumplimiento de las Obligaciones Tributarias y PGCT 2026", ". Gobierno de Chile."),
    ])

    return fu.exportar_docx_bytes(
        doc,
        autor=", ".join(integrantes),
        titulo=f"Informe de Selección de Régimen Tributario - {nombre_caso}",
    )


def _detectar_ppt_ulagos():
    os.makedirs(TPL_DIR, exist_ok=True)
    for carpeta in (BASE_DIR, TPL_DIR):
        if os.path.isdir(carpeta):
            cands = [f for f in sorted(os.listdir(carpeta)) if f.lower().endswith(".pptx") and ("plantilla" in f.lower() or "blanco" in f.lower() or "ulagos" in f.lower())]
            if cands:
                return os.path.join(carpeta, cands[0])
    return None


def generar_pptx_tributaria(calc: dict, nombre_caso: str, integrantes: list, docente: str) -> bytes:
    tpl = _detectar_ppt_ulagos()
    usa_tpl = bool(tpl and os.path.exists(tpl))
    if usa_tpl:
        prs = Presentation(tpl)
        while len(prs.slides) > 1:
            sldId = prs.slides._sldIdLst[-1]
            prs.part.drop_rel(sldId.rId)
            prs.slides._sldIdLst.remove(sldId)
        s1 = prs.slides[0]
        for sh in list(s1.shapes):
            sh._element.getparent().remove(sh._element)
        lay_blank = prs.slide_layouts[6] if len(prs.slide_layouts) > 6 else prs.slide_layouts[-1]
    else:
        prs = Presentation()
        prs.slide_width = Cm(25.4)
        prs.slide_height = Cm(14.287)
        s1 = prs.slides.add_slide(prs.slide_layouts[6])
        lay_blank = prs.slide_layouts[6]

    cp = prs.core_properties
    cp.author = ", ".join(integrantes)
    cp.last_modified_by = ", ".join(integrantes)
    cp.title = f"Selección de Régimen Tributario - {nombre_caso}"
    cp.comments = ""

    W, H = prs.slide_width.cm, prs.slide_height.cm

    def _rect(sl, x, y, w, h, fill_c, line_c=None, lp=1.0, rd=False):
        sh = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if rd else MSO_SHAPE.RECTANGLE, Cm(x), Cm(y), Cm(w), Cm(h))
        if rd:
            try:
                sh.adjustments[0] = 0.04
            except Exception:
                pass
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill_c
        if line_c is None:
            sh.line.fill.background()
        else:
            sh.line.color.rgb = line_c
            sh.line.width = Pt(lp)
        return sh

    def _txt(sl, x, y, w, h, lines, sz=11, bold=False, col=SLATE_DK, align=PP_ALIGN.LEFT, bullet=False, sa=4):
        tb = sl.shapes.add_textbox(Cm(x), Cm(y), Cm(w), Cm(h))
        tf = tb.text_frame
        tf.word_wrap = True
        for i, t in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            p.space_after = Pt(sa)
            r = p.add_run()
            r.text = (f"• {t}" if bullet else str(t))
            r.font.name = "Calibri"
            r.font.size = Pt(sz)
            r.font.bold = bold
            r.font.color.rgb = col
        return tb

    def _nueva(sub, tit, nota=""):
        sl = prs.slides.add_slide(lay_blank)
        for sh in list(sl.shapes):
            sh._element.getparent().remove(sh._element)
        if not usa_tpl:
            _rect(sl, 0, 0, W, H, WHITE)
            _rect(sl, 0, 0, 0.75, H, BLUE_ULA)
        _txt(sl, 1.5, 0.30, 22.5, 0.48, [sub], sz=10, bold=True, col=BLUE_ULA, sa=0)
        _txt(sl, 1.5, 0.80, 22.8, 0.92, [tit], sz=15, bold=True, col=NAVY, sa=0)
        _rect(sl, 1.5, 1.82, 22.8, 0.08, AMBER)
        if nota:
            try:
                sl.notes_slide.notes_text_frame.text = nota
            except Exception:
                pass
        return sl

    if not usa_tpl:
        _rect(s1, 0, 0, W, H, WHITE)
        _rect(s1, 0, 0, 1.1, H, BLUE_ULA)
    _rect(s1, 4.2, 1.7, 19.6, 0.12, BLUE_ULA)
    _txt(s1, 4.2, 2.0, 19.6, 0.75, ["Ingeniería Comercial  |  Gestión Tributaria para la Toma de Decisiones"], sz=12, bold=True, col=BLUE_ULA)
    _txt(s1, 4.2, 3.0, 19.6, 3.0, [f"Selección de Régimen Tributario: {nombre_caso}"], sz=25, bold=True, col=NAVY)
    _txt(s1, 4.2, 6.2, 19.6, 1.5, ["Evaluación comparada Art. 14 A, Art. 14 D N°3 y Art. 14 D N°8 (LIR) con gestión de riesgos fiscales y flujo de caja"], sz=13, col=SLATE_MD)
    _rect(s1, 4.2, 8.6, 19.6, 2.5, ICE_BG, line_c=BORDER_GR, lp=0.9, rd=True)
    _txt(s1, 4.6, 8.9, 18.8, 2.0, [f"Integrantes: {', '.join(integrantes)}", f"Docente: {docente}   |   Universidad de Los Lagos, Campus Osorno   |   Diciembre de 2026"], sz=12, bold=True, col=SLATE_DK, sa=6)

    inp = calc["inputs"]
    df = calc["df"]

    sl2 = _nueva("1. Contexto y Supuestos Base", f"Estructura financiera y tributaria de {nombre_caso}", "Presentar base de ingresos, gastos necesarios y política de retiros.")
    _rect(sl2, 1.5, 2.3, 22.8, 10.8, ICE_BG, line_c=BORDER_GR, lp=0.9, rd=True)
    _txt(sl2, 2.0, 2.7, 21.8, 9.8, [
        f"La empresa registra ingresos anuales de {_fmt_clp(inp['ingresos_anuales'])} y gastos necesarios aceptados (Art. 31 LIR) por {_fmt_clp(inp['gastos_aceptados'])}, dejando una base operacional de {_fmt_clp(max(0.0, inp['ingresos_anuales'] - inp['gastos_aceptados']))}.",
        f"Se identifican gastos rechazados (Art. 21 LIR) por {_fmt_clp(inp['gastos_rechazados'])}, partida crítica porque gatilla una tasa punitiva de 40% en los regímenes empresariales con contabilidad completa o Pro Pyme General.",
        f"Los propietarios proyectan retirar el {_fmt_dec(inp['pct_retiro_socios'],1)}% de las utilidades disponibles y enfrentan una tasa media de Impuesto Global Complementario de {_fmt_dec(inp['tasa_igc_media'],1)}%.",
        "La decisión tributaria se evalúa midiendo la carga combinada real (empresa más socios) y el resguardo de liquidez para reinversión.",
    ], sz=12.2, bullet=True, sa=12)

    sl3 = _nueva("2. Análisis Comparado de Regímenes LIR", "Comparación cuantitativa: Art. 14 A vs. Art. 14 D N°3 vs. Art. 14 D N°8", "Leer las diferencias entre carga empresarial, crédito de socios y tasa efectiva.")
    for i_r, (_, row) in enumerate(df.iterrows()):
        xx = 1.5 + i_r * 7.7
        es_opt = row["Regimen"] == calc["mejor_regimen"]
        _rect(sl3, xx, 2.3, 7.35, 10.9, GREEN_BG if es_opt else WHITE, line_c=TEAL if es_opt else BORDER_GR, lp=1.4 if es_opt else 0.9, rd=True)
        _rect(sl3, xx, 2.3, 7.35, 1.25, TEAL if es_opt else BLUE_ULA)
        _txt(sl3, xx + 0.2, 2.48, 6.95, 0.95, [row["Regimen"]], sz=11.0, bold=True, col=WHITE)
        _txt(sl3, xx + 0.25, 3.8, 6.85, 9.1, [
            f"Tasa IDPC empresa: {row['Tasa IDPC']} ({row['Credito Socios']}).",
            f"Base imponible: {_fmt_clp(row['Base Imponible ($)'])}.",
            f"IDPC empresa: {_fmt_clp(row['IDPC Empresa ($)'])}.",
            f"Impuesto Art. 21 (40%): {_fmt_clp(row['Impuesto Art. 21 (40%) ($)'])}.",
            f"IGC neto socios: {_fmt_clp(row['IGC Neto Socios ($)'])}.",
            f"Carga total combinada: {_fmt_clp(row['Carga Tributaria Total ($)'])} (tasa efectiva {_fmt_dec(row['Tasa Efectiva (%)'],2)}%).",
        ], sz=10.3, bullet=True, sa=7)

    sl4 = _nueva("3. Recomendación Estratégica y Plan de Cumplimiento", f"Régimen óptimo recomendado: {calc['mejor_regimen']}", "Cerrar con el ahorro estimado y controles preventivos ante el SII.")
    _rect(sl4, 1.5, 2.3, 22.8, 10.9, GREEN_BG, line_c=TEAL, lp=1.2, rd=True)
    _txt(sl4, 2.0, 2.75, 21.8, 9.8, [
        f"1. Selección fundamentada: optar por {calc['mejor_regimen']} reduce la carga tributaria combinada a {_fmt_clp(calc['carga_mejor'])}, generando un ahorro neto de {_fmt_clp(calc['ahorro_max'])} frente a {calc['peor_regimen']}.",
        "2. Control de gastos Art. 31 / Art. 21 LIR: implementar respaldo documental estricto (contratos, DTE y vínculo al giro) para eliminar gastos rechazados y evitar la multa del 40%.",
        "3. Cumplimiento mensual de IVA (DL N° 825): conciliar RCV con Formulario 29, aplicar proporcionalidad acumulada si existen servicios exentos y excluir automóviles del Art. 23 N°4.",
        "4. Revisión anual de topes de ingresos (75.000 UF en 14 D) y política de retiros antes del cierre de cada ejercicio comercial.",
    ], sz=12.0, bullet=False, sa=12)

    buf = io.BytesIO()
    prs.save(buf)
    buf.seek(0)
    return buf.getvalue()


def generar_zip_oficial_tributaria(calc: dict, nombre_caso: str, integrantes: list, docente: str) -> bytes:
    slug = nombre_caso.strip().replace(" ", "_")
    carpeta = f"Entrega_Tributaria_{slug}"
    b_docx = generar_informe_word_tributaria(calc, nombre_caso, integrantes, docente)
    b_xlsx = exportar_excel_regimenes_tributarios(calc, nombre_caso)
    b_pptx = generar_pptx_tributaria(calc, nombre_caso, integrantes, docente)

    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.writestr(f"{carpeta}/Informe_Regimen_Tributario_{slug}.docx", b_docx)
        zf.writestr(f"{carpeta}/Comparativa_Regimenes_{slug}.xlsx", b_xlsx)
        zf.writestr(f"{carpeta}/Presentacion_Regimen_Tributario_{slug}.pptx", b_pptx)
    buf.seek(0)
    return buf.getvalue()


def renderizar_modulo_entregables_tributaria():
    st.markdown("<div class='sec-header'>7. GENERADOR DE ENTREGABLES ULAGOS (WORD + EXCEL + PPTX + ZIP) Y DEFENSA ORAL</div>", unsafe_allow_html=True)
    st.caption("Motor documental nivelado con Territorial y Proyectos: genera el pack oficial limpio (sin apuntes .txt en el ZIP) para Selección de Régimen Tributario (RA3).")

    t1, t2 = st.tabs([
        "1. Simulador de Regímenes (14A / 14D3 / 14D8) y Pack Oficial (.ZIP)",
        "2. Ensayo de Presentación Oral y Preguntas de Comisión",
    ])

    with t1:
        c1, c2, c3 = st.columns(3)
        nombre_caso = c1.text_input("Nombre empresa / caso:", value="Andes Data Analytics SpA", key="tr_ent_caso")
        integ_txt = c2.text_input("Integrantes (separados por coma):", value="Mauricio Vargas, Carlos Benavides", key="tr_ent_int")
        docente = c3.text_input("Docente:", value="Richard Arnoldo Villanueva Soto", key="tr_ent_doc")

        c4, c5, c6 = st.columns(3)
        ingresos = c4.number_input("Ingresos anuales ($ CLP):", min_value=0, value=180000000, step=5000000, key="tr_ent_ing")
        gastos_ac = c5.number_input("Gastos aceptados Art. 31 ($ CLP):", min_value=0, value=110000000, step=5000000, key="tr_ent_gac")
        gastos_re = c6.number_input("Gastos rechazados Art. 21 ($ CLP):", min_value=0, value=5000000, step=1000000, key="tr_ent_gre")

        c7, c8, c9 = st.columns(3)
        pct_ret = c7.slider("% Retiro de utilidades por socios:", 0, 100, 50, 5, key="tr_ent_ret")
        tasa_igc = c8.slider("Tasa media IGC de socios (%):", 0.0, 40.0, 18.0, 1.0, key="tr_ent_igc")
        tasa_d3 = c9.radio("Tasa IDPC 14 D N°3:", [12.5, 25.0], index=1, horizontal=True, key="tr_ent_d3")

        calc = calcular_comparativa_regimenes(ingresos, gastos_ac, gastos_re, pct_ret, tasa_igc, tasa_d3)
        integrantes = [x.strip() for x in integ_txt.split(",") if x.strip()]

        k1, k2, k3 = st.columns(3)
        k1.metric("Régimen Óptimo Sugerido", calc["mejor_regimen"].split("—")[0].strip(), calc["mejor_regimen"].split("—")[-1].strip())
        k2.metric("Carga Tributaria Mínima", _fmt_clp(calc["carga_mejor"]))
        k3.metric("Ahorro vs. Opción Más Cara", _fmt_clp(calc["ahorro_max"]))

        st.dataframe(calc["df"], use_container_width=True, hide_index=True)

        if st.button("GENERAR PACK OFICIAL ULAGOS (.ZIP: WORD + EXCEL + PPTX)", type="primary", use_container_width=True, key="btn_gen_zip_trib"):
            with st.spinner("Compilando Informe Word ULagos, Excel con fórmulas vivas y PPTX oficial..."):
                st.session_state["trib_zip_bytes"] = generar_zip_oficial_tributaria(calc, nombre_caso, integrantes, docente)
                st.session_state["trib_zip_name"] = f"Entrega_Tributaria_{nombre_caso.strip().replace(' ', '_')}.zip"
            st.success("Pack oficial generado (Word + Excel + PPTX, 0 archivos .txt de apuntes).")

        if "trib_zip_bytes" in st.session_state:
            st.download_button(
                f"DESCARGAR {st.session_state['trib_zip_name']}",
                data=st.session_state["trib_zip_bytes"],
                file_name=st.session_state["trib_zip_name"],
                mime="application/zip",
                use_container_width=True,
                key="dl_trib_zip",
            )

    with t2:
        st.markdown("**Cronómetro de Presentación Oral (8:00 con alerta)**")
        components.html(
            """
            <div style="font-family:Arial,sans-serif;background:#FFFFFF;border:1px solid #CBD5E1;border-radius:8px;padding:12px 16px;display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:12px;">
              <div>
                <div style="font-size:11px;font-weight:700;color:#475569;text-transform:uppercase;">Tiempo restante presentación oral</div>
                <div id="tmr_t" style="font-size:32px;font-weight:800;color:#0F172A;font-family:Consolas,monospace;">08:00</div>
              </div>
              <div style="display:flex;gap:8px;">
                <button onclick="iniT()" style="background:#1D4ED8;color:#fff;border:none;padding:8px 14px;border-radius:6px;font-weight:700;cursor:pointer;">Iniciar</button>
                <button onclick="pauT()" style="background:#475569;color:#fff;border:none;padding:8px 14px;border-radius:6px;font-weight:700;cursor:pointer;">Pausar</button>
                <button onclick="reiT()" style="background:#E2E8F0;color:#0F172A;border:1px solid #CBD5E1;padding:8px 14px;border-radius:6px;font-weight:700;cursor:pointer;">Reiniciar</button>
              </div>
            </div>
            <script>
              let segT = 480, ivT = null;
              function pinT() {
                const m = String(Math.floor(segT / 60)).padStart(2, "0");
                const s = String(segT % 60).padStart(2, "0");
                const el = document.getElementById("tmr_t");
                el.textContent = m + ":" + s;
                el.style.color = segT <= 60 ? "#DC2626" : (segT <= 120 ? "#D97706" : "#0F172A");
              }
              function iniT() { if (ivT) return; ivT = setInterval(() => { if (segT > 0) { segT--; pinT(); if (segT === 0) pauT(); } }, 1000); }
              function pauT() { if (ivT) { clearInterval(ivT); ivT = null; } }
              function reiT() { pauT(); segT = 480; pinT(); }
              pinT();
            </script>
            """,
            height=96,
        )
        preguntas = [
            ("1) ¿Cuál es la diferencia práctica entre 14 A y 14 D N°3 al retirar utilidades?",
             "En 14 A (Semi Integrado) la empresa paga 27% y el socio solo puede imputar el 65% como crédito (restituye 35%); en 14 D N°3 (Pro Pyme General) la tasa es 25% (o 12,5% transitoria) y el crédito es 100% integrado."),
            ("2) ¿Cuándo conviene 14 D N°8 (Pro Pyme Transparente) frente a 14 D N°3?",
             "Conviene cuando los socios están en tramos bajos de Global Complementario (bajo 25%) y la empresa necesita liberar caja al no pagar IDPC, siempre que los propietarios sean solo contribuyentes de impuestos finales."),
            ("3) ¿Por qué un gasto rechazado del Art. 21 LIR cambia tanto la decisión?",
             "Porque en 14 A y 14 D N°3 el gasto rechazado no atribuido paga un impuesto único del 40% sobre su monto, penalizando severamente la falta de respaldo documental."),
            ("4) ¿Qué requisitos debe cumplir un gasto para ser aceptado bajo el Art. 31 LIR?",
             "Tener aptitud de generar renta en el mismo o futuros ejercicios, vincularse con el interés, desarrollo o mantención del giro, estar pagado o adeudado y acreditarse fehacientemente ante el SII."),
        ]
        if "idx_preg_trib" not in st.session_state:
            st.session_state.idx_preg_trib = 0
        cb1, cb2 = st.columns([1.0, 2.2])
        if cb1.button("Sortear pregunta al azar", use_container_width=True, key="btn_sort_trib"):
            st.session_state.idx_preg_trib = random.randrange(len(preguntas))
        idx = cb2.selectbox("Pregunta de comisión:", list(range(len(preguntas))), index=st.session_state.idx_preg_trib, format_func=lambda i: preguntas[i][0], key="sel_preg_trib")
        st.session_state.idx_preg_trib = idx
        st.info(preguntas[idx][0])
        with st.expander("Ver respuesta técnica sugerida"):
            st.write(preguntas[idx][1])
