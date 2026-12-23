"""Genera el sitio de moralesrossbach.com.

dist/     -> sitio final para GitHub Pages (documentos completos)
preview/  -> vista previa como artifact (la portada va sin <html>/<head>)
"""
import os, shutil
from mg_page import mg_body, pago_body, docs_body

ROOT = os.path.dirname(os.path.abspath(__file__))
WA_NUM = "525530167165"
WA_TXT = "+52 55 3016 7165"
MAIL = "manuel.morales@moralesrossbach.com"
YEAR = "2026"
OG_BASE = "https://www.moralesrossbach.com/assets/"
WA_FLOTANTE = f'<script src="assets/wa-flotante.js" data-wa="{WA_NUM}" defer></script>\n'

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com">'
         '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Public+Sans:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;0,6..72,600;1,6..72,400;1,6..72,500&display=swap" rel="stylesheet">')


def head(title, desc):
    return (f'<title>{title}</title>\n'
            f'<meta name="description" content="{desc}">\n'
            '<meta name="claude:viewport-fit-sides" content="cover">\n'
            f'<meta property="og:title" content="{title}">\n'
            f'<meta property="og:description" content="{desc}">\n'
            f'<meta property="og:image" content="{OG_BASE}og-mr-200.png">\n'
            '<meta property="og:image:width" content="200">\n<meta property="og:image:height" content="200">\n'
            '<link rel="icon" href="assets/favicon.png">\n'
            f'{FONTS}\n<link rel="stylesheet" href="styles.css?v=20261223c">\n')


def header(current):
    items = [("index.html#areas", "Áreas", "areas"), ("index.html#sectores", "Sectores", "sectores"),
             ("https://www.mgrent.mx/", "MG Rent", "mg"), ("index.html#nosotros", "Nosotros", "nosotros"), ("index.html#equipo", "Equipo", "equipo"), ("publicaciones.html", "Publicaciones", "publicaciones"),
             ("index.html#como", "Cómo trabajamos", "como"), ("index.html#contacto", "Contacto", "contacto"), ("aviso-de-privacidad.html", "Aviso de privacidad", "aviso")]
    links = "".join(f'<a href="{h}"{" aria-current=\"page\"" if k == current else ""}>{t}</a>' for h, t, k in items)
    return ('<header class="head"><div class="wrap">'
            '<a class="brand" href="index.html"><img src="assets/mr-mark.png" alt="">Morales Rossbach</a>'
            f'<nav class="nav" aria-label="Principal">{links}</nav></div></header>\n')


FOOTER = (f'<footer class="foot band"><div class="wrap">'
          f'<span>© {YEAR} Morales Rossbach. Nombre comercial de Neyra Fernandez Vega Asociados, S.C.</span>'
          f'<span><a href="aviso-de-privacidad.html">Aviso de privacidad</a> · <a href="index.html#contacto">Contacto</a></span>'
          '</div></footer>\n')

AREAS = [
    ("Corporativo", ["Contratos civiles y mercantiles", "Constitución de sociedades, asambleas y libros corporativos",
                     "Due diligence legal y contable", "Fideicomisos, coinversiones e inversión extranjera"],
     "Constituimos sociedades y llevamos su vida corporativa: asambleas, actas, libros, poderes y cambios de socios. Redactamos y negociamos los contratos del negocio, hacemos due diligence legal y contable antes de comprar o invertir, y estructuramos fideicomisos, coinversiones e inversión extranjera."),
    ("Civil y mercantil", ["Juicios civiles, mercantiles y ejecutivos", "Amparo",
                                   "Cobranza judicial y extrajudicial", "Denuncias y querellas en asuntos patrimoniales y mercantiles"],
     "Llevamos juicios civiles, mercantiles y ejecutivos de principio a fin, con amparo cuando hace falta. Antes de demandar requerimos y negociamos; si no hay acuerdo, litigamos con las pruebas preparadas desde el primer escrito. También presentamos denuncias y querellas en asuntos patrimoniales."),
    ("Administrativo", ["Visitas de verificación (PROFECO, Protección Civil y otras autoridades)",
                        "Términos y condiciones y registro de contratos de adhesión", "Licitaciones y contratación pública",
                        "Juicios de nulidad y recursos administrativos"],
     "Te acompañamos en visitas de verificación de PROFECO, Protección Civil y otras autoridades, y combatimos multas y clausuras con recursos y juicios de nulidad. Preparamos términos y condiciones, registramos contratos de adhesión y participamos en licitaciones y contratación pública."),
    ("Inmobiliario", ["Compraventas y revisión de títulos", "Prescripción positiva (usucapión)",
                                      "Contratos de arrendamiento y póliza jurídica MG Rent", "Desocupación y cobro de rentas"],
     "Revisamos títulos y gravámenes antes de comprar o vender, preparamos compraventas y regularizamos inmuebles por prescripción positiva. Con MG Rent redactamos contratos de arrendamiento con póliza jurídica y recuperamos inmuebles y rentas cuando el inquilino no cumple."),
    ("Laboral", ["Contratos individuales y colectivos", "Reglamentos interiores de trabajo",
                 "Renuncias, despidos y finiquitos", "Altas ante el IMSS y obligaciones patronales"],
     "Redactamos contratos individuales y colectivos y reglamentos interiores de trabajo, damos de alta ante el IMSS y cumplimos las obligaciones patronales. Negociamos renuncias y finiquitos, y representamos a la empresa en conciliación y ante los tribunales laborales."),
    ("Propiedad intelectual", ["Registro y seguimiento de marcas ante el IMPI", "Declaraciones de uso y control de vencimientos",
                                        "Licencias y cesiones de marca", "Procedimientos ante el IMPI y el INDAUTOR"],
     "Buscamos antecedentes, registramos y damos seguimiento a tus marcas ante el IMPI, vigilamos vencimientos y declaraciones de uso, y redactamos licencias y cesiones. Defendemos marcas y obras en procedimientos ante el IMPI y el INDAUTOR."),
    ("Fiscal y contable", ["Contabilidad de personas físicas y morales", "Declaraciones y timbrado de nómina",
                               "Inscripción en el RFC y trámites ante el SAT", "Registro en el REPSE"],
     "Llevamos la contabilidad de personas físicas y morales, presentamos declaraciones y timbramos nómina. Hacemos la inscripción en el RFC, los trámites ante el SAT y el registro en el REPSE, y revisamos la carga fiscal de cada operación antes de firmarla."),
]

