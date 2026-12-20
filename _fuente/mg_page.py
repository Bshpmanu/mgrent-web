"""Página de MG Rent: contenido del deck «MG Rent para clientes» y de la landing de MG Rent."""

MG_WA_NUM = "525530167165"
MG_WA_TXT = "+52 55 3016 7165"
MG_MAIL = "manuel.morales@moralesrossbach.com"

SERVICIOS = [
    ("Contrato de arrendamiento", "Redactado o revisado en tu favor, seas propietario o inquilino, y al día con la regulación de la Ciudad de México.",
     ["Interés moratorio del 3 % mensual",
      "Una sola garantía: depósito de una mensualidad, como pide la nueva ley",
      "Coarrendatario solidario que responde con el inquilino desde la firma",
      "Inventario de entrega y causas de terminación claras"]),
    ("Investigación del inquilino", "Antes de firmar verificamos la identidad del inquilino y de su coarrendatario, su capacidad de pago y sus referencias.",
     ["Costo fijo de $1,000.00 MXN (UN MIL PESOS 00/100 MONEDA NACIONAL)", "Se paga por adelantado"]),
    ("Póliza jurídica", "Preventiva: se contrata al firmar y cubre los honorarios de un juicio completo si después tu inquilino incumple.",
     ["Demanda, recursos, amparo y lanzamiento", "Cobranza extrajudicial y negociación incluidas", "Gastos del juicio aparte"]),
    ("Litigio por incumplimiento", "Si el conflicto ya existe, negociamos y, si hace falta, demandamos. Para propietarios e inquilinos, con o sin póliza.",
     ["Falta de pago, desocupación y daños", "Depósitos no devueltos y reparaciones"]),
    ("Renovaciones", "Al vencer el contrato preparamos la renovación con una póliza nueva. El inquilino no paga nada por renovar.",
     ["El costo lo cubre el propietario", "Es más fácil conservar a un buen inquilino"]),
    ("Registro digital", "La Ley de Relaciones Inquilinarias y Rentas Justas, ya aprobada, prevé un registro digital de contratos. Cuando se publique y el registro opere, inscribimos el tuyo.",
     ["Los derechos que se causen son gasto del propietario"]),
]

INCLUYE = [
    "Contrato de arrendamiento redactado en favor del propietario, con coarrendatario solidario.",
    "Seguimiento por teléfono, correo y en persona.",
    "Cobranza extrajudicial de rentas, mantenimiento y servicios.",
    "Negociación de la desocupación o del pago, con convenio por escrito.",
    "Mediación y conciliación con el inquilino.",
    "Demanda o contestación, y todos los escritos del juicio.",
    "Recurso de apelación y juicio de amparo.",
    "Recuperación del inmueble por falta de pago, vencimiento, uso distinto, subarriendo o abandono.",
    "Cobro judicial de rentas, servicios, mantenimiento y daños al inmueble.",
    "Ejecución de la sentencia y lanzamiento.",
    "Atención de embargos y diligencias en el inmueble por demandas contra el inquilino.",
    "Asesoría para acreditar tu buena fe ante un procedimiento de extinción de dominio por actos del inquilino.",
    "Aviso previo de cada gasto e informe de cada etapa del juicio.",
    "Sin comisión sobre las rentas que recuperemos.",
]

TABULADOR = [("Hasta $5,000.00", "$3,500.00"), ("$5,000.01 a $10,000.00", "$4,000.00"), ("$10,000.01 a $15,000.00", "$4,600.00"),
             ("$15,000.01 a $20,000.00", "$5,800.00"), ("$20,000.01 a $25,000.00", "$7,500.00"), ("$25,000.01 a $30,000.00", "$8,900.00"),
             ("$30,000.01 a $35,000.00", "$10,400.00"), ("$35,000.01 a $40,000.00", "$12,100.00"), ("$40,000.01 a $45,000.00", "$13,800.00"),
             ("$45,000.01 a $50,000.00", "$15,000.00"), ("$50,000.01 o más", "Bajo solicitud, mínimo 25 % de la renta")]

ZONAS = [("A", "Ciudad de México", "Sin cargo"), ("B", "Estado de México, zona conurbada", "$1,200.00"),
         ("C", "Resto del Estado de México, Hidalgo, Puebla y Tlaxcala", "$3,000.00"), ("D", "Querétaro", "$5,500.00"),
         ("E", "Coahuila y Nuevo León", "$9,000.00"),
         ("F", "Baja California, Baja California Sur, Campeche, Chihuahua, Quintana Roo, Sonora y Yucatán", "$13,000.00")]

