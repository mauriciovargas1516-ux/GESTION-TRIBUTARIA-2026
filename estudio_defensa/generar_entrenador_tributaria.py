#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import io
import os
import sys
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import motor_entrenador_visual as mev


def build_charts():
    def _f2b(fig):
        buf = io.BytesIO()
        fig.savefig(buf, format="png", dpi=180, bbox_inches="tight", facecolor="white")
        plt.close(fig)
        return mev.imagen_a_b64(buf.getvalue(), max_w=1050)

    ch = {}
    fig, ax = plt.subplots(figsize=(8.6, 4.1))
    cats = ["Ingresos\nAnuales", "Gastos Aceptados\n(Art. 31 LIR)", "Base Operacional\n(RLI)", "Gasto Rechazado\n(Art. 21)", "Castigo 40%\n(Art. 21 inc. 1°)"]
    vals = [180, 110, 70, 5, 2]
    bars = ax.bar(cats, vals, color=["#1D4ED8", "#0F766E", "#0284C7", "#D97706", "#DC2626"], edgecolor="#0F172A", lw=0.6, width=0.55)
    for b, v in zip(bars, vals):
        ax.text(b.get_x()+b.get_width()/2, v+3, f"${v} MM", ha="center", va="bottom", fontsize=9.5, fontweight="bold")
    ax.set_ylim(0, 210); ax.set_ylabel("Millones de pesos ($ CLP)", fontweight="bold")
    ax.set_title("Depuración de Base Imponible: Art. 31 vs. Impuesto Único 40% Art. 21 LIR", fontweight="bold", color="#0F294A")
    ax.grid(axis="y", ls=":", alpha=0.5)
    ch[2] = _f2b(fig)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(9.2, 4.0))
    regs = ["Art. 14 A\n(Semi Int.)", "Art. 14 D N°3\n(Pro Pyme Gral.)", "Art. 14 D N°8\n(Transparente)"]
    b1 = ax1.bar(regs, [27, 25, 0], color=["#DC2626", "#1D4ED8", "#0F766E"], edgecolor="#0F172A", lw=0.6, width=0.5)
    for b, v in zip(b1, [27, 25, 0]): ax1.text(b.get_x()+b.get_width()/2, v+0.8, f"{v}%", ha="center", fontweight="bold")
    ax1.set_ylim(0, 33); ax1.set_title("Tasa IDPC Nivel Empresa (%)", fontweight="bold", color="#0F294A"); ax1.grid(axis="y", ls=":", alpha=0.5)
    b2 = ax2.bar(regs, [65, 100, 100], color=["#D97706", "#059669", "#0F766E"], edgecolor="#0F172A", lw=0.6, width=0.5)
    for b, v, lbl in zip(b2, [65, 100, 100], ["65%\n(Restit. 35%)", "100%\n(Integrado)", "100% Directo\na IGC Socios"]):
        ax2.text(b.get_x()+b.get_width()/2, v+2.5, lbl, ha="center", fontsize=8.5, fontweight="bold")
    ax2.set_ylim(0, 122); ax2.set_title("Integración / Crédito a Socios (%)", fontweight="bold", color="#0F294A"); ax2.grid(axis="y", ls=":", alpha=0.5)
    fig.tight_layout()
    ch[3] = _f2b(fig); ch[4] = ch[3]

    fig, ax = plt.subplots(figsize=(8.8, 4.1))
    regs_s = ["Art. 14 A\n(Semi Integrado)", "Art. 14 D N°3\n(Pro Pyme Gral.)", "Art. 14 D N°8\n(Transparente)"]
    idpc_v, art21_v, igc_v = np.array([18.90, 17.50, 0.0]), np.array([2.0, 2.0, 0.0]), np.array([0.16, 0.0, 13.50])
    x = np.arange(3)
    ax.bar(x, idpc_v, width=0.48, label="IDPC Empresa", color="#1D4ED8")
    ax.bar(x, art21_v, width=0.48, bottom=idpc_v, label="Impuesto Art. 21 (40%)", color="#DC2626")
    ax.bar(x, igc_v, width=0.48, bottom=idpc_v+art21_v, label="IGC Neto Socios", color="#0F766E")
    for xi, tot in zip(x, idpc_v+art21_v+igc_v): ax.text(xi, tot+0.5, f"${tot:.2f} MM", ha="center", fontweight="bold", fontsize=10, color="#0F294A")
    ax.set_xticks(x); ax.set_xticklabels(regs_s, fontweight="bold"); ax.set_ylim(0, 25)
    ax.set_ylabel("Carga Tributaria Total ($ MM CLP)", fontweight="bold")
    ax.set_title("Carga Combinada (Empresa + Socios) · Ahorro 14 D8 vs 14 A: $7,56 MM", fontweight="bold", color="#0F294A")
    ax.legend(loc="upper right", fontsize=8.5); ax.grid(axis="y", ls=":", alpha=0.5)
    ch[5] = _f2b(fig)

    igc_r = np.linspace(0, 40, 41)
    c_14a = 18.9 + 2.0 + np.maximum(0, (((70-18.9)*0.5)/0.73)*(igc_r/100 - 0.27*0.65))
    c_14d3 = 17.5 + 2.0 + np.maximum(0, (((70-17.5)*0.5)/0.75)*(igc_r/100 - 0.25))
    c_14d8 = 75.0 * (igc_r / 100.0)
    fig, ax = plt.subplots(figsize=(8.8, 4.1))
    ax.plot(igc_r, c_14a, lw=2.5, color="#DC2626", label="Art. 14 A (Semi Integrado 27%)")
    ax.plot(igc_r, c_14d3, lw=2.5, color="#1D4ED8", label="Art. 14 D N°3 (Pro Pyme Gral. 25%)")
    ax.plot(igc_r, c_14d8, lw=2.8, color="#0F766E", label="Art. 14 D N°8 (Transparente 0% IDPC)")
    ax.axvline(26.0, color="#D97706", ls="--", lw=1.6)
    ax.text(26.6, 8.5, "Punto de cruce (~26% IGC)\nIzquierda: conviene 14 D N°8\nDerecha: conviene 14 D N°3", fontsize=8.3, fontweight="bold", color="#92400E", bbox=dict(boxstyle="round,pad=0.35", fc="#FFFBEB", ec="#F59E0B"))
    ax.set_xlabel("Tasa Media Global Complementario Socios (%)", fontweight="bold")
    ax.set_ylabel("Carga Combinada ($ MM CLP)", fontweight="bold")
    ax.set_title("Regla de Oro: ¿14 D N°8 o 14 D N°3 según el Tramo IGC de los Socios?", fontweight="bold", color="#0F294A")
    ax.legend(loc="upper left", fontsize=8.3); ax.grid(ls=":", alpha=0.5)
    ch[6] = _f2b(fig)

    fig, ax = plt.subplots(figsize=(8.8, 4.0))
    items = ["Restitución IVA\nCrédito (19%)", "Gasto Rechazado\nArt. 21 (40%)", "Multa Penal Mín.\nArt. 97 N°4 (50%)", "Multa Penal Máx.\nArt. 97 N°4 (400%)"]
    vals_f = [9.5, 20.0, 4.75, 38.0]
    bars = ax.barh(items[::-1], vals_f[::-1], color=["#DC2626", "#D97706", "#1D4ED8", "#0F766E"], edgecolor="#0F172A", lw=0.6)
    for b, v in zip(bars, vals_f[::-1]): ax.text(v+0.8, b.get_y()+b.get_height()/2, f"${v:.2f} MM", va="center", fontweight="bold", fontsize=9.2)
    ax.set_xlim(0, 46); ax.set_xlabel("Impacto Financiero ($ MM CLP sobre $50 MM netos falsos)", fontweight="bold")
    ax.set_title("Riesgo Art. 97 N°4 CT (Facturas Falsas): IVA + Renta + Multa Penal", fontweight="bold", color="#0F294A")
    ax.grid(axis="x", ls=":", alpha=0.5)
    ch[7] = _f2b(fig)
    return ch