SECTORES = [
    ("Alimentos y bebidas", "alimentos", "Contratos de distribución, inocuidad, importación y exportación, y apertura y operación de restaurantes, bodegas y puntos de venta.",
     "Acompañamos a restaurantes, cafeterías, productores y distribuidores desde la apertura hasta la operación diaria: avisos y licencias de funcionamiento, uso de suelo y protección civil, contratos con proveedores, distribuidores y franquiciatarios, registro de marcas, etiquetado e inocuidad, y defensa en visitas de verificación."),
    ("Tecnología", "tecnologia", "Contratos de desarrollo y licencia de software, confidencialidad, contratación electrónica, activos digitales y propiedad intelectual.",
     "Redactamos y negociamos contratos de desarrollo, licencia y servicios de software, acuerdos de confidencialidad y de niveles de servicio, términos y condiciones y avisos de privacidad para plataformas. Protegemos marcas, código y contenidos ante el IMPI y el INDAUTOR, y asesoramos en firma electrónica, contratación en línea y activos digitales."),
    ("Sector financiero", "financiero", "Estructura legal de financiamientos inmobiliarios, bancarios, de consumo y de seguros; recuperación de cartera y procedimientos ante reguladores.",
     "Estructuramos financiamientos inmobiliarios, bancarios y de consumo con sus garantías: hipotecas, prendas, fideicomisos y pagarés. Revisamos contratos de adhesión y de seguros, recuperamos cartera por la vía extrajudicial y judicial, y atendemos procedimientos ante la CNBV, la CONDUSEF y otros reguladores."),
    ("Construcción", "construccion", "Contratos de obra pública y privada (incluidas APP), licencias y permisos, financiamiento de proyectos y negociaciones colectivas.",
     "Redactamos y revisamos contratos de obra a precio alzado y a precios unitarios, de proyecto y de supervisión. Tramitamos licencias, permisos y manifestaciones de construcción, acompañamos asociaciones público-privadas y financiamiento de proyectos, y resolvemos reclamaciones por atrasos, obra cancelada o pagos pendientes."),
]


AREA_IMG = ["corporativo", "litigio", "administrativo", "inmobiliario", "laboral", "marcas", "fiscal"]


def areas_html():
    return "".join(
        f'<article class="area"><img class="aimg" src="assets/area-{AREA_IMG[n]}.jpg" alt="" loading="lazy"><span class="num">{n + 1:02d}</span><h3>{t}</h3>'
        f'<ul class="list">{"".join(f"<li>{i}</li>" for i in items)}</ul>'
        f'<details class="mas"><summary>Ver más</summary><p>{l}</p></details></article>'
        for n, (t, items, l) in enumerate(AREAS))


def sectores_html():
    return "".join(f'<article class="sec" style="background-image:url(assets/sector-{img}.jpg)"><details><summary><h3>{t}</h3><p>{d}</p><span class="more">Ver más</span></summary><p class="long">{l}</p></details></article>' for t, img, d, l in SECTORES)


OPCIONES_AREA = "".join(f"<option>{a[0]}</option>" for a in AREAS) + "<option>MG Rent (arrendamiento)</option><option>Otro</option>"