LITIGIO = [("Revisión del caso y estrategia", "$2,900.00, abonable a los honorarios"),
           ("Cobranza, negociación y convenio", "1 mes de renta, mínimo $9,200.00"),
           ("Juicio en primera instancia, con conciliación y sentencia", "3 meses de renta, mínimo $46,000.00"),
           ("Ejecución de sentencia y lanzamiento", "1 mes de renta, mínimo $13,800.00"),
           ("Apelación, si se necesita", "1 mes de renta, mínimo $17,500.00"),
           ("Amparo, si se necesita", "1 mes de renta, mínimo $21,000.00")]

FAQ = [
    ("¿La póliza cubre más de un juicio?", "No. Cubre los honorarios de un litigio derivado del incumplimiento del contrato: la demanda o la contestación, los recursos, el amparo relacionado y la ejecución, con el lanzamiento y el cobro de rentas, servicios y daños. Un segundo juicio, los juicios de terceros, la extinción de dominio y los procedimientos penales, fiscales o administrativos se cotizan aparte."),
    ("¿Qué gastos no incluye?", "La póliza cubre honorarios. Los gastos los paga el propietario: copias simples y certificadas, derechos y certificados, notario o corredor, edictos, peritos y traductores, fianzas, cerrajero, cargadores, mudanza y bodega en el lanzamiento, reparaciones y costas. Antes de cada actuación te avisamos el monto estimado."),
    ("¿Por qué piden la escritura?", "Para demandar hay que acreditar la propiedad. Necesitamos copia de la escritura o título con sus datos de inscripción en el Registro Público de la Propiedad, a más tardar con el aviso del incumplimiento. Sin ella no podemos presentar la demanda."),
    ("¿Puedo contratar la póliza si ya tengo un problema con mi inquilino?", "No. La póliza es preventiva y cubre solo incumplimientos posteriores a su contratación. Si ya hay rentas vencidas o un juicio, lo atendemos como litigio, con el presupuesto de abajo."),
    ("¿Cuánto dura la cobertura?", "El plazo del contrato de arrendamiento más treinta días naturales. Si el juicio empieza en ese plazo, lo llevamos hasta el final aunque la póliza venza. Cada renovación lleva una póliza nueva."),
    ("¿Cómo aviso si mi inquilino incumple?", f"Por correo a {MG_MAIL}, dentro de los diez días naturales siguientes al incumplimiento, con la descripción de lo ocurrido y el folio de tu póliza."),
    ("¿Quién paga la póliza?", "El propietario, en un solo pago a la firma, más IVA. El costo no puede trasladarse al inquilino."),
    ("¿Garantizan el resultado del juicio?", "Ningún abogado puede garantizar una sentencia ni cuánto tarda un tribunal. Nos obligamos a llevar tu asunto con la diligencia de un despacho, desde la demanda hasta la ejecución."),
    ("¿Atienden a inquilinos?", "Sí: depósitos no devueltos, reparaciones que corresponden al arrendador, desalojos o cortes de servicios sin orden judicial y cobros contrarios al contrato o a la ley."),
    ("¿Atienden locales y oficinas?", "La póliza es para inmuebles de uso habitacional. Para locales y oficinas redactamos contratos y litigamos con una cotización por separado."),
    ("¿Qué pasa con la Ley de Rentas Justas?", "El Congreso de la Ciudad de México la aprobó el 16 de diciembre de 2026, pero todavía no aplica: falta que se publique y, después, corren 180 días para que entre en vigor. Nuestros contratos nuevos ya siguen sus reglas y tu póliza sigue funcionando igual. Si tu contrato vence pronto, escríbenos antes de renovar."),
]


def _rows(rows, cls=""):
    return "".join(f"<tr><td>{a}</td><td class='r'>{b}</td></tr>" for a, b in rows)


