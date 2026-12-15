#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import os

HTML_OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Defensa_10min_Gestion_Tributaria.html")

SLIDES_JS = r"""[
  {n:1,who:"Mauricio",sec:45,titulo:"1. Portada, Empresa y Objetivo de Decisión",chips:["Selección Régimen LIR","Flujo de Caja + Carga Total","SpA / Servicios"],guion:"Buenos días profesor. Con Carlos vamos a presentar el análisis de selección del régimen tributario para la toma de decisiones gerenciales. El foco no es solo pagar menos impuesto hoy en la empresa, sino evaluar la carga tributaria combinada —empresa más socios—, la liquidez para reinversión y el riesgo de contingencias ante el SII.",simple:"Marca el tono ejecutivo desde el segundo 1: decisión gerencial (empresa + socios + caja)."},
  {n:2,who:"Mauricio",sec:75,titulo:"2. Diagnóstico Base y Gastos (Art. 31 vs. Art. 21 LIR)",chips:["Art. 31: Aptitud generar renta","Art. 21 inc. 1°: 40% punitivo","Acreditación fehaciente"],guion:"Partimos depurando la base imponible. Bajo el Artículo 31 de la LIR, solo se rebajan gastos necesarios: aquellos con aptitud para generar renta en el mismo o futuros ejercicios, vinculados al giro y acreditados fehacientemente con DTE y contratos. En contraste, cualquier gasto sin respaldo o ajeno al giro cae en el Artículo 21 inciso primero, gatillando un impuesto único punitivo del 40% en los regímenes empresariales que destruye la eficiencia fiscal.",simple:"Si el PPT muestra gastos rechazados, apunta a esa cifra y di: 'eso pega al 40% en 14 A y 14 D3'."},
  {n:3,who:"Mauricio",sec:90,titulo:"3. Régimen Art. 14 A — Semi Integrado (27%)",chips:["IDPC 27%","Crédito parcial 65%","Restitución 35%","Contabilidad completa"],guion:"El primer régimen evaluado es el Artículo 14 letra A o Semi Integrado, pensado para grandes empresas o sociedades que superan los topes Pyme. Tributa sobre base devengada con contabilidad completa, paga un 27% de Impuesto de Primera Categoría y, al retirar utilidades, los socios solo ocupan el 65% de ese impuesto como crédito contra su Global Complementario, debiendo restituir el 35% restante. Eso eleva la carga combinada hasta cerca del 44,45% en tramos altos.",simple:"Tres datos fijos mirando el PPT: 27%, crédito 65%, restitución 35%."},
  {n:4,who:"Mauricio",sec:90,titulo:"4. Regímenes Pro Pyme: Art. 14 D N°3 vs. Art. 14 D N°8",chips:["Tope 75.000 UF","14 D3: 25% + 100% crédito","14 D8: 0% IDPC empresa","Base percibida"],guion:"Para Pymes con ingresos promedio bajo 75.000 UF existen dos caminos. En el 14 D N°3 o Pro Pyme General, la empresa tributa sobre base percibida, accede a depreciación instantánea, paga 25% de IDPC (o tasa transitoria vigente) y entrega el 100% del crédito a los socios sin restitución. En el 14 D N°8 o Pro Pyme Transparente, la empresa queda liberada de IDPC (0%), pero el 100% de la base se asigna directamente al Global Complementario de los socios ese mismo año, exigiendo que todos sean contribuyentes de impuestos finales. Ahora Carlos continúa con la comparativa cuantitativa y la recomendación.",simple:"Minuto 5:00 exacto: cierra comparando 14 D3 (100% crédito) vs. 14 D8 (0% empresa) y dale el pase a Carlos."},
  {n:5,who:"Carlos",sec:90,titulo:"5. Cuadro Comparativo de Carga Total (Empresa + Socios)",chips:["14 A vs 14 D3 vs 14 D8","Tasa Efectiva","Ahorro Fiscal"],guion:"Gracias Mauricio. Llevando estos tres regímenes a los números del caso, el cuadro comparativo muestra la diferencia real entre pagar a nivel empresa y la tributación final de los socios. El 14 A resulta el más costoso por la tasa del 27% y la restitución del 35% al retirar. Entre los Pro Pyme, la conveniencia depende directamente del tramo de Global Complementario de los socios y de cuánto planean retirar versus reinvertir dentro de la empresa.",simple:"Carlos: apunta directo a la última fila del cuadro (Carga Total y Tasa Efectiva) sin leer celda por celda."},
  {n:6,who:"Carlos",sec:75,titulo:"6. Efecto en Flujo de Caja, Retiros e Incentivo al Ahorro",chips:["Liquidez de caja","Art. 14 E (Reinversión)","Tramo IGC socios"],guion:"Desde la gestión financiera, hay que mirar la caja. Si los socios están en tramos bajos de Global Complementario (bajo 25%), el 14 D N°8 libera caja inmediata al no pagar IDPC y baja la carga total. En cambio, si los socios tienen rentas altas (30% a 40%) y quieren reinvertir utilidades para crecer, el 14 D N°3 protege mucho mejor la caja porque posterga el Global Complementario hasta el retiro efectivo y permite usar el incentivo al ahorro del Art. 14 letra E.",simple:"Regla de oro: socios tramo bajo -> 14 D8; socios tramo alto que reinvierten -> 14 D3."},
  {n:7,who:"Carlos",sec:75,titulo:"7. IVA en Servicios (Ley 21.420), F29 y Riesgos Art. 97 CT",chips:["Ley 21.420 (SpA = 19% IVA)","Art. 23 N°4 Automóviles","Art. 97 N°4 (50%–400%)"],guion:"En paralelo a Renta, la empresa debe cuidar tres frentes de cumplimiento. Primero, desde la Ley 21.420, los servicios prestados por una SpA (sociedad de capital) están afectos a 19% de IVA, salvo exención legal expresa o reorganización como Sociedad de Profesionales. Segundo, en el Formulario 29 se concilia mensualmente con el RCV, aplicando proporcionalidad acumulada si hay ventas exentas y excluyendo automóviles bajo el Art. 23 N°4. Tercero, evitar cualquier documento sin respaldo real que exponga a sanciones del Art. 97 del Código Tributario.",simple:"Conecta Renta (RA3) con IVA (RA2) y Código Tributario (RA1)."},
  {n:8,who:"Carlos",sec:60,titulo:"8. Recomendación Final y Plan de Cumplimiento",chips:["Régimen recomendado","Control Art. 31/21","Revisión tope 75.000 UF"],guion:"En conclusión, recomendamos acoger la empresa al régimen óptimo que arroja menor carga combinada y mejor flujo de caja para la política de retiros proyectada, junto con tres medidas de gobierno tributario: protocolo documental para blindar el Artículo 31 y llevar a cero el Artículo 21, conciliación mensual RCV–F29 y monitoreo anual del tope de 75.000 UF y de la tasa marginal de los socios antes de cada cierre comercial. Muchas gracias profesor, quedamos atentos a sus preguntas.",simple:"Cierre limpio en 9:50–10:00: recomendación clara + 3 controles concretos."}
]"""