INDEX_BODY = f"""
<main>
<section class="hero band"><div class="wrap">
<div class="copy">
<p class="eyebrow">Morales Rossbach Asociados</p>
<h1>Tocando a tu puerta.</h1>
<p class="lead herolead">Abogados desde 2015 para las necesidades de empresas en sectores especializados.</p>
</div>
</div></section>

<section class="band" id="areas"><div class="wrap">
<h2>Áreas de práctica</h2>
<p class="lead">Un mismo equipo atiende el asunto desde la consulta hasta su conclusión. Toca «Ver más» en cada área.</p>
<div class="grid3 four">{areas_html()}</div>
</div></section>

<section class="band" id="sectores" style="padding-top:0"><div class="wrap">
<h2>Sectores</h2>
<p class="lead">Conocemos la operación de los giros que más atendemos. Toca cada uno para ver qué hacemos.</p>
<div class="grid4">{sectores_html()}</div>
</div></section>

<section class="band how" id="como"><div class="wrap">
<h2>Cómo trabajamos</h2>
<p class="lead">Tres pasos, y sabes desde el principio qué vamos a hacer y cuánto cuesta.</p>
<ol class="circuit tres">
<li><span class="paso"><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3.5" y="5" width="17" height="15" rx="2"/><path d="M3.5 10h17M8 3v4M16 3v4M8 14h3"/></svg><i>1</i></span><b>Agenda tu cita</b><span>nos cuentas tu asunto en persona o a distancia</span></li>
<li><span class="paso"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5M10 13h6M10 17h6"/></svg><i>2</i></span><b>Dictaminamos tu caso</b><span>la ruta, los riesgos y los honorarios por etapas, por escrito</span></li>
<li><span class="paso"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3l7 3v6c0 4.5-3 7.5-7 9-4-1.5-7-4.5-7-9V6z"/><path d="M9 12l2 2 4-4"/></svg><i>3</i></span><b>Te acompañamos en cada paso</b><span>de tu negocio: contratos, negociaciones, juicios y cumplimiento</span></li>
</ol>
</div></section>

<section class="photo stats band" aria-label="El despacho en cifras"><div class="wrap">
<p class="eyebrow">Un aliado para tu negocio, no un costo fijo más</p>
<dl class="nums">
<div><dd>20</dd><dt>años de práctica en litigio civil y mercantil</dt></div>
<div><dd>+90 %</dd><dt>de nuestros litigios se resuelven en audiencia preliminar o de conciliación</dt></div>
<div><dd>2015</dd><dt>año de fundación del despacho, en la Ciudad de México</dt></div>
</dl>
</div></section>

<section class="mg band" id="mg"><div class="wrap">
<div><img class="logo" src="assets/logo-mgrent-520.png" alt="MG Rent"></div>
<div>
<h2>MG Rent: tu renta, protegida</h2>
<p class="lead">MG Rent es el área de arrendamientos del despacho. Redactamos el contrato y, con la póliza jurídica, te representamos si el inquilino incumple.</p>
<div class="points">
<div><b>Un litigio cubierto</b>Demanda, recursos, amparo y ejecución, hasta el lanzamiento y el cobro.</div>
<div><b>Gastos aparte</b>La póliza cubre honorarios; copias, derechos, peritos y mudanza los paga el propietario.</div>
<div><b>Con escritura</b>Para demandar necesitamos copia de la escritura o título de propiedad.</div>
</div>
<a class="btn ghost" href="https://www.mgrent.mx/">Precios, cobertura y cotizador en mgrent.mx</a>
</div>
</div></section>

<section class="about band" id="nosotros"><div class="wrap">
<div>
<h2>Nosotros</h2>
<p class="lead">Morales Rossbach nació en 2015 como un despacho pequeño, fundado por los abogados Ricardo Neyra y Manuel Fernández Morales, con una idea sencilla: ser un aliado de los negocios de sus clientes, no un costo fijo más.</p>
<p>Desde entonces hemos crecido asunto por asunto. Hoy participamos en fusiones y adquisiciones de alto calado, llevamos litigios relevantes a nivel nacional y acompañamos a empresas, desarrolladores, inversionistas y propietarios en la Ciudad de México y el interior de la República.</p>
<p>Seguimos trabajando como el primer día: escuchamos el asunto completo, preferimos resolver en la negociación o en la primera audiencia y llegamos a sentencia cuando el asunto lo exige.</p>
<blockquote class="lema"><p>Tocando a tu puerta.</p><footer>Lema del despacho. Como las cartas de San Pablo, que llegaban a cada comunidad, vamos a donde está tu asunto.</footer></blockquote>
</div>
<img class="side" src="assets/foto-acuerdo.jpg" alt="Dos personas cierran un acuerdo con un apretón de manos" loading="lazy">
</div></section>


<section class="band team" id="equipo" style="padding-top:0"><div class="wrap">
<h2>Equipo</h2>
<p class="lead">Las personas que llevan tu asunto.</p>
<div class="grid3 people four five">
<article><img class="pic" src="assets/equipo-manuel.jpg" alt="Dr. Manuel Fernández Morales"><h3>Dr. Manuel<br>Fernández Morales</h3><p class="role">Socio director</p><p class="tags"><span>Mercantil</span><span>Inmobiliario</span><span>Propiedad intelectual</span></p><details class="mas"><summary>Ver trayectoria</summary><ul class="list">
<li>Socio director desde 2015: litigio y consultoría civil, mercantil y corporativa.</li>
<li>Abogado general y miembro de consejos de administración de empresas de los sectores financiero, inmobiliario y de servicios.</li>
<li>Secretario técnico de la Comisión de Participación Ciudadana del Congreso de la Ciudad de México y asesor de la Primera Legislatura en iniciativas y dictámenes.</li>
<li>Práctica notarial en la Notaría 116 de la Ciudad de México.</li>
<li>Litigio y proyectos de energía con el Estudio Jurídico López-Ibor Mayor y Asociados.</li>
<li>Capacitador de jueces federales en el Código Nacional de Procedimientos Civiles y Familiares.</li>
<li>Doctor en Derecho por la UNAM, con mención honorífica; profesor en el Tecnológico de Monterrey y en el Centro de Estudios Garrigues, Madrid.</li>
<li>Trabaja en español, inglés, portugués e italiano.</li>
</ul></details></article>
<article><img class="pic" src="assets/equipo-alejandra.jpg" alt="Lic. Alejandra Águila Mora"><h3>Lic. Alejandra<br>Águila Mora</h3><p class="role">Abogada</p><p class="tags"><span>Laboral</span><span>Migratorio</span><span>Administrativo</span></p><details class="mas"><summary>Ver trayectoria</summary><ul class="list"><li>Licenciada en Derecho por la Universidad Iberoamericana Puebla.</li><li>Especialista en derecho laboral, cumplimiento regulatorio y migratorio.</li></ul></details></article>
<article><div class="pic ini" aria-hidden="true">RA</div><h3>Dr. Roberto<br>Ávila Ornelas</h3><p class="role">Abogado asociado</p><p class="tags"><span>Amparo</span><span>Constitucional</span><span>Responsabilidad de servidores públicos</span></p><details class="mas"><summary>Ver trayectoria</summary><ul class="list"><li>Secretario de la Presidencia de la Suprema Corte de Justicia de la Nación con el ministro Juan N. Silva Meza.</li><li>Titular del Órgano de Quejas de la Secretaría de la Función Pública.</li><li>Doctor en Derecho y profesor de posgrado en la Facultad de Derecho de la UNAM desde 2009.</li><li>Autor de «La Suprema Corte de Justicia de la Nación y la transición democrática» y de la «Compilación de la normativa del Poder Judicial de la Federación».</li><li>Coautor de la «Constitución Política de los Estados Unidos Mexicanos comentada y con jurisprudencia».</li><li>Derecho constitucional, amparo y argumentación jurídica.</li></ul></details></article>

<article><div class="pic ini" aria-hidden="true">MC</div><h3>Mtro. Marco Antonio<br>Cabañas</h3><p class="role">Encargado del área contable</p><p class="tags"><span>Fiscal</span><span>Servicios contables</span></p><details class="mas"><summary>Ver trayectoria</summary><ul class="list"><li>Maestro por la Universidad Internacional de La Rioja (UNIR).</li><li>En proceso de certificación como Contador Público Certificado (CPC).</li><li>Asesor de proyectos de inversión y consorcios empresariales.</li><li>Contabilidad, nómina y cumplimiento fiscal ante el SAT de personas físicas y morales.</li></ul></details></article>

<article><div class="pic ini" aria-hidden="true">FR</div><h3>Mtro. Fernando<br>Renoult</h3><p class="role">Servicios financieros</p><p class="tags"><span>Finanzas</span><span>Desarrollo inmobiliario</span></p><details class="mas"><summary>Ver trayectoria</summary><ul class="list"><li>Director de créditos en Alsis y en Hipotecaria Nacional.</li><li>Licenciado en Finanzas.</li><li>Maestro en Desarrollo Inmobiliario.</li></ul></details></article>
</div>
</div></section>

<section class="band" id="preguntas"><div class="wrap single">
<h2>Preguntas frecuentes</h2>
<div class="faq">
<details><summary>¿Cómo cobran?</summary><p>Por etapas y con honorarios fijos que te presentamos en una tabla antes de empezar, para que sepas cuánto cuesta cada parte del asunto. Los gastos del procedimiento, como derechos, copias certificadas o peritos, se pagan aparte y te los avisamos antes.</p></details>
<details><summary>¿Cómo puedo pagar?</summary><p>Por transferencia o con tarjeta de crédito o débito, incluida American Express, sin recargo por pagar con tarjeta. Cada pago lleva su comprobante fiscal.</p></details>
<details><summary>¿Siempre hay que ir a juicio?</summary><p>No. Primero buscamos un acuerdo por escrito. Más del 90 % de nuestros litigios se resuelve en la audiencia preliminar o de conciliación, y llegamos a sentencia cuando el asunto lo exige.</p></details>
<details><summary>¿Qué llevo a la primera cita?</summary><p>Una explicación breve del asunto y los documentos que tengas a la mano: contratos, escrituras, notificaciones o correos. Si falta algo, te decimos qué es y para qué sirve.</p></details>
<details><summary>¿Atienden fuera de la Ciudad de México?</summary><p>Sí. Atendemos en nuestra oficina de la colonia Del Valle Sur y a distancia en el interior de la República, con firma electrónica cuando el trámite lo permite.</p></details>
<details><summary>¿Lo que les cuente es confidencial?</summary><p>Sí. Lo que nos compartes queda protegido por el secreto profesional y lo tratamos conforme a nuestro <a href="aviso-de-privacidad.html">aviso de privacidad</a>.</p></details>
</div>
</div></section>

<section class="contact photo band" id="contacto"><div class="wrap">
<div>
<h2>Cuéntanos tu caso</h2>
<p class="lead">Escribe lo esencial y te armamos el mensaje para WhatsApp. Te respondemos con una propuesta de cita.</p>
<form class="card form" id="fContacto" novalidate>
<label for="cNombre">Nombre</label><input id="cNombre" autocomplete="name" maxlength="120" required>
<label for="cArea">Tema</label><select id="cArea">{OPCIONES_AREA}</select>
<label for="cMsg">Tu asunto, en pocas palabras</label><textarea id="cMsg" rows="4" maxlength="1200"></textarea>
<label class="acepto"><input type="checkbox" class="gate-ok" id="cAcepto"> <span>He leído y acepto el <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">aviso de privacidad</a>.</span></label>
<p class="err" id="cErr" hidden></p>
<button class="btn dark" type="submit" data-gate disabled>Enviar por WhatsApp</button>
</form>
</div>
<div class="card">
<dl class="data">
<dt>WhatsApp</dt><dd><a href="https://wa.me/{WA_NUM}" data-gate>{WA_TXT}</a></dd>
<dt>Correo</dt><dd><a href="mailto:{MAIL}" data-gate>{MAIL}</a></dd>
<dt>Oficina</dt><dd>Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Demarcación Territorial Benito Juárez, 03104, Ciudad de México</dd>
<dt>Horario</dt><dd>Lunes a viernes de 9:00 a 17:00, hora de la Ciudad de México (GMT-6)</dd>
</dl>
<p class="note">Para escribirnos por cualquier medio, primero acepta el <a href="aviso-de-privacidad.html">aviso de privacidad</a> en el formulario. Usamos tus datos solo para atender tu consulta.</p>
</div>
</div></section>
<script>window.MR_WA="{WA_NUM}";</script>
<script src="assets/sitio.js" defer></script>
</main>
"""