def mg_body(contacto_despacho):
    serv = "".join(
        f'<article><h3>{t}</h3><p>{d}</p><ul class="list">{"".join(f"<li>{i}</li>" for i in items)}</ul></article>'
        for t, d, items in SERVICIOS)
    incl = "".join(f"<li>{i}</li>" for i in INCLUYE)
    zonas = "".join(f"<tr><td>{z}</td><td>{e}</td><td class='r'>{c}</td></tr>" for z, e, c in ZONAS)
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    return f"""
<main class="mgpage">
<section class="mghero band"><div class="wrap">
<div class="copy">
<img class="mglogo" src="assets/logo-mgrent-520.png" alt="MG Rent">
<h1>Tu arrendamiento, con abogados del contrato al juicio</h1>
<p class="lead">MG Rent es el área de arrendamientos de Morales Rossbach. Contratos, investigación de inquilinos, póliza jurídica y litigio cuando alguien no cumple, para propietarios e inquilinos.</p>
<div class="cta"><a class="btn solid" href="#cotizar">Cotizar mi póliza</a><a class="btn ghost" href="#litigio">Ya tengo un incumplimiento</a></div>
<div class="facts"><span>Póliza desde $3,000.00 + IVA</span><span>Firma a distancia por DocuSign</span><span>Sin comisión sobre rentas</span></div>
</div>
</div></section>

<nav class="subnav" aria-label="En esta página"><div class="wrap">
<a href="#servicios">Servicios</a><a href="#como">Cómo funciona</a><a href="#incluye">Qué incluye</a><a href="#saber">Lo que debes saber</a><a href="#ley">Nueva ley</a><a href="#cotizar">Precios</a><a href="#zonas">Cobertura</a><a href="#litigio">Litigio</a><a href="#preguntas">Preguntas</a><a href="#mgcontacto">Contacto</a>
</div></nav>

<section class="band" id="servicios"><div class="wrap">
<h2>Tres servicios, un mismo equipo de abogados</h2>
<p class="lead">Para quien renta o quiere rentar una casa o un departamento: propietarios que buscan un contrato sólido e inquilinos que necesitan hacer valer el suyo.</p>
<div class="grid3 svc">{serv}</div>
</div></section>

<section class="band howto howflow" id="como"><div class="wrap">
<h2>Cómo funciona la póliza</h2>
<p class="lead">Es preventiva: se contrata al firmar el contrato, antes de cualquier conflicto.</p>
<ol class="flow">
<li><figure class="fig"><span class="fn">1</span><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bg" cx="60" cy="60" r="56"/><path class="ln" d="M20 62 48 38 76 62"/><path class="ln" d="M27 56v32h42V56"/><path class="ln" d="M41 88V70h13v18"/><rect class="card" x="64" y="40" width="36" height="46" rx="4"/><path class="ln2" d="M71 52h22M71 60h22M71 68h14"/><circle class="coin" cx="94" cy="86" r="11"/><text class="coint" x="94" y="91" text-anchor="middle">$</text></svg></figure><b>Solicitud</b><p>Nos compartes la dirección del inmueble, la renta mensual y los datos del inquilino que te interesa. Con la renta calculamos el precio.</p></li>
<li><figure class="fig"><span class="fn">2</span><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bg" cx="60" cy="60" r="56"/><rect class="card" x="18" y="32" width="62" height="44" rx="5"/><circle class="ln" cx="35" cy="49" r="7"/><path class="ln" d="M24 68c3-9 19-9 22 0"/><path class="ln2" d="M53 46h19M53 54h19M53 62h12"/><circle class="lens" cx="78" cy="74" r="17"/><path class="hand" d="M90 86l13 13"/><path class="chk" d="M70 74l6 6 10-11"/></svg></figure><b>Investigación</b><p>Verificamos al inquilino y a su coarrendatario solidario. La investigación cuesta siempre $1,000.00 MXN y se paga por adelantado.</p></li>
<li><figure class="fig"><span class="fn">3</span><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bg" cx="60" cy="60" r="56"/><path class="card" d="M30 20h40l14 14v66H30z"/><path class="ln" d="M70 20v14h14"/><path class="ln2" d="M39 44h36M39 52h36M39 60h26"/><path class="sig" d="M39 82c5-12 9 5 14-3s6-9 9-1 5 4 11-3"/><path class="ln2" d="M39 89h38"/><g transform="rotate(38 92 56)"><rect class="pen" x="87" y="26" width="10" height="44" rx="3"/><path class="nib" d="M87 70h10l-5 11z"/></g></svg></figure><b>Firma</b><p>Redactamos el contrato en tu favor y se firma por DocuSign o en persona. Nos entregas copia de tu escritura.</p></li>
<li><figure class="fig"><span class="fn">4</span><svg viewBox="0 0 120 120" aria-hidden="true"><circle class="bg" cx="60" cy="60" r="56"/><path class="shield" d="M56 18l30 11v27c0 21-13 34-30 41-17-7-30-20-30-41V29z"/><path class="chkw" d="M42 57l10 10 19-21"/><rect class="cal" x="76" y="72" width="32" height="30" rx="4"/><path class="calh" d="M76 81h32"/><text class="calt" x="92" y="97" text-anchor="middle">+30</text></svg></figure><b>Cobertura activa</b><p>Durante el contrato y treinta días más. Si el inquilino incumple, avísanos por correo dentro de los diez días naturales siguientes.</p></li>
</ol>
<div class="flowbranch" aria-label="Si el inquilino incumple">
<p class="fbk">Si el inquilino incumple</p>
<div class="fbi"><svg viewBox="0 0 48 48" aria-hidden="true"><rect class="w" x="6" y="12" width="36" height="25" rx="3"/><path class="w" d="M7 14l17 13 17-13"/></svg><span><b>Nos avisas</b>por correo, dentro de 10 días naturales</span></div>
<div class="fbi"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="w" d="M10 8h20l8 8v24H10z"/><path class="w" d="M30 8v8h8"/><path class="g" d="M16 24h16M16 30h10"/><path class="g" d="M28 37l4 4 8-9"/></svg><span><b>Negociamos</b>la desocupación o el pago, con convenio por escrito</span></div>
<div class="fbi"><svg viewBox="0 0 48 48" aria-hidden="true"><path class="w" d="M24 8v30M14 40h20M10 14h28"/><path class="g" d="M10 14 5 26h10zM38 14l-5 12h10z"/><path class="g" d="M5 26c1 4 9 4 10 0M33 26c1 4 9 4 10 0"/></svg><span><b>Juicio y lanzamiento</b>los honorarios del litigio ya están cubiertos</span></div>
</div>
</div></section>

<section class="mg band" id="incluye"><div class="wrap single">
<h2>Lo que incluye tu póliza</h2>
<p class="lead">Todo dentro de un litigio por póliza, durante el plazo del contrato y treinta días más.</p>
<ol class="incl">{incl}</ol>
</div></section>

<section class="band" id="saber"><div class="wrap">
<h2>Lo que debes saber</h2>
<p class="lead">Cuatro reglas de la póliza, explicadas antes de firmar.</p>
<div class="grid4 know">
<article><span class="k">1</span><h3>Un litigio</h3><p>La póliza cubre los honorarios de un juicio completo. Otros juicios se cotizan aparte.</p></article>
<article><span class="k">2</span><h3>Gastos aparte</h3><p>Copias certificadas, derechos, edictos, peritos, fianzas, cerrajero y cargadores del lanzamiento los paga el propietario.</p></article>
<article><span class="k">3</span><h3>Escritura obligatoria</h3><p>Para demandar necesitamos copia de tu título de propiedad con datos del Registro Público.</p></article>
<article><span class="k">4</span><h3>Pago único</h3><p>Se paga una vez, a la firma, más IVA. Cada renovación lleva una póliza nueva.</p></article>
</div>
</div></section>

<section class="band" id="ley"><div class="wrap">
<h2>La nueva ley de rentas y tu póliza</h2>
<p class="lead">El Congreso de la Ciudad de México aprobó la Ley de Relaciones Inquilinarias y Rentas Justas, Razonables y Asequibles. Así te protegemos.</p>
<div class="grid4 know">
<article><span class="k">1</span><h3>Todavía no aplica</h3><p>Falta que se publique en la Gaceta Oficial; ya publicada, corren 180 días para que entre en vigor. Mientras, todo sigue igual.</p></article>
<article><span class="k">2</span><h3>Contratos ya adaptados</h3><p>Los contratos nuevos siguen sus reglas: una sola garantía, sin cobros al inquilino y aumentos anuales hasta la inflación, para que no se caigan cuando la ley entre en vigor.</p></article>
<article><span class="k">3</span><h3>Tu póliza sigue igual</h3><p>Si tienes una póliza vigente, sigue cubriendo un juicio completo si tu inquilino no paga o no entrega el inmueble.</p></article>
<article><span class="k">4</span><h3>Registro de tu contrato</h3><p>Cuando opere el registro digital de la Ciudad de México, inscribimos tu contrato por ti.</p></article>
</div>
<p class="note">¿Tu contrato vence pronto? Escríbenos antes de renovar. Esta información es general; las reglas pueden ajustarse cuando se publique la ley y cada contrato se revisa en lo particular.</p>
</div></section>

<section class="band pricing" id="cotizar"><div class="wrap">
<div>
<h2>Precio de la póliza según la renta</h2>
<p class="lead">Tabulador 2027. Pago único a la firma, más IVA, en pesos mexicanos.</p>
<div class="tblwrap"><table class="tbl"><thead><tr><th>Renta mensual</th><th class="r">Póliza, más IVA</th></tr></thead><tbody id="tabRangos">{_rows(TABULADOR)}</tbody></table></div>
<p class="note">Más la investigación del inquilino y su coarrendatario: siempre $1,000.00 MXN (UN MIL PESOS 00/100 MONEDA NACIONAL), por adelantado.</p>
</div>
<div class="calc" aria-labelledby="calcT">
<h3 id="calcT">Cotiza tu póliza</h3>
<label for="cRenta">Renta mensual (MXN)</label>
<div class="money"><span>$</span><input id="cRenta" inputmode="decimal" autocomplete="off" value="18,000"></div>
<label for="cEstado">Estado del inmueble</label>
<select id="cEstado"></select>
<label class="chk"><input type="checkbox" id="cPresencial"> Quiero firmar en persona (si no, firmas por DocuSign sin costo)</label>
<p class="zone" id="cZona"></p>
<table class="sum"><tbody>
<tr><th id="cConcepto">Póliza</th><td id="cPoliza">—</td></tr>
<tr><th>Firma presencial</th><td id="cViaje">—</td></tr>
<tr><th>IVA 16 %</th><td id="cIva">—</td></tr>
<tr><th>Investigación del inquilino</th><td>$1,000.00</td></tr>
</tbody><tfoot><tr><th>Total inicial</th><td id="cTotal">—</td></tr></tfoot></table>
<p class="words" id="cLetra"></p>
<div class="pay" id="pago">
<p class="paytitle">Paga en línea con tarjeta</p>
<label for="pNombre">Nombre completo del propietario</label><input id="pNombre" autocomplete="name" maxlength="120">
<div class="two-in"><div><label for="pCorreo">Correo</label><input id="pCorreo" type="email" autocomplete="email" maxlength="120"></div>
<div><label for="pTel">Teléfono</label><input id="pTel" type="tel" autocomplete="tel" inputmode="tel" maxlength="20"></div></div>
<label for="pDir">Dirección del inmueble</label><input id="pDir" autocomplete="street-address" maxlength="300">
<label class="acepto"><input type="checkbox" class="gate-ok" id="pAcepto"> <span>He leído y acepto el <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">aviso de privacidad</a> y entiendo que la póliza cubre un litigio, no incluye gastos y requiere copia de mi escritura.</span></label>
<p class="err" id="pErr" hidden></p>
<button class="btn dark" id="pPagar" type="button" data-gate disabled>Pagar en línea</button>
<a class="btn ghost-dark" id="cWa" href="https://wa.me/{MG_WA_NUM}" data-gate>Prefiero contratar por WhatsApp</a>
<p class="note">Pago seguro con Stripe. Después del pago recibes tu folio y el enlace para subir tus documentos.</p>
</div>
</div>
</div></section>

<section class="band" id="zonas" style="padding-top:0"><div class="wrap">
<h2>Dónde damos servicio</h2>
<p class="lead">Firma a distancia por DocuSign sin costo, en cualquier zona. La firma presencial fuera de la Ciudad de México tiene un cargo por desplazamiento.</p>
<div class="tblwrap"><table class="tbl"><thead><tr><th>Zona</th><th>Estado del inmueble</th><th class="r">Firma presencial, más IVA</th></tr></thead><tbody>{zonas}</tbody></table></div>
<p class="note">El cargo por firma presencial es fijo, más IVA, e incluye el traslado y los viáticos de un abogado al lugar de la firma. Sin servicio en Aguascalientes, Chiapas, Colima, Durango, Guanajuato, Guerrero, Jalisco, Michoacán, Morelos, Nayarit, Oaxaca, San Luis Potosí, Sinaloa, Tabasco, Tamaulipas, Veracruz y Zacatecas. MG Rent se reserva el derecho de prestar el servicio.</p>
</div></section>

<section class="band lit" id="litigio"><div class="wrap">
<div>
<h2>Si el conflicto ya existe</h2>
<p class="lead">Sin póliza también te representamos. Primero buscamos un acuerdo y, si no lo hay, vamos a juicio.</p>
<div class="two">
<div class="box"><h3>Si eres propietario</h3><ul class="list"><li>Falta de pago de rentas, servicios o mantenimiento</li><li>Desocupación y recuperación del inmueble, hasta el lanzamiento</li><li>Daños más allá del uso normal</li><li>Abandono o subarriendo sin permiso</li></ul></div>
<div class="box"><h3>Si eres inquilino</h3><ul class="list"><li>Depósito que no te devuelven</li><li>Reparaciones que le corresponden al arrendador</li><li>Desalojo o corte de servicios sin orden judicial</li><li>Aumentos o cobros contrarios al contrato o a la ley</li></ul></div>
</div>
<div class="tblwrap"><table class="tbl"><thead><tr><th>Etapa</th><th class="r">Honorarios, más IVA</th></tr></thead><tbody>{_rows(LITIGIO)}</tbody></table></div>
<p class="note">¿Ya hay un juicio en curso? La revisión del expediente cuesta $5,800.00 y lo tomamos en la etapa en que esté. Los honorarios no incluyen los gastos del juicio; si eres propietario, necesitas tu título de propiedad.</p>
</div>
<div class="calc" aria-labelledby="litT">
<h3 id="litT">Presupuesto estimado de litigio</h3>
<label for="lRenta">Renta mensual del contrato (MXN)</label>
<div class="money"><span>$</span><input id="lRenta" inputmode="decimal" autocomplete="off" value="18,000"></div>
<label for="lEtapa">Situación actual</label>
<select id="lEtapa"><option value="nuevo">Aún no hay juicio</option><option value="curso">Ya hay un juicio en curso</option></select>
<label for="lSoy">Soy</label>
<select id="lSoy"><option>Propietario</option><option>Inquilino</option></select>
<table class="sum"><tbody id="lFilas"></tbody><tfoot><tr><th>Total hasta el lanzamiento</th><td id="lTotal">—</td></tr></tfoot></table>
<p class="words" id="lExtra"></p>
<label class="acepto"><input type="checkbox" class="gate-ok"> <span>He leído y acepto el <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">aviso de privacidad</a>.</span></label>
<a class="btn dark" id="lWa" href="https://wa.me/{MG_WA_NUM}" data-gate>Contar mi caso por WhatsApp</a>
<p class="note">Estimado, más IVA. Un abogado lo confirma al revisar tu contrato y documentos.</p>
</div>
</div></section>

<section class="photo stats band" aria-label="Respaldo del despacho"><div class="wrap">
<p class="eyebrow">Respaldo de despacho</p>
<p class="statq">El área de arrendamientos de Morales Rossbach Asociados.</p>
<dl class="nums"><div><dd>20</dd><dt>años de práctica en litigio civil y mercantil</dt></div><div><dd>+90 %</dd><dt>de nuestros litigios se resuelven en audiencia preliminar o de conciliación</dt></div></dl>
</div></section>

<section class="band" id="preguntas"><div class="wrap single">
<h2>Preguntas frecuentes</h2>
<div class="faq">{faq}</div>
<p class="note">Este resumen es informativo; lo que obliga a las partes es el contrato de la póliza.</p>
</div></section>

<section class="contact band" id="mgcontacto"><div class="wrap">
<div>
<h2>Hablemos de tu inmueble</h2>
<p class="lead">Para cotizar necesitamos la dirección del inmueble, la renta mensual y el estado donde se ubica.</p>
<label class="acepto"><input type="checkbox" class="gate-ok"> <span>He leído y acepto el <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">aviso de privacidad</a>.</span></label>
<div class="cta"><a class="btn dark" href="https://wa.me/{MG_WA_NUM}" data-gate>WhatsApp {MG_WA_TXT}</a><a class="btn" style="color:var(--ink)" href="mailto:{MG_MAIL}" data-gate>Escribir un correo</a></div>
</div>
<div class="card">
<dl class="data">
<dt>WhatsApp</dt><dd>{MG_WA_TXT}</dd>
<dt>Correo</dt><dd><a href="mailto:{MG_MAIL}" data-gate>{MG_MAIL}</a></dd>
<dt>Oficina</dt><dd>Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Benito Juárez, 03104, Ciudad de México</dd>
<dt>Firma</dt><dd>A distancia por DocuSign, sin costo adicional</dd>
<!--MG_REDES-->
</dl>
</div>
</div></section>
</main>
<script src="assets/mg-rent.js?v=2027a" defer></script>
<script src="assets/sitio.js" defer></script>
"""