def main():
    ch = build_charts()
    slides = [
      {"n":1,"who":"Mauricio","sec":45,"img":"","etq":"Lámina 1 · Encuadre","tit":"Selección de Régimen Tributario para la Toma de Decisiones",
       "mini_html":"<div class='mini-grid g1'><div class='mbox accent'><b>Gestión Tributaria 2026 — ULagos</b><br>Evaluación comparada Art. 14 A · Art. 14 D N°3 · Art. 14 D N°8 (LIR)<br>Carga Combinada (Empresa + Socios) + Liquidez de Caja + Cumplimiento SII</div></div>",
       "senala":"Mira al profesor sin papeles. Presenta el objetivo: optimizar la carga combinada empresa + socios y cuidar la caja.",
       "hablado":["Buenos días profesor. Con Carlos presentamos nuestro análisis de <b>selección de régimen tributario</b> para la toma de decisiones gerenciales.","El foco no es mirar solo la tasa de la empresa, sino evaluar la <b>carga combinada empresa más socios</b>, la <b>liquidez para reinvertir</b> y el <b>riesgo ante el SII</b>."],
       "puente":"Partamos mirando cómo depuramos la base imponible y los gastos."},
      {"n":2,"who":"Mauricio","sec":75,"img":ch[2],"etq":"Lámina 2 · Gastos LIR","tit":"Depuración de Base: Art. 31 vs. Castigo del 40% Art. 21",
       "senala":"Recorre las 5 barras de izquierda a derecha: Ingresos menos Art. 31 = RLI; a la derecha en naranja y rojo, el gasto rechazado gatilla 40% punitivo.",
       "hablado":["En el gráfico vemos el primer filtro crítico de la Ley de la Renta: separar <b>gastos aceptados</b> de <b>gastos rechazados</b>.","Bajo el <b>Artículo 31</b>, solo rebajan base los gastos necesarios vinculados al giro y acreditados con DTE y contratos.","En cambio, la <b>barra naranja</b> muestra cómo un gasto sin respaldo cae en el <b>Artículo 21 inciso primero</b> y paga un <b>impuesto único del 40%</b> en la barra roja."],
       "puente":"Con la base clara, comparemos los tres regímenes vigentes."},
      {"n":3,"who":"Mauricio","sec":90,"img":ch[3],"etq":"Lámina 3 · Art. 14 A","tit":"Régimen Art. 14 A — Semi Integrado (27% y crédito parcial)",
       "senala":"Apunta a la primera barra en ambos gráficos: izquierda roja = 27% IDPC empresa; derecha naranja = solo 65% de crédito para socios (restitución del 35%).",
       "hablado":["En la <b>primera columna</b> vemos el <b>Artículo 14 A o Semi Integrado</b>, para grandes empresas o firmas sobre 75.000 UF.","Tributa en <b>base devengada con contabilidad completa</b> pagando <b>27% de IDPC</b> en la empresa.","Su costo clave está a la derecha: al retirar utilidades, los socios solo imputan el <b>65% como crédito</b> y deben <b>restituir el 35%</b>, llevando la tasa combinada hasta cerca de <b>44,45%</b>."],
       "puente":"Ahora revisemos las dos alternativas diseñadas para Pymes."},
      {"n":4,"who":"Mauricio","sec":90,"img":ch[4],"etq":"Lámina 4 · Art. 14 D N°3 y N°8","tit":"Regímenes Pro Pyme: General (100% crédito) vs. Transparente (0% IDPC)",
       "senala":"Apunta a las barras azul y verde: 14 D N°3 paga 25% con 100% crédito integrado; 14 D N°8 paga 0% empresa y asigna el 100% al IGC de los socios.",
       "hablado":["Para Pymes bajo <b>75.000 UF</b> tenemos las barras azul y verde.","En el <b>14 D N°3 (Pro Pyme General)</b> se tributa en <b>base percibida</b> con <b>depreciación instantánea</b>, tasa de <b>25%</b> y <b>100% de crédito</b> sin restitución.","En el <b>14 D N°8 (Transparente)</b> la empresa paga <b>0% de IDPC</b> y toda la base tributa directo en el <b>Global Complementario</b> de los socios ese mismo año. Ahora Carlos sigue con los números comparados."],
       "puente":"Minuto 5:00 exacto — pase a Carlos."},
      {"n":5,"who":"Carlos","sec":90,"img":ch[5],"etq":"Lámina 5 · Comparativa Carga","tit":"Carga Tributaria Combinada: Empresa + Art. 21 + Socios",
       "senala":"Compara las 3 barras apiladas: 14 A más cara ($21,06 MM), 14 D3 baja a $19,50 MM y 14 D8 cae a $13,50 MM (ahorro $7,56 MM con IGC 18%).",
       "hablado":["Gracias Mauricio. En las barras apiladas se ve el impacto combinado real empresa más socios.","El <b>14 A resulta el más caro</b> por su tasa del 27%, el castigo del Artículo 21 en rojo y la restitución del 35%.","Entre los Pro Pyme, el <b>14 D N°3</b> mejora la integración y el <b>14 D N°8</b> logra la menor carga cuando los socios están en tramos bajos de Global Complementario."],
       "puente":"Pero eso depende del tramo de los socios: veamos el punto de cruce."},
      {"n":6,"who":"Carlos","sec":75,"img":ch[6],"etq":"Lámina 6 · Curva de Decisión","tit":"Regla de Oro según Tramo IGC y Liquidez para Reinvertir",
       "senala":"Apunta a la línea punteada amarilla (~26% IGC): izquierda gana verde (14 D8 libera caja); derecha gana azul (14 D3 posterga IGC + Art. 14 E).",
       "hablado":["Este gráfico resume la regla de oro gerencial según el <b>tramo de Global Complementario de los socios</b>.","A la <b>izquierda de la línea punteada</b> (socios bajo 25%), la <b>línea verde del 14 D N°8</b> libera caja inmediata y reduce la carga total.","A la <b>derecha</b> (socios en tramos de 30% a 40% que reinvierten), conviene la <b>línea azul del 14 D N°3</b>: difiere el IGC hasta el retiro y permite usar el <b>Artículo 14 letra E</b>."],
       "puente":"Además de Renta, cuidemos el IVA y los riesgos del Código Tributario."},
      {"n":7,"who":"Carlos","sec":75,"img":ch[7],"etq":"Lámina 7 · IVA y Art. 97 CT","tit":"IVA en Servicios (Ley 21.420), F29 y Riesgo Penal Art. 97 N°4",
       "senala":"Señala las barras de contingencia de facturas falsas ($9,5M IVA + $20M Art. 21 + multa 50%–400%), y conéctalo con Ley 21.420 (SpA = 19%) y Art. 23 N°4.",
       "hablado":["En paralelo a Renta, la empresa debe resguardar tres controles mensuales.","Primero, bajo <b>Ley 21.420</b> los servicios de una <b>SpA pagan 19% de IVA</b> (salvo Sociedad de Profesionales registrada o Arts. 12–13). Segundo, en el <b>F29</b> conciliar RCV, aplicar proporcionalidad acumulada y excluir automóviles por <b>Artículo 23 N°4</b>.","Y tercero, como muestran las barras, cualquier factura falsa gatilla restitución de IVA, 40% en Renta y delito penal del <b>Artículo 97 N°4</b> (multa <b>50% a 400% más presidio</b>)."],
       "puente":"Cerramos con nuestra recomendación y plan de cumplimiento."},
      {"n":8,"who":"Carlos","sec":60,"img":"","etq":"Lámina 8 · Recomendación","tit":"Decisión Estratégica y 3 Controles de Gobierno Tributario",
       "mini_html":"<div class='mini-grid g3'><div class='mbox accent'><b>1. Elección Régimen</b><br>Pro Pyme óptimo según tramo IGC y política de retiros (14 D8 tramo bajo / 14 D3 reinversión).</div><div class='mbox'><b>2. Blindaje Art. 31/21</b><br>Respaldo fehaciente con DTE y contratos para llevar a $0 el castigo del 40%.</div><div class='mbox'><b>3. Control Anual SII</b><br>Conciliación mensual RCV–F29 + revisión anual de tope 75.000 UF.</div></div>",
       "senala":"Señala los 3 bloques finales y cierra agradeciendo antes del minuto 10:00.",
       "hablado":["En síntesis, recomendamos acoger la firma al <b>régimen Pro Pyme óptimo</b> según la curva de carga combinada y reinversión, descartando el sobre-costo del 14 A.","Esto se sostiene con tres controles: <b>blindaje documental Art. 31</b> para llevar a cero el Artículo 21, <b>conciliación mensual RCV–F29</b> y <b>monitoreo anual del tope de 75.000 UF</b> y tramo de socios. Muchas gracias profesor."],
       "puente":"Fin de los 10:00 minutos — atentos a sus preguntas."}
    ]

    qa = [
      {"cat":"Regímenes LIR","q":"1. ¿Diferencia práctica entre el crédito de 14 A y 14 D N°3?","a":"En 14 A la empresa paga 27% pero el socio imputa solo el 65% (restituye 35%). En 14 D N°3 la tasa es 25% (o transitoria vigente) y el crédito es 100% integrado sin restitución."},
      {"cat":"Regímenes LIR","q":"2. ¿Cuándo conviene 14 D N°8 sobre 14 D N°3?","a":"Cuando los socios están en tramos bajos de IGC (menores a 25%) y se busca liberar caja al no pagar IDPC, siempre que todos los propietarios sean contribuyentes de impuestos finales."},
      {"cat":"Regímenes LIR","q":"3. ¿Por qué 14 D N°8 perjudica a socios en tramos altos (35%–40%)?","a":"Porque el 100% de la utilidad tributa de inmediato al 35%–40% aunque no retiren nada; ahí conviene 14 D N°3 para pagar 25% y postergar el IGC."},
      {"cat":"Regímenes LIR","q":"4. ¿Requisitos para entrar y mantenerse en Pro Pyme (14 D)?","a":"Promedio anual de ingresos 3 años <= 75.000 UF (máx. 85.000 UF en 1 año), capital efectivo inicial <= 85.000 UF y rentas pasivas <= 35%."},
      {"cat":"Regímenes LIR","q":"5. ¿Qué permite el Art. 14 letra E (incentivo al ahorro)?","a":"En 14 D N°3 rebaja de la base imponible hasta 50% de la RLI reinvertida (tope 5.000 UF), reduciendo el IDPC."},
      {"cat":"Gastos Art. 31 / 21","q":"6. ¿Requisitos del Art. 31 LIR para gasto necesario?","a":"Aptitud para generar renta en el mismo o futuros ejercicios, vínculo con el giro, pagado o adeudado y acreditado fehacientemente."},
      {"cat":"Gastos Art. 31 / 21","q":"7. ¿Cómo castiga el Art. 21 LIR un gasto rechazado?","a":"No atribuido a socio: impuesto único de 40% a la empresa (inc. 1°). Atribuido a socio: suma a su IGC más 10% de recargo (inc. 3°)."},
      {"cat":"Gastos Art. 31 / 21","q":"8. ¿Ventaja de caja de base percibida y depreciación instantánea en 14 D N°3?","a":"Ingresos tributan al percibirse y gastos al pagarse; activos fijos se rebajan 100% en el año de compra."},
      {"cat":"IVA y Cumplimiento","q":"9. ¿Por qué una SpA de servicios paga IVA (19%) desde la Ley 21.420?","a":"La Ley 21.420 gravó todos los servicios remunerados en sociedades de capital; solo quedan exentos los Arts. 12–13 LIVS y Sociedades de Profesionales registradas."},
      {"cat":"IVA y Cumplimiento","q":"10. ¿Qué establece el Art. 23 N°4 D.L. 825 sobre vehículos?","a":"Automóviles y station wagons no dan Crédito Fiscal (0%), salvo giro habitual o autorización SII. Furgones y maquinaria sí dan crédito."},
      {"cat":"IVA y Cumplimiento","q":"11. ¿Cómo funciona la proporcionalidad de IVA (Art. 23 N°3)?","a":"Sobre compras de uso común se recupera el % de ventas afectas acumuladas del año sobre el total acumulado (afectas + exentas)."},
      {"cat":"IVA y Cumplimiento","q":"12. ¿Sanción por facturas falsas (Art. 97 N°4 CT)?","a":"Restitución IVA con reajustes/intereses, rechazo de gasto (Art. 21 al 40%) y delito penal: multa 50% a 400% + presidio."}
    ]

    fc = [
      ["Art. 14 A — Semi Integrado","IDPC 27% · Crédito 65% (restitución 35%) · Base devengada · Contabilidad completa."],
      ["Art. 14 D N°3 — Pro Pyme Gral.","IDPC 25% (o 12,5% trans.) · Crédito 100% · Base percibida · Depreciación instantánea."],
      ["Art. 14 D N°8 — Transparente","IDPC 0% empresa · 100% directo al IGC socios · Solo contribuyentes impuestos finales."],
      ["Topes Pro Pyme (Art. 14 D)","Promedio 3 años <= 75.000 UF (máx. 85.000 UF) · Rentas pasivas <= 35%."],
      ["Art. 31 LIR (Gasto Necesario)","Aptitud generar renta + giro + pagado/adeudado + acreditación fehaciente."],
      ["Art. 21 LIR (Gasto Rechazado)","Inc. 1°: 40% impuesto único empresa · Inc. 3°: IGC socio + 10% recargo."],
      ["Art. 14 E (Incentivo Ahorro)","Rebaja hasta 50% de RLI reinvertida (tope 5.000 UF) en Pro Pyme General."],
      ["Ley 21.420 (IVA Servicios)","SpA / S.A. pagan 19% IVA; exentas Soc. de Profesionales registradas y Arts. 12–13."],
      ["Art. 23 N°3 y N°4 D.L. 825","N°3: Proporcionalidad acumulada · N°4: Automóviles / station wagons = 0% Crédito."],
      ["Plazos Inicio / Término Giro","Arts. 68 y 69 CT: dentro de los 2 meses siguientes al mes del hecho."],
      ["Remanente IVA en UTM","Remanente CLP ÷ UTM mes de declaración (se reajusta al mes siguiente)."],
      ["Art. 97 N°4 CT (Facturas Falsas)","Delito penal: multa 50% a 400% + presidio + restitución IVA + Art. 21."]
    ]

    res = [
      {"titulo":"1. Tasas y Créditos LIR","filas":[("Art. 14 A Semi Integrado","27% · Créd. 65% (Rest. 35%)"),("Art. 14 D N°3 Pro Pyme","25% (o 12,5%) · Créd. 100%"),("Art. 14 D N°8 Transparente","0% empresa · 100% IGC"),("Tope Pro Pyme","<= 75.000 UF (prom. 3a)")]},
      {"titulo":"2. Gastos y Reinversión","filas":[("Gasto Aceptado","Art. 31 LIR (fehaciente)"),("Gasto Rechazado no atrib.","Art. 21 inc. 1°: 40%"),("Gasto Rechazado atrib.","Art. 21 inc. 3°: IGC + 10%"),("Incentivo al Ahorro","Art. 14 E: 50% RLI (5k UF)")]},
      {"titulo":"3. IVA (DL 825) y Ley 21.420","filas":[("Servicios SpA / S.A.","19% IVA afecto"),("Soc. Profesionales SII","Exenta IVA"),("Automóviles (Art. 23 N°4)","0% Crédito Fiscal"),("Proporcionalidad (N°3)","Acumulada año calendario")]},
      {"titulo":"4. Código Tributario","filas":[("Inicio / Término Giro","Arts. 68–69: 2 meses sig."),("Facturas Falsas","Art. 97 N°4: 50%–400% + pena"),("No emisión DTE","Art. 97 N°10: 50%–500%"),("Reparto Exposición","Mauricio 5:00 + Carlos 5:00")]}
    ]

    sim_html = """<div class="sim-box"><h3 style="font-size:.95rem;color:var(--navy);margin-bottom:8px;">Simulador Comparativo LIR en Vivo (edita tus cifras del caso)</h3>
<div class="sg">
<div class="ig"><label>Ingresos Anuales ($)</label><input id="si" type="number" step="5000000" value="180000000" oninput="cS()"></div>
<div class="ig"><label>Gastos Aceptados Art. 31 ($)</label><input id="ga" type="number" step="5000000" value="110000000" oninput="cS()"></div>
<div class="ig"><label>Gastos Rechazados Art. 21 ($)</label><input id="gr" type="number" step="1000000" value="5000000" oninput="cS()"></div>
<div class="ig"><label>% Retiro Utilidades</label><input id="pr" type="number" min="0" max="100" step="5" value="50" oninput="cS()"></div>
<div class="ig"><label>Tasa Media IGC Socios (%)</label><input id="igc" type="number" min="0" max="40" step="1" value="18" oninput="cS()"></div>
<div class="ig"><label>Tasa IDPC 14 D N°3 (%)</label><select id="d3" onchange="cS()"><option value="25" selected>25,0% (General)</option><option value="12.5">12,5% (Transitoria)</option></select></div>
</div><div id="sv" class="puente" style="margin-bottom:10px;"></div><div style="overflow-x:auto" id="stbl"></div></div>"""

    sim_js = """function fC(v){const r=Math.round(v);return(r<0?"-$":"$")+Math.abs(r).toLocaleString("es-CL");}
function cS(){const ing=Math.max(0,+document.getElementById("si").value||0),ga=Math.max(0,+document.getElementById("ga").value||0),gr=Math.max(0,+document.getElementById("gr").value||0),pr=Math.max(0,Math.min(100,+document.getElementById("pr").value||0))/100,ig=Math.max(0,+document.getElementById("igc").value||0)/100,td=(+document.getElementById("d3").value||25)/100;const b=Math.max(0,ing-ga),rr=Math.max(1,b+gr);const iA=b*.27,aA=gr*.4,gA=(((b-iA)*pr)/.73)*(ig-.27*.65),tA=iA+aA+Math.max(0,gA);const i3=b*td,a3=gr*.4,g3=(((b-i3)*pr)/(1-td))*(ig-td),t3=i3+a3+Math.max(0,g3);const g8=(b+gr)*ig,t8=Math.max(0,g8);const rs=[{n:"Art. 14 A (27%, créd. 65%)",i:iA,a:aA,g:gA,t:tA},{n:`Art. 14 D N°3 (${(td*100).toFixed(1).replace(".",",")}%, créd. 100%)`,i:i3,a:a3,g:g3,t:t3},{n:"Art. 14 D N°8 (0% IDPC)",i:0,a:0,g:g8,t:t8}];const srt=[...rs].sort((x,y)=>x.t-y.t);document.getElementById("sv").innerHTML=`<b>Régimen óptimo:</b> ${srt[0].n} — Carga total <b>${fC(srt[0].t)}</b> (${(srt[0].t/rr*100).toFixed(2).replace(".",",")}% efectiva), ahorrando <b>${fC(srt[2].t-srt[0].t)}</b> vs. ${srt[2].n.split("(")[0].trim()}.`;document.getElementById("stbl").innerHTML=`<table class="cmp-tbl"><thead><tr><th>Régimen</th><th>IDPC</th><th>Art. 21</th><th>IGC Neto</th><th>Carga Total</th><th>Tasa Ef.</th></tr></thead><tbody>${rs.map(r=>`<tr class="${r.n===srt[0].n?'best':''}"><td>${r.n}</td><td>${fC(r.i)}</td><td>${fC(r.a)}</td><td>${fC(r.g)}</td><td>${fC(r.t)}</td><td>${(r.t/rr*100).toFixed(2).replace(".",",")}%</td></tr>`).join("")}</tbody></table>`;}
cS();"""

    out_html = os.path.join(HERE, "Defensa_10min_Gestion_Tributaria.html")
    mev.compilar_html_entrenador(
        ruta_salida=out_html,
        titulo="Gestión Tributaria — Entrenador Visual 10 Min (Sin Papel)",
        subtitulo="Mauricio Vargas (5:00) y Carlos Benavides (5:00) | Prof. Richard Villanueva | Flechas ← →",
        duracion_seg=600,
        expositores=["Mauricio Vargas", "Carlos Benavides"],
        slides_data=slides,
        qa_data=qa,
        flashcards_data=fc,
        resumen_cards=res,
        storage_key="trib_vis_v2",
        aviso_intermedio_seg=300,
        tab5_extra_html=sim_html,
        tab5_extra_js=sim_js,
        tab5_label="5. Resumen + Simulador LIR",
    )
    mev.subir_a_dropbox(out_html, "/ESTUDIO_DEFENSA_TRIBUTARIA_2026/Defensa_10min_Gestion_Tributaria.html")


if __name__ == "__main__":
    main()