MG_BODY = mg_body(None)

AVISO_BODY = f"""
<main>
<section class="band"><div class="wrap doc">
<h1>Aviso de privacidad</h1>
<p class="meta">Última actualización: 30 de noviembre de 2026</p>

<h2>Responsable</h2>
<p>Neyra Fernandez Vega Asociados, S.C., que opera con el nombre comercial Morales Rossbach (el «Despacho»), con domicilio para oír y recibir notificaciones en Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Demarcación Territorial Benito Juárez, código postal 03104, Ciudad de México, es responsable del tratamiento de tus datos personales conforme a la Ley Federal de Protección de Datos Personales en Posesión de los Particulares.</p>

<h2>Datos que tratamos</h2>
<ul>
<li>Identificación y contacto: nombre, teléfono, correo electrónico, domicilio y RFC.</li>
<li>Datos del asunto: la información y los documentos que nos entregues para atenderlo, que pueden incluir datos patrimoniales o financieros.</li>
<li>Datos de terceros relacionados con tu asunto, como contrapartes, inquilinos o coarrendatarios, que nos proporciones bajo tu responsabilidad.</li>
</ul>
<p>Los datos patrimoniales y financieros se tratan con tu consentimiento expreso. Si un asunto requiere datos sensibles, te pediremos tu consentimiento expreso y por escrito.</p>
<p>Este sitio no usa cookies ni herramientas de rastreo.</p>

<h2>Para qué los usamos</h2>
<p>Finalidades necesarias para la relación con el Despacho:</p>
<ul>
<li>Atender tu consulta, cotizar y prestar los servicios jurídicos y contables que contrates.</li>
<li>Representarte ante autoridades judiciales, administrativas, notarios y registros.</li>
<li>Facturar y cumplir obligaciones legales, fiscales y de prevención de operaciones con recursos de procedencia ilícita.</li>
</ul>
<p>Finalidades adicionales, que puedes rechazar sin afectar los servicios: enviarte notas informativas sobre cambios normativos e invitaciones a conferencias. Para rechazarlas, escríbenos al correo indicado abajo.</p>

<h2>Con quién los compartimos</h2>
<p>Solo cuando tu asunto lo requiere: con autoridades judiciales y administrativas, notarios, corredores públicos, registros públicos y peritos. No vendemos ni cedemos tus datos.</p>

<h2>Tus derechos</h2>
<p>Puedes acceder a tus datos, rectificarlos, cancelarlos u oponerte a su tratamiento (derechos ARCO), así como revocar tu consentimiento o limitar el uso de tus datos. Envía tu solicitud a <a href="mailto:{MAIL}">{MAIL}</a> con:</p>
<ol>
<li>Tu nombre y un medio para responderte.</li>
<li>Copia de tu identificación oficial o, en su caso, de la representación.</li>
<li>La descripción de los datos y del derecho que quieres ejercer.</li>
</ol>
<p>Te responderemos en un plazo máximo de 20 días hábiles y, si procede, haremos efectiva la solicitud dentro de los 15 días hábiles siguientes.</p>

<h2>Cambios a este aviso</h2>
<p>Publicaremos cualquier cambio en esta página, con su fecha de actualización.</p>
<p>Si consideras que tu derecho a la protección de datos fue vulnerado, puedes acudir a la Secretaría Anticorrupción y Buen Gobierno.</p>

<h2>Contacto</h2>
<p>Calle San Francisco 1626, oficinas 305 y 306, colonia Del Valle Sur, Benito Juárez, 03104, Ciudad de México. Correo: <a href="mailto:{MAIL}">{MAIL}</a>. WhatsApp: {WA_TXT}.</p>
</div></section>
</main>
"""