def pago_body():
    return f"""
<main class="mgpage">
<section class="pagehead band"><div class="wrap doc">
<img src="assets/logo-mgrent-520.png" alt="MG Rent">
<h1 id="tTitulo">Confirmando tu pago…</h1>
<p class="lead" id="tLead">Un momento, estamos consultando a Stripe.</p>
</div></section>
<section class="band"><div class="wrap doc portal">
<div class="folio" id="tFolio" hidden>
<p><span>Folio de tu póliza</span><b id="tNum">—</b></p>
<p><span>Clave para subir documentos</span><b id="tClave">—</b></p>
<p><span>Total pagado</span><b id="tTotal">—</b></p>
</div>
<div id="tSig" hidden>
<h2>Sigue: súbenos tus documentos</h2>
<p>Con ellos preparamos tu contrato de arrendamiento y activamos la póliza. También te los pedimos por correo, con el mismo enlace.</p>
<ol>
<li>Copia de tu escritura o título de propiedad, con sus datos de inscripción en el Registro Público.</li>
<li>Tu identificación oficial.</li>
<li>La boleta predial.</li>
<li>Los datos o documentos del inquilino y de su coarrendatario, si ya los tienes.</li>
</ol>
<a class="btn dark" id="tSubir" href="mg-rent-documentos.html">Subir mis documentos</a>
</div>
<p class="err" id="tErr" hidden></p>
<p class="note">¿Dudas? Escríbenos a <a href="mailto:{MG_MAIL}">{MG_MAIL}</a> con tu folio.</p>
</div></section>
</main>
<script src="assets/mg-portal.js" defer></script>
"""