QA_JS = r"""[
  {cat:"Regímenes LIR",q:"1. ¿Diferencia esencial entre el crédito de 14 A y el de 14 D N°3?",a:"En 14 A la empresa paga 27% pero el socio solo imputa el 65% como crédito (restituye 35%). En 14 D N°3 paga 25% (o transitoria vigente) y el socio imputa el 100% sin restitución."},
  {cat:"Regímenes LIR",q:"2. ¿Cuándo conviene 14 D N°8 (Transparente) por sobre 14 D N°3?",a:"Cuando los socios están en tramos bajos de IGC (menores a 25%) y la empresa necesita máxima liquidez al no pagar IDPC, siempre que todos los dueños sean contribuyentes de impuestos finales."},
  {cat:"Regímenes LIR",q:"3. ¿Qué pasa si los socios están en tramo 35%–40% de IGC y eligen 14 D N°8?",a:"Mala decisión: en 14 D N°8 el 100% de la utilidad tributa de inmediato al 35%–40% aunque no retiren nada. Ahí conviene 14 D N°3 para pagar solo 25% en la empresa y postergar el IGC."},
  {cat:"Regímenes LIR",q:"4. ¿Requisitos clave para entrar y mantenerse en Pro Pyme (14 D)?",a:"Promedio de ingresos brutos 3 años <= 75.000 UF (máx. 85.000 UF en 1 año), capital efectivo inicial <= 85.000 UF y rentas pasivas <= 35% de los ingresos brutos."},
  {cat:"Regímenes LIR",q:"5. ¿Qué permite el Art. 14 letra E (incentivo al ahorro) en 14 D N°3?",a:"Rebajar hasta el 50% de la RLI que se mantenga reinvertida en la empresa (tope 5.000 UF), bajando el IDPC y fortaleciendo liquidez."},
  {cat:"Gastos Art. 31 / 21",q:"6. ¿Requisitos para que un gasto sea aceptado (Art. 31 LIR)?",a:"Aptitud de generar renta en el mismo o futuros ejercicios, vínculo con el interés/giro, estar pagado o adeudado, no rebajado como costo y acreditado fehacientemente."},
  {cat:"Gastos Art. 31 / 21",q:"7. ¿Cómo castiga el Art. 21 LIR un gasto rechazado?",a:"Si no es atribuible a un socio: impuesto único de 40% a la empresa (inc. 1°). Si es atribuible a un socio: se suma a su IGC más 10% de recargo (inc. 3°)."},
  {cat:"Gastos Art. 31 / 21",q:"8. ¿Por qué 14 D N°3 alivia caja con base percibida y depreciación instantánea?",a:"Ingresos tributan al percibirse y gastos al pagarse, y los activos fijos se deprecian en el mismo año de compra, reduciendo la base imponible."},
  {cat:"IVA y Cumplimiento",q:"9. ¿Por qué una SpA de servicios paga IVA (19%) desde la Ley 21.420?",a:"La Ley 21.420 gravó todos los servicios remunerados; una SpA es sociedad de capital (19%). Solo quedan exentas las Sociedades de Profesionales registradas (personas naturales con títulos afines) y Arts. 12–13 LIVS."},
  {cat:"IVA y Cumplimiento",q:"10. ¿Qué establece el Art. 23 N°4 D.L. 825 sobre vehículos?",a:"Automóviles y station wagons no dan derecho a Crédito Fiscal (pasa a costo/gasto), salvo giro habitual o autorización expresa del Director del SII. Furgones de carga y maquinaria sí dan crédito."},
  {cat:"IVA y Cumplimiento",q:"11. ¿Cómo opera la proporcionalidad de IVA (Art. 23 N°3)?",a:"Sobre compras de uso común se recupera solo el % que representan las ventas afectas acumuladas del año sobre las ventas totales acumuladas (afectas + exentas)."},
  {cat:"IVA y Cumplimiento",q:"12. ¿Sanción por facturas falsas (Art. 97 N°4 CT)?",a:"Restitución del IVA indebido con reajustes/intereses, rechazo del gasto (Art. 21 al 40%) y delito tributario penal: multa 50% a 400% del tributo eludido más presidio."}
]"""