# Publicaciones. Para agregar una obra, añade un elemento a la lista.
#   tipo, titulo, meta (editorial, foro o fecha), resumen,
#   enlaces: lista de (texto, url); lima: url de la ficha en Editorial Lima (None mientras no exista).
PUBS = [
    dict(tipo="Libro", titulo="La propiedad cultural", meta="Editorial Lima · Próximamente",
         resumen="Estudio sobre la propiedad cultural, desarrollado a partir de la investigación doctoral del autor.",
         enlaces=[], lima=None),
    dict(tipo="Libro", titulo="Contratos de intermediación", meta="En preparación",
         resumen="La comisión mercantil como figura base de la que derivan la agencia y la distribución, con un capítulo de derecho comparado.",
         enlaces=[], lima=None),
    dict(tipo="Conferencia", titulo="Ajustes al Código Nacional de Procedimientos Civiles y Familiares",
         meta="Universidad Juárez Autónoma de Tabasco · 5 de noviembre de 2026",
         resumen="Lagunas y antinomias del Código Nacional: divorcio unilateral, promociones en lengua indígena, conservación de actuaciones y audiencias orales en apelación.",
         enlaces=[("Ver en YouTube", "https://www.youtube.com/@Bshpmanu")], lima=None),
]


def pubs_html():
    out = []
    for p in PUBS:
        acciones = "".join(f'<a class="btn dark" href="{u}" target="_blank" rel="noopener">{t}</a>' for t, u in p["enlaces"])
        if p["lima"]:
            acciones += f'<a class="btn" href="{p["lima"]}" target="_blank" rel="noopener">Ver en Editorial Lima</a>'
        elif p["tipo"] == "Libro":
            acciones += '<span class="pub-prox">Próximamente en Editorial Lima</span>'
        out.append(f'<article class="pub"><p class="pub-tipo">{p["tipo"]}</p><h2>{p["titulo"]}</h2>'
                   f'<p class="pub-meta">{p["meta"]}</p><p>{p["resumen"]}</p>'
                   + (f'<div class="pub-acc">{acciones}</div>' if acciones else '') + '</article>')
    return "\n".join(out)