def docs_body():
    tipos = [("Escritura o título de propiedad", "escritura"), ("Identificación oficial", "identificacion"), ("Boleta predial", "predial"),
             ("Documentos del inquilino", "inquilino"), ("Otros documentos", "otros")]
    filas = "".join(f'<li><label for="f-{k}"><b>{t}</b><span class="fname" id="n-{k}">Ningún archivo</span></label><input id="f-{k}" type="file" data-tipo="{t}" multiple accept=".pdf,.jpg,.jpeg,.png,.heic,.heif,.webp,.doc,.docx,.xls,.xlsx"></li>' for t, k in tipos)
    return f"""
<main class="mgpage">
<section class="pagehead band"><div class="wrap doc">
<img src="assets/logo-mgrent-520.png" alt="MG Rent">
<h1>Sube tus documentos</h1>
<p class="lead">Llegan directo a tu expediente en el despacho. Solo los ve el equipo que lleva tu asunto.</p>
</div></section>
<section class="band"><div class="wrap doc portal">
<form id="fDocs" novalidate>
<div class="two-in"><div><label for="dFolio">Folio</label><input id="dFolio" autocomplete="off" placeholder="MG-261130-ABCD" maxlength="20"></div>
<div><label for="dClave">Clave</label><input id="dClave" autocomplete="off" maxlength="12"></div></div>
<label for="dNombre">Tu nombre</label><input id="dNombre" autocomplete="name" maxlength="120">
<ul class="uploads">{filas}</ul>
<label for="dNota">¿Algo que debamos saber? (opcional)</label><textarea id="dNota" rows="3" maxlength="1000"></textarea>
<label class="acepto"><input type="checkbox" class="gate-ok" id="dAcepto"> <span>He leído y acepto el <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">aviso de privacidad</a> y autorizo el tratamiento de los datos de estos documentos para mi asunto.</span></label>
<p class="err" id="dErr" hidden></p>
<div class="bar" id="dBar" hidden><span id="dProg"></span></div>
<button class="btn dark" type="submit" id="dEnviar" data-gate disabled>Enviar documentos</button>
<p class="note">PDF, fotos (JPG, PNG, HEIC), Word o Excel. Hasta 10 archivos por envío y 15 MB por archivo. Si son más, envíalos en varias tandas.</p>
</form>
<div id="dListo" hidden>
<h2>Recibimos tus documentos</h2>
<ul id="dLista"></ul>
<p>Te escribimos si falta algo. Puedes volver a esta página con el mismo folio y clave para enviar más.</p>
</div>
</div></section>
</main>
<script src="assets/sitio.js" defer></script>
<script src="assets/mg-portal.js" defer></script>
"""