FC_JS = r"""[
  ["Art. 14 A — Semi Integrado","IDPC 27% · Crédito 65% (restitución 35%) · Base devengada · Contabilidad completa."],
  ["Art. 14 D N°3 — Pro Pyme General","IDPC 25% (o 12,5% trans.) · Crédito 100% · Base percibida · Depreciación instantánea."],
  ["Art. 14 D N°8 — Pro Pyme Transparente","IDPC 0% empresa · 100% tributa directo en IGC socios · Solo contribuyentes imp. finales."],
  ["Topes Pro Pyme (Art. 14 D)","Ingresos prom. 3 años <= 75.000 UF (máx. 85.000 UF) · Rentas pasivas <= 35%."],
  ["Art. 31 LIR (Gasto Necesario)","Aptitud de generar renta + vínculo al giro + pagado/adeudado + acreditación fehaciente."],
  ["Art. 21 LIR (Gasto Rechazado)","Inc. 1°: 40% impuesto único empresa · Inc. 3°: IGC socio + 10% recargo."],
  ["Art. 14 E (Incentivo al Ahorro)","Rebaja hasta 50% de RLI reinvertida (tope 5.000 UF) en Pro Pyme General."],
  ["Ley 21.420 (IVA Servicios)","SpA / S.A. pagan 19% IVA; exentas Soc. de Profesionales registradas y Arts. 12–13."],
  ["Art. 23 N°3 y N°4 D.L. 825","N°3: Proporcionalidad acumulada · N°4: Automóviles / station wagons = 0% Crédito Fiscal."],
  ["Plazos Inicio / Término Giro","Arts. 68 y 69 CT: dentro de los 2 meses siguientes al mes del hecho."],
  ["Remanente IVA en UTM","Remanente CLP ÷ UTM mes de declaración (se reajusta al mes siguiente)."],
  ["Art. 97 N°4 CT (Facturas Falsas)","Delito penal: multa 50% a 400% + presidio + restitución IVA + Art. 21."]
]"""