PUBS_BODY = f"""<main>
<section class="band"><div class="wrap pubs">
<h1>Publicaciones</h1>
<p class="lead">Libros, artículos y conferencias de Manuel Fernández Morales. Los libros publicados con Editorial Lima pueden adquirirse en su sitio.</p>
<div class="pub-list">
{pubs_html()}
</div>
</div></section>
</main>
"""


PAGES = {
    "index.html": ("Morales Rossbach · Abogados", "Despacho de abogados en la Ciudad de México y el interior de la República: corporativo, litigio, inmobiliario, laboral, fiscal y marcas.", "", INDEX_BODY),
    "mg-rent.html": ("MG Rent · Arrendamiento con respaldo legal", "MG Rent, área de arrendamientos de Morales Rossbach: contratos, póliza jurídica desde $3,500, tabulador, cobertura, litigio y cotizador en línea.", "mg", MG_BODY),
    "mg-rent-pago.html": ("MG Rent · Pago confirmado", "Confirmación del pago de tu póliza jurídica MG Rent.", "mg", pago_body()),
    "mg-rent-documentos.html": ("MG Rent · Sube tus documentos", "Sube los documentos de tu póliza o asunto de MG Rent.", "mg", docs_body()),
    "publicaciones.html": ("Publicaciones · Morales Rossbach", "Libros, artículos y conferencias de Manuel Fernández Morales, abogado de Morales Rossbach.", "publicaciones", PUBS_BODY),
    "aviso-de-privacidad.html": ("Aviso de privacidad · Morales Rossbach", "Aviso de privacidad de Neyra Fernandez Vega Asociados, S.C. (Morales Rossbach).", "aviso", AVISO_BODY),
    "404.html": ("Página no encontrada · Morales Rossbach", "Página no encontrada.", "",
                 '<main><section class="band"><div class="wrap doc"><h1>No encontramos esta página</h1><p class="lead">Puede que la dirección haya cambiado.</p><a class="btn dark" href="index.html">Ir al inicio</a></div></section></main>'),
}


def full_doc(title, desc, cur, body):
    return ('<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + (head(title, desc).replace("og-mr-200.png", "og-mgrent-200.png") if cur == "mg" else head(title, desc)) + '</head>\n' + ("<body class=\"mgsite\">\n" if cur == "mg" else '<body>\n') + header(cur) + body + FOOTER + WA_FLOTANTE + '</body>\n</html>\n')


def build():
    for out in ("dist", "preview"):
        d = os.path.join(ROOT, out)
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(d)
        shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(d, "assets"))
        shutil.copy(os.path.join(ROOT, "styles.css"), d)
        for name, (t, desc, cur, body) in PAGES.items():
            if out == "preview" and name == "index.html":
                html = head("Sitio Morales Rossbach", desc) + header(cur) + body + FOOTER
                html = html.replace('href="index.html#', 'href="#')
            elif name.startswith("mg-rent"):
                # MG Rent vive ahora en su propio dominio; las ligas viejas (correos, Stripe) se redirigen
                dest = MG_URL + ("" if name == "mg-rent.html" else name)
                html = ('<!doctype html><html lang="es-MX"><head><meta charset="utf-8"><title>MG Rent</title>'
                        f'<link rel="canonical" href="{dest}"><script>location.replace("{dest}"+location.search+location.hash)</script>'
                        f'<noscript><meta http-equiv="refresh" content="0;url={dest}"></noscript></head>'
                        f'<body><p>MG Rent está ahora en <a href="{dest}">mgrent.mx</a>.</p></body></html>')
            else:
                html = full_doc(t, desc, cur, body)
            open(os.path.join(d, name), "w", encoding="utf-8").write(html)
    open(os.path.join(ROOT, "dist", "CNAME"), "w").write("www.moralesrossbach.com\n")


# ---------- Sitio propio de MG Rent (dominio aparte) ----------
MG_DOMINIO = os.environ.get("MG_DOMINIO", "www.mgrent.mx")  # p. ej. "www.mgrent.mx"; vacío = aún sin dominio
MRA_URL = "https://www.moralesrossbach.com/"
MG_URL = "https://www.mgrent.mx/"


def mg_header():
    items = [("#servicios", "Servicios"), ("#cotizar", "Precios"), ("#zonas", "Cobertura"), ("#litigio", "Litigio"),
             ("#preguntas", "Preguntas"), ("#mgcontacto", "Contacto"), ("aviso-de-privacidad.html", "Aviso de privacidad")]
    links = "".join(f'<a href="index.html{h}">{t}</a>' if h.startswith("#") else f'<a href="{h}">{t}</a>' for h, t in items)
    return ('<div class="mrbar"><div class="wrap"><span>MG Rent es el área de arrendamientos de</span>'
            f'<a href="{MRA_URL}"><img src="assets/mr-mark.png" alt="">Morales Rossbach <span aria-hidden="true">→</span></a></div></div>\n'
            '<header class="head mghead"><div class="wrap">'
            '<a class="brand mgbrand" href="index.html"><img src="assets/logo-mgrent-520.png" alt="MG Rent"></a>'
            f'<nav class="nav" aria-label="Principal">{links}</nav></div></header>\n')


MG_REDES = [
    ("Facebook", "https://www.facebook.com/profile.php?id=61598070921227",
     '<path d="M13.5 21v-7.5h2.5l.4-3h-2.9V8.6c0-.9.3-1.5 1.5-1.5h1.5V4.4c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.3-3.7 3.8v2.4H8v3h2.6V21h2.9z"/>'),
    ("Instagram", "https://www.instagram.com/mgrentmx/",
     '<path d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm4.9-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM12 3.6c2.7 0 3.1 0 4.1.1 1 0 1.6.2 2 .4.5.2.8.4 1.2.8.4.4.6.7.8 1.2.1.4.3 1 .4 2 0 1.1.1 1.4.1 4.1s0 3.1-.1 4.1c0 1-.2 1.6-.4 2-.2.5-.4.8-.8 1.2-.4.4-.7.6-1.2.8-.4.1-1 .3-2 .4-1.1 0-1.4.1-4.1.1s-3.1 0-4.1-.1c-1 0-1.6-.2-2-.4-.5-.2-.8-.4-1.2-.8-.4-.4-.6-.7-.8-1.2-.1-.4-.3-1-.4-2 0-1.1-.1-1.4-.1-4.1s0-3.1.1-4.1c0-1 .2-1.6.4-2 .2-.5.4-.8.8-1.2.4-.4.7-.6 1.2-.8.4-.1 1-.3 2-.4 1.1-.1 1.4-.1 4.1-.1zM12 2c-2.7 0-3.1 0-4.1.1-1.1 0-1.8.2-2.4.5-.7.3-1.2.6-1.8 1.2S2.8 5 2.5 5.6c-.3.6-.4 1.4-.5 2.4C2 9 2 9.3 2 12s0 3.1.1 4.1c0 1.1.2 1.8.5 2.4.3.7.6 1.2 1.2 1.8s1.1.9 1.8 1.2c.6.2 1.4.4 2.4.5 1.1.1 1.4.1 4.1.1s3.1 0 4.1-.1c1.1 0 1.8-.2 2.4-.5.7-.3 1.2-.6 1.8-1.2s.9-1.1 1.2-1.8c.2-.6.4-1.4.5-2.4.1-1.1.1-1.4.1-4.1s0-3.1-.1-4.1c0-1.1-.2-1.8-.5-2.4-.3-.7-.6-1.2-1.2-1.8S19 2.8 18.4 2.5c-.6-.3-1.4-.4-2.4-.5C15 2 14.7 2 12 2z"/>'),
    ("Threads", "https://www.threads.com/@mgrentmx",
     '<path d="M16.7 11.3c-.1 0-.2-.1-.3-.1-.2-2.9-1.8-4.6-4.5-4.6-1.6 0-3 .7-3.8 2l1.5 1c.6-.9 1.6-1.1 2.3-1.1.9 0 1.6.3 2 .8.3.4.5.9.6 1.6-.8-.1-1.6-.2-2.5-.1-2.5.1-4.1 1.6-4 3.6.1 1 .6 1.9 1.4 2.5.7.5 1.6.7 2.6.6 1.3-.1 2.3-.6 3-1.4.5-.7.9-1.5 1-2.6.6.4 1.1.9 1.3 1.5.4 1 .4 2.7-1 4.1-1.2 1.2-2.7 1.8-4.9 1.8-2.5 0-4.3-.8-5.5-2.3C5.2 17.1 4.6 15 4.6 12.4s.6-4.7 1.7-6.2C7.5 4.7 9.4 3.9 11.9 3.9s4.4.8 5.6 2.3c.6.7 1.1 1.7 1.4 2.8l1.7-.5c-.4-1.4-1-2.6-1.8-3.6C17.2 3 14.9 2 11.9 2 8.9 2 6.6 3 5 4.9 3.7 6.7 3 9.2 3 12.4s.7 5.7 2 7.5C6.6 21.9 8.9 23 11.9 23c2.6 0 4.5-.7 6-2.2 2-2 1.9-4.5 1.3-6-.5-1.1-1.3-2-2.5-2.6v-.9zm-4.4 4.6c-1.1.1-2.2-.4-2.3-1.4 0-.8.5-1.6 2.3-1.7h.6c.6 0 1.2.1 1.8.2-.2 2.4-1.3 2.8-2.4 2.9z"/>'),
]
MG_REDES_HTML = "".join(
    f'<a href="{u}" target="_blank" rel="noopener" aria-label="MG Rent en {n}"><svg viewBox="0 0 24 24" aria-hidden="true">{ic}</svg><span>{n}</span></a>'
    for n, u, ic in MG_REDES)