html = f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Gestión Tributaria — Entrenador Defensa 10 Min (Mauricio y Carlos)</title>
<style>
:root{{--navy:#0F294A;--blue:#00549F;--bl:#EFF6FF;--teal:#0F766E;--tl:#F0FDF4;--amb:#D97706;--al:#FFFBEB;--red:#DC2626;--sd:#0F172A;--sm:#475569;--bd:#CBD5E1;--bg:#F4F6F9;--wh:#FFF}}
*{{box-sizing:border-box;margin:0;padding:0}}body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Calibri,Arial,sans-serif;background:var(--bg);color:var(--sd);line-height:1.5;padding-bottom:44px}}
.top{{background:linear-gradient(135deg,var(--navy),#1E3A8A);color:#fff;padding:16px;border-bottom:4px solid var(--amb);position:sticky;top:0;z-index:50}}
.in{{max-width:1000px;margin:0 auto}}.top h1{{font-size:1.12rem;font-weight:800}}.sub{{font-size:.82rem;color:#DBEAFE;margin-top:2px}}
.pill{{display:inline-block;margin-top:7px;background:rgba(255,255,255,.15);border:1px solid rgba(255,255,255,.32);color:#FEF08A;font-size:.77rem;font-weight:700;padding:4px 10px;border-radius:99px}}
.wrap{{max-width:1000px;margin:12px auto 0;padding:0 12px}}
.tabs{{display:grid;grid-template-columns:repeat(4,1fr);gap:6px;margin-bottom:12px}}@media(max-width:660px){{.tabs{{grid-template-columns:repeat(2,1fr)}}}}
.tb{{border:1.5px solid var(--bd);background:#fff;padding:10px 8px;border-radius:9px;font-size:.82rem;font-weight:800;cursor:pointer}}.tb.on{{background:var(--navy);color:#fff;border-color:var(--navy)}}
.pan{{display:none}}.pan.on{{display:block}}
.tcard{{background:#fff;border:1.5px solid var(--bd);border-left:5px solid var(--blue);border-radius:10px;padding:12px 14px;margin-bottom:12px;display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px}}
.td{{font-family:Consolas,monospace;font-size:2rem;font-weight:800;color:var(--navy);line-height:1}}.td.w{{color:var(--amb)}}.td.d{{color:var(--red)}}
.tm{{font-size:.78rem;color:var(--sm);font-weight:600;margin-top:3px}}.row{{display:flex;flex-wrap:wrap;gap:6px;align-items:center}}
.btn{{border:1px solid var(--bd);background:#fff;color:var(--sd);padding:7px 11px;border-radius:7px;font-size:.79rem;font-weight:700;cursor:pointer}}
.bp{{background:var(--blue);color:#fff;border-color:var(--blue)}}.bt{{background:var(--teal);color:#fff;border-color:var(--teal)}}.ba{{background:var(--amb);color:#fff;border-color:var(--amb)}}.bo{{background:var(--navy);color:#FEF08A;border-color:var(--navy)}}
.pw{{background:#fff;border:1px solid var(--bd);border-radius:9px;padding:10px 14px;margin-bottom:12px}}.ph{{display:flex;justify-content:space-between;font-size:.82rem;font-weight:700;margin-bottom:6px}}
.pt{{height:9px;background:#E2E8F0;border-radius:99px;overflow:hidden}}.pf{{height:100%;background:linear-gradient(90deg,var(--blue),var(--teal));width:0%;transition:width .25s}}
.sc{{background:#fff;border:1.5px solid var(--bd);border-radius:10px;margin-bottom:10px;overflow:hidden}}.sc.done{{border-color:#10B981;background:#FAFFFC}}
.sh{{background:#F8FAFC;padding:10px 14px;border-bottom:1px solid #E2E8F0;display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap}}.sc.done .sh{{background:#ECFDF5}}
.st{{font-size:.92rem;font-weight:800;color:var(--navy)}}.bw{{font-size:.73rem;font-weight:800;padding:2px 8px;border-radius:99px}}.wm{{background:#DBEAFE;color:#1E40AF}}.wc{{background:#F3E8FF;color:#6B21A8}}
.btim{{background:#F1F5F9;border:1px solid var(--bd);font-family:Consolas,monospace;font-size:.74rem;font-weight:800;padding:2px 8px;border-radius:99px}}
.sb{{padding:12px 14px}}.gbox{{font-size:.9rem;background:#F8FAFC;border-left:3.5px solid var(--blue);padding:9px 12px;border-radius:0 7px 7px 0;margin-bottom:9px}}
.bl-on .gbox{{filter:blur(5.5px);user-select:none;cursor:pointer}}.bl-on .gbox.pk{{filter:none}}
.chips{{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px}}.ch{{background:var(--al);border:1px solid #FDE68A;color:#92400E;font-size:.76rem;font-weight:800;padding:3px 8px;border-radius:6px}}
.sbox{{font-size:.82rem;color:#134E4A;background:var(--tl);border:1px solid #A7F3D0;border-radius:7px;padding:7px 10px}}
.qc{{background:#fff;border:1.5px solid var(--bd);border-left:4px solid var(--teal);border-radius:10px;padding:12px 14px;margin-bottom:10px}}
.qt{{display:inline-block;font-size:.72rem;font-weight:800;text-transform:uppercase;color:var(--blue);background:var(--bl);padding:2px 8px;border-radius:99px;margin-bottom:5px}}
.qq{{font-size:.92rem;font-weight:800;color:var(--navy);margin-bottom:8px}}.qa{{display:none;margin-top:8px;padding:9px 11px;background:var(--tl);border:1px solid #A7F3D0;border-radius:7px;font-size:.86rem;color:#064E3B}}.qa.op{{display:block}}
.fg{{display:grid;grid-template-columns:repeat(auto-fill,minmax(265px,1fr));gap:10px}}
.fc{{background:#fff;border:1.5px solid var(--bd);border-top:4px solid var(--blue);border-radius:10px;padding:14px;cursor:pointer;min-height:128px;display:flex;flex-direction:column;justify-content:space-between}}
.fc.fl{{background:var(--navy);color:#fff;border-top-color:var(--amb)}}.ff{{font-size:.88rem;font-weight:800;color:var(--navy)}}.fc.fl .ff{{display:none}}.fb{{display:none;font-size:.86rem}}.fc.fl .fb{{display:block}}.fh{{font-size:.72rem;color:var(--sm);margin-top:10px;font-weight:700}}.fc.fl .fh{{color:#FDE047}}
.sim{{background:#fff;border:1.5px solid var(--bd);border-radius:10px;padding:14px}}.sg{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin-bottom:12px}}@media(max-width:720px){{.sg{{grid-template-columns:1fr}}}}
.ig label{{display:block;font-size:.76rem;font-weight:800;color:var(--sm);margin-bottom:3px}}.ig input,.ig select{{width:100%;padding:7px 9px;border:1.3px solid var(--bd);border-radius:7px;font-family:Consolas,monospace;font-size:.88rem;font-weight:700}}
table{{width:100%;border-collapse:collapse;font-size:.82rem}}th,td{{padding:7px 8px;border:1px solid #E2E8F0;text-align:right}}th{{background:var(--navy);color:#fff;text-align:center}}td:first-child{{text-align:left;font-weight:800;color:var(--navy)}}tr.best td{{background:#DCFCE7!important;font-weight:800;color:#065F46}}
</style></head><body>
<div class="top"><div class="in"><h1>Gestión Tributaria — Entrenador de Exposición Oral 10 Min (Sin Papel)</h1>
<div class="sub">Mauricio Vargas y Carlos Benavides | Prof. Richard Arnoldo Villanueva Soto | ULagos 2026</div>
<div class="pill">⏱️ 10:00 MINUTOS EXACTOS (5:00 MAURICIO + 5:00 CARLOS) · MODO SIN PAPEL · DEFENSA DE COMISIÓN</div></div></div>
<div class="wrap">
<div class="tabs">
<button class="tb on" onclick="oT('p1',this)">1. Guion 10 Min (5 + 5)</button>
<button class="tb" onclick="oT('p2',this)">2. 12 Preguntas Profe</button>
<button class="tb" onclick="oT('p3',this)">3. Flashcards Leyes</button>
<button class="tb" onclick="oT('p4',this)">4. Simulador LIR en Vivo</button>
</div>
<div id="p1" class="pan on">
<div class="tcard"><div><div id="tmr" class="td">10:00</div><div id="tm" class="tm">Bloques 1–4 Mauricio (0:00–5:00) · Bloques 5–8 Carlos (5:00–10:00)</div></div>
<div class="row"><button class="btn bp" onclick="sT()">▶ Iniciar 10:00</button><button class="btn" onclick="pT()">⏸ Pausar</button><button class="btn" onclick="rT()">↺ Reiniciar</button><button id="bb" class="btn ba" onclick="tB()">👁️ Modo Sin Papel: OFF</button></div></div>
<div class="row" style="margin-bottom:10px;"><button class="btn bp" onclick="fW('Todos',this)">Todos (10:00)</button><button class="btn" onclick="fW('Mauricio',this)">Solo Mauricio (5:00)</button><button class="btn" onclick="fW('Carlos',this)">Solo Carlos (5:00)</button></div>
<div class="pw"><div class="ph"><span>Progreso sin mirar papeles</span><span id="pt">0 / 8</span></div><div class="pt"><div id="pf" class="pf"></div></div></div>
<div id="sc"></div></div>
<div id="p2" class="pan">
<div class="row" style="margin-bottom:10px;"><button class="btn ba" onclick="rq()">🎯 Sortear Pregunta</button><button class="btn bp" onclick="fQ('Todas',this)">Todas (12)</button><button class="btn" onclick="fQ('Regímenes LIR',this)">Regímenes LIR</button><button class="btn" onclick="fQ('Gastos Art. 31 / 21',this)">Gastos Art. 31 / 21</button><button class="btn" onclick="fQ('IVA y Cumplimiento',this)">IVA y Cumplimiento</button></div>
<div id="rqs"></div><div id="qc"></div></div>
<div id="p3" class="pan"><div id="fc" class="fg"></div></div>
<div id="p4" class="pan"><div class="sim">
<div class="sg">
<div class="ig"><label>Ingresos Anuales ($)</label><input id="si" type="number" step="5000000" value="180000000" oninput="cS()"></div>
<div class="ig"><label>Gastos Aceptados Art. 31 ($)</label><input id="ga" type="number" step="5000000" value="110000000" oninput="cS()"></div>
<div class="ig"><label>Gastos Rechazados Art. 21 ($)</label><input id="gr" type="number" step="1000000" value="5000000" oninput="cS()"></div>
<div class="ig"><label>% Retiro Utilidades</label><input id="pr" type="number" min="0" max="100" step="5" value="50" oninput="cS()"></div>
<div class="ig"><label>Tasa Media IGC Socios (%)</label><input id="igc" type="number" min="0" max="40" step="1" value="18" oninput="cS()"></div>
<div class="ig"><label>Tasa IDPC 14 D N°3 (%)</label><select id="d3" onchange="cS()"><option value="25" selected>25,0% (General)</option><option value="12.5">12,5% (Transitoria)</option></select></div>
</div><div id="sv" class="sbox" style="margin-bottom:10px;"></div><div style="overflow-x:auto" id="stbl"></div>
</div></div></div>
<script>
const SL={SLIDES_JS},QA={QA_JS},FC={FC_JS};
let dn=new Set(JSON.parse(localStorage.getItem("tr_d")||"[]")),wf="Todos",bl=false,sec=600,iv=null;
function rS(){{const l=wf==="Todos"?SL:SL.filter(x=>x.who===wf);document.getElementById("sc").innerHTML=l.map(s=>`<div class="sc ${{dn.has(s.n)?'done':''}}"><div class="sh"><div class="st">${{s.titulo}}</div><div class="row"><span class="bw ${{s.who==='Mauricio'?'wm':'wc'}}">${{s.who}}</span><span class="btim">⏱ ${{s.sec}}s</span><button class="btn ${{dn.has(s.n)?'bt':''}}" onclick="tD(${{s.n}})">${{dn.has(s.n)?'✓ Dominado':'Marcar'}}</button></div></div><div class="sb"><div class="chips">${{s.chips.map(c=>`<span class="ch">${{c}}</span>`).join("")}}</div><div class="gbox" onclick="this.classList.toggle('pk')">${{s.guion}}</div><div class="sbox"><b>Ancla visual sin papel:</b> ${{s.simple}}</div></div></div>`).join("");document.getElementById("pt").textContent=`${{dn.size}} / ${{SL.length}}`;document.getElementById("pf").style.width=`${{dn.size/SL.length*100}}%`;}}
function tD(n){{dn.has(n)?dn.delete(n):dn.add(n);localStorage.setItem("tr_d",JSON.stringify([...dn]));rS();}}
function fW(w,b){{wf=w;b.parentElement.querySelectorAll(".btn").forEach(x=>x.classList.remove("bp"));b.classList.add("bp");rS();}}
function tB(){{bl=!bl;document.getElementById("sc").classList.toggle("bl-on",bl);const b=document.getElementById("bb");b.classList.toggle("bo",bl);b.textContent=bl?"👁️ Modo Sin Papel: ON":"👁️ Modo Sin Papel: OFF";}}
function rQ(c="Todas"){{const l=c==="Todas"?QA:QA.filter(x=>x.cat===c);document.getElementById("qc").innerHTML=l.map((q,i)=>`<div class="qc"><span class="qt">${{q.cat}}</span><div class="qq">${{q.q}}</div><button class="btn bt" onclick="tA('a${{i}}',this)">Ver respuesta</button><div id="a${{i}}" class="qa">${{q.a}}</div></div>`).join("");}}
function fQ(c,b){{b.parentElement.querySelectorAll(".btn").forEach(x=>{{if(!x.classList.contains("ba"))x.classList.remove("bp")}});b.classList.add("bp");rQ(c);}}
function tA(id,b){{const o=document.getElementById(id).classList.toggle("op");b.textContent=o?"Ocultar":"Ver respuesta";}}
function rq(){{const q=QA[Math.floor(Math.random()*QA.length)];document.getElementById("rqs").innerHTML=`<div class="qc" style="border-left-color:var(--amb);background:var(--al)"><span class="qt">${{q.cat}}</span><div class="qq">${{q.q}}</div><button class="btn ba" onclick="tA('ar',this)">Ver respuesta</button><div id="ar" class="qa">${{q.a}}</div></div>`;}}
function rF(){{document.getElementById("fc").innerHTML=FC.map((f,i)=>`<div class="fc" onclick="this.classList.toggle('fl')"><div class="ff">${{i+1}}. ${{f[0]}}</div><div class="fb"><b>Regla:</b><br>${{f[1]}}</div><div class="fh">Toca para voltear ↻</div></div>`).join("");}}
function fC(v){{const r=Math.round(v);return(r<0?"-$":"$")+Math.abs(r).toLocaleString("es-CL");}}
function cS(){{const ing=Math.max(0,+document.getElementById("si").value||0),ga=Math.max(0,+document.getElementById("ga").value||0),gr=Math.max(0,+document.getElementById("gr").value||0),pr=Math.max(0,Math.min(100,+document.getElementById("pr").value||0))/100,ig=Math.max(0,+document.getElementById("igc").value||0)/100,td=(+document.getElementById("d3").value||25)/100;const b=Math.max(0,ing-ga),rr=Math.max(1,b+gr);const iA=b*.27,aA=gr*.4,gA=(((b-iA)*pr)/.73)*(ig-.27*.65),tA=iA+aA+Math.max(0,gA);const i3=b*td,a3=gr*.4,g3=(((b-i3)*pr)/(1-td))*(ig-td),t3=i3+a3+Math.max(0,g3);const g8=(b+gr)*ig,t8=Math.max(0,g8);const rs=[{{n:"Art. 14 A (27%, créd. 65%)",i:iA,a:aA,g:gA,t:tA}},{{n:`Art. 14 D N°3 (${{(td*100).toFixed(1).replace(".",",")}}%, créd. 100%)`,i:i3,a:a3,g:g3,t:t3}},{{n:"Art. 14 D N°8 (0% IDPC)",i:0,a:0,g:g8,t:t8}}];const srt=[...rs].sort((x,y)=>x.t-y.t);document.getElementById("sv").innerHTML=`<b>Más conveniente:</b> ${{srt[0].n}} — Carga total <b>${{fC(srt[0].t)}}</b> (${{(srt[0].t/rr*100).toFixed(2).replace(".",",")}}%), ahorrando <b>${{fC(srt[2].t-srt[0].t)}}</b> vs. ${{srt[2].n.split("(")[0].trim()}}.`;document.getElementById("stbl").innerHTML=`<table><thead><tr><th>Régimen</th><th>IDPC</th><th>Art. 21</th><th>IGC Neto</th><th>Carga Total</th><th>Tasa Ef.</th></tr></thead><tbody>${{rs.map(r=>`<tr class="${{r.n===srt[0].n?'best':''}}"><td>${{r.n}}</td><td>${{fC(r.i)}}</td><td>${{fC(r.a)}}</td><td>${{fC(r.g)}}</td><td>${{fC(r.t)}}</td><td>${{(r.t/rr*100).toFixed(2).replace(".",",")}}%</td></tr>`).join("")}}</tbody></table>`;}}
function oT(id,b){{document.querySelectorAll(".pan").forEach(p=>p.classList.remove("on"));document.querySelectorAll(".tb").forEach(x=>x.classList.remove("on"));document.getElementById(id).classList.add("on");b.classList.add("on");}}
function beep(f=880){{try{{const c=new(window.AudioContext||window.webkitAudioContext)(),o=c.createOscillator();o.frequency.value=f;o.connect(c.destination);o.start();setTimeout(()=>{{o.stop();c.close();}},300);}}catch(e){{}}}}
function pTm(){{const el=document.getElementById("tmr");el.textContent=`${{String(Math.floor(sec/60)).padStart(2,"0")}}:${{String(sec%60).padStart(2,"0")}}`;el.className="td"+(sec<=60?" d":sec<=120?" w":"");let ac=0,cs=SL[SL.length-1];for(const s of SL){{ac+=s.sec;if(600-sec<=ac){{cs=s;break;}}}}document.getElementById("tm").textContent=sec===600?"Bloques 1–4 Mauricio (0:00–5:00) · Bloques 5–8 Carlos (5:00–10:00)":`En curso (${{cs.who}}): Bloque ${{cs.n}} — ${{cs.titulo.split(". ")[1]}}`;}}
function sT(){{if(iv)return;iv=setInterval(()=>{{if(sec>0){{sec--;pTm();if(sec===300)beep(700);if(sec===60)beep(820);if(sec===0){{beep(980);pT();}}}}}},1000);}}
function pT(){{clearInterval(iv);iv=null;}}function rT(){{pT();sec=600;pTm();}}
rS();rQ();rF();cS();pTm();
</script></body></html>"""

open(HTML_OUT, "w", encoding="utf-8").write(html)
print(f"[OK] HTML generado: {HTML_OUT} ({os.path.getsize(HTML_OUT)/1024:.1f} KB)")

env_p = os.path.expanduser("~/.env")
if os.path.exists(env_p):
    try:
        import dropbox
        env = dict(l.strip().replace('"', "").split("=", 1) for l in open(env_p, encoding="utf-8") if "=" in l and not l.strip().startswith("#"))
        dbx = dropbox.Dropbox(app_key=env["DROPBOX_APP_KEY"], app_secret=env["DROPBOX_APP_SECRET"], oauth2_refresh_token=env["DROPBOX_REFRESH_TOKEN"], timeout=60)
        dest = "/ESTUDIO_DEFENSA_TRIBUTARIA_2026/Defensa_10min_Gestion_Tributaria.html"
        dbx.files_upload(open(HTML_OUT, "rb").read(), dest, mode=dropbox.files.WriteMode.overwrite)
        print(f"[DROPBOX OK] {dest}")
    except Exception as e:
        print(f"[AVISO DROPBOX] {e}")