MG_FOOTER = (f'<footer class="foot band"><div class="wrap">'
             f'<span class="redes"><b>Síguenos</b>{MG_REDES_HTML}</span>'
             f'<span>© {YEAR} MG Rent, área de arrendamientos de <a href="{MRA_URL}">Morales Rossbach</a>. Servicios prestados por Neyra Fernandez Vega Asociados, S.C.</span>'
             f'<span><a href="aviso-de-privacidad.html">Aviso de privacidad</a> · <a href="index.html#mgcontacto">Contacto</a></span>'
             '</div></footer>\n')


def mg_doc(title, desc, body, extra_head=""):
    h = head(title, desc).replace("og-mr-200.png", "og-mgrent-200.png").replace('<link rel="icon" href="assets/favicon.png">', '<link rel="icon" href="assets/favicon-mg.png"><link rel="apple-touch-icon" href="assets/apple-touch-mg.png">')
    return ('<!doctype html>\n<html lang="es-MX">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
            + h + extra_head + '</head>\n<body class="mgsite">\n' + mg_header() + body + MG_FOOTER + WA_FLOTANTE + '</body>\n</html>\n')


def build_mg():
    d = os.path.join(ROOT, "dist-mg")
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d)
    shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(d, "assets"),
                    ignore=shutil.ignore_patterns("area-*", "sector-*", "equipo-*", "foto-*", "logo-mr-*"))
    shutil.copy(os.path.join(ROOT, "styles.css"), d)
    t, desc, _, body = PAGES["mg-rent.html"]
    import re
    body = re.sub(r'<nav class="subnav".*?</nav>\n?', '', body, flags=re.S)  # el encabezado ya lleva estas ligas
    canon = f'<link rel="canonical" href="https://{MG_DOMINIO}/">\n' if MG_DOMINIO else ""
    body = body.replace("<!--MG_REDES-->", f'<dt>Síguenos</dt><dd class="redes">{MG_REDES_HTML}</dd>')
    pages = {
        "index.html": mg_doc(t, desc, body.replace('href="mg-rent.html', 'href="index.html'), canon),
        "mg-rent-pago.html": mg_doc(*PAGES["mg-rent-pago.html"][:2], PAGES["mg-rent-pago.html"][3]),
        "mg-rent-documentos.html": mg_doc(*PAGES["mg-rent-documentos.html"][:2], PAGES["mg-rent-documentos.html"][3]),
        "aviso-de-privacidad.html": mg_doc("Aviso de privacidad · MG Rent", PAGES["aviso-de-privacidad.html"][1], AVISO_BODY),
        "404.html": mg_doc("Página no encontrada · MG Rent", "Página no encontrada.",
                           '<main><section class="band"><div class="wrap doc"><h1>No encontramos esta página</h1><p class="lead">Puede que la dirección haya cambiado.</p><a class="btn dark" href="index.html">Ir al inicio</a></div></section></main>'),
        # la cancelación de Stripe regresa a /mg-rent.html#cotizar
        "mg-rent.html": '<!doctype html><meta charset="utf-8"><title>MG Rent</title><meta http-equiv="refresh" content="0;url=index.html"><script>location.replace("index.html"+location.hash)</script>',
    }
    for name, html in pages.items():
        open(os.path.join(d, name), "w", encoding="utf-8").write(html)
    if MG_DOMINIO:
        open(os.path.join(d, "CNAME"), "w").write(MG_DOMINIO + "\n")


if __name__ == "__main__":
    build()
    build_mg()
    print("ok")
