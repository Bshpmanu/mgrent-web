'use strict';
(function () {
  var TEL = '525530167165';
  var API = 'https://mgrent-api.onrender.com';
  var RANGOS = [[5000, 3500], [10000, 4000], [15000, 4600], [20000, 5800], [25000, 7500], [30000, 8900], [35000, 10400], [40000, 12100], [45000, 13800], [50000, 15000]];
  var ANTICIPO = 1000, IVA = 0.16;
  var $ = function (id) { return document.getElementById(id); };
  var mxn = function (v) { return '$' + v.toLocaleString('es-MX', { minimumFractionDigits: 2, maximumFractionDigits: 2 }); };
  var leer = function (t) { var n = parseFloat(String(t).replace(/[^\d.]/g, '')); return isFinite(n) ? n : NaN; };
  var r2 = function (v) { return Math.round(v * 100) / 100; };

  var U = ['', 'UN', 'DOS', 'TRES', 'CUATRO', 'CINCO', 'SEIS', 'SIETE', 'OCHO', 'NUEVE', 'DIEZ', 'ONCE', 'DOCE', 'TRECE', 'CATORCE', 'QUINCE', 'DIECISÉIS', 'DIECISIETE', 'DIECIOCHO', 'DIECINUEVE', 'VEINTE', 'VEINTIÚN', 'VEINTIDÓS', 'VEINTITRÉS', 'VEINTICUATRO', 'VEINTICINCO', 'VEINTISÉIS', 'VEINTISIETE', 'VEINTIOCHO', 'VEINTINUEVE'];
  var D = ['', '', '', 'TREINTA', 'CUARENTA', 'CINCUENTA', 'SESENTA', 'SETENTA', 'OCHENTA', 'NOVENTA'];
  var C = ['', 'CIENTO', 'DOSCIENTOS', 'TRESCIENTOS', 'CUATROCIENTOS', 'QUINIENTOS', 'SEISCIENTOS', 'SETECIENTOS', 'OCHOCIENTOS', 'NOVECIENTOS'];
  function menorMil(n) {
    if (n === 100) return 'CIEN';
    var c = Math.floor(n / 100), r = n % 100, s = c ? C[c] : '';
    if (r) s += (s ? ' ' : '') + (r < 30 ? U[r] : D[Math.floor(r / 10)] + (r % 10 ? ' Y ' + U[r % 10] : ''));
    return s;
  }
  function enLetra(v) {
    var ent = Math.floor(v), cent = Math.round((v - ent) * 100);
    var mill = Math.floor(ent / 1e6), miles = Math.floor((ent % 1e6) / 1000), resto = ent % 1000, p = [];
    if (mill) p.push(mill === 1 ? 'UN MILLÓN' : menorMil(mill) + ' MILLONES');
    if (miles) p.push(menorMil(miles) + ' MIL');
    if (resto) p.push(menorMil(resto));
    var s = p.join(' ') || 'CERO';
    s += (mill && !miles && !resto) ? ' DE PESOS' : (ent === 1 ? ' PESO' : ' PESOS');
    return s + ' ' + String(cent).padStart(2, '0') + '/100 MONEDA NACIONAL';
  }

  var ZONAS = { A: ['Ciudad de México', 0], B: ['Estado de México, zona conurbada', 1200], C: ['Zona C', 3000], D: ['Zona D', 5500], E: ['Zona E', 9000], F: ['Zona F', 13000] };
  var ESTADOS = [['Ciudad de México', 'A'], ['Estado de México (zona conurbada)', 'B'], ['Estado de México (resto del estado)', 'C'],
    ['Aguascalientes', null], ['Baja California', 'F'], ['Baja California Sur', 'F'], ['Campeche', 'F'], ['Chiapas', null],
    ['Chihuahua', 'F'], ['Coahuila', 'E'], ['Colima', null], ['Durango', null], ['Guanajuato', null], ['Guerrero', null],
    ['Hidalgo', 'C'], ['Jalisco', null], ['Michoacán', null], ['Morelos', null], ['Nayarit', null], ['Nuevo León', 'E'],
    ['Oaxaca', null], ['Puebla', 'C'], ['Querétaro', 'D'], ['Quintana Roo', 'F'], ['San Luis Potosí', null], ['Sinaloa', null],
    ['Sonora', 'F'], ['Tabasco', null], ['Tamaulipas', null], ['Tlaxcala', 'C'], ['Veracruz', null], ['Yucatán', 'F'], ['Zacatecas', null]];

  var sel = $('cEstado');
  if (sel) {
    ESTADOS.forEach(function (e, i) { var o = document.createElement('option'); o.value = i; o.textContent = e[0] + (e[1] ? '' : ' (sin servicio)'); sel.appendChild(o); });
  }
  var wa = function (txt) { return 'https://wa.me/' + TEL + '?text=' + encodeURIComponent(txt); };

  function poliza() {
    var renta = leer($('cRenta').value), est = ESTADOS[Number(sel.value) || 0], zona = est[1] ? ZONAS[est[1]] : null;
    var set = function (id, t) { $(id).textContent = t; };
    $('cZona').classList.toggle('off', !zona);
    $('cWa').hidden = !zona; $('pago').hidden = !zona;
    if (!zona) { set('cZona', 'Por ahora no damos servicio en ' + est[0] + '.'); ['cPoliza', 'cViaje', 'cIva', 'cTotal'].forEach(function (i) { set(i, '—'); }); set('cLetra', ''); return; }
    var presencial = $('cPresencial').checked, viaje = presencial ? zona[1] : 0;
    set('cZona', !presencial ? 'Firma a distancia por DocuSign, sin costo.' : est[1] === 'A' ? 'Zona A: firma presencial sin cargo.' : 'Zona ' + est[1] + ': firma presencial con cargo por desplazamiento.');
    set('cViaje', viaje ? mxn(viaje) : 'Sin cargo');
    if (!(renta > 0)) { set('cPoliza', '—'); set('cIva', '—'); set('cTotal', '—'); set('cLetra', 'Escribe la renta mensual para calcular.'); return; }
    var i = RANGOS.findIndex(function (r) { return renta <= r[0]; }), cob, desde = '';
    if (i === -1) { cob = r2(renta * 0.25); desde = 'desde '; set('cConcepto', 'Póliza (mínimo 25 % de la renta)'); $('pago').hidden = true; }
    else { cob = RANGOS[i][1]; set('cConcepto', 'Póliza'); }
    var iva = r2((cob + viaje) * IVA), total = r2(cob + viaje + iva + ANTICIPO);
    set('cPoliza', desde + mxn(cob)); set('cIva', desde + mxn(iva)); set('cTotal', desde + mxn(total));
    set('cLetra', mxn(total) + ' (' + enLetra(total) + ')');
    $('cWa').href = wa('Hola, MG Rent. Quiero contratar una póliza jurídica. Renta mensual: ' + mxn(renta) + '. Estado: ' + est[0] + '. Total estimado: ' + desde + mxn(total) + '.');
    document.querySelectorAll('#tabRangos tr').forEach(function (tr, k) { tr.classList.toggle('on', k === (i === -1 ? RANGOS.length : i)); });
  }

  var ETAPAS = [['Revisión del caso y estrategia', 0, 2900], ['Cobranza, negociación y convenio', 1, 9200], ['Juicio en primera instancia', 3, 46000], ['Ejecución y lanzamiento', 1, 13800]];
  var EXTRA = [['Apelación', 1, 17500], ['Amparo', 1, 21000]];
  var imp = function (e, renta) { return Math.max(e[2], Math.round(e[1] * (renta || 0) / 50) * 50); };
  function litigio() {
    var renta = leer($('lRenta').value), curso = $('lEtapa').value === 'curso', soy = $('lSoy').value;
    var filas = ETAPAS.slice();
    if (curso) { filas = [['Revisión del expediente en curso', 0, 5800]].concat(filas.slice(2)); }
    var tb = $('lFilas'), total = 0;
    tb.textContent = '';
    filas.forEach(function (e) {
      var v = imp(e, renta); total += v;
      var tr = document.createElement('tr'), th = document.createElement('th'), td = document.createElement('td');
      th.textContent = e[0]; td.textContent = mxn(v); tr.appendChild(th); tr.appendChild(td); tb.appendChild(tr);
    });
    $('lTotal').textContent = mxn(total);
    $('lExtra').textContent = 'Si se necesitan: apelación ' + mxn(imp(EXTRA[0], renta)) + ' y amparo ' + mxn(imp(EXTRA[1], renta)) + '. Todo más IVA.';
    $('lWa').href = wa('Hola, MG Rent. Soy ' + soy.toLowerCase() + ' y tengo un incumplimiento de arrendamiento. ' + (renta > 0 ? 'Renta mensual: ' + mxn(renta) + '. ' : '') + (curso ? 'Ya hay un juicio en curso.' : 'Aún no hay juicio.') + ' Presupuesto estimado: ' + mxn(total) + ' más IVA.');
  }

  function fmt(ev) { var n = leer(ev.target.value); if (n > 0) ev.target.value = n.toLocaleString('es-MX', { maximumFractionDigits: 2 }); }
  if ($('cRenta')) {
    $('cRenta').addEventListener('input', poliza); $('cRenta').addEventListener('blur', fmt); sel.addEventListener('change', poliza); $('cPresencial').addEventListener('change', poliza); poliza();
    $('pPagar').addEventListener('click', function () {
      var err = $('pErr'), b = $('pPagar');
      var datos = { nombre: $('pNombre').value, correo: $('pCorreo').value, telefono: $('pTel').value, direccion: $('pDir').value,
        renta: leer($('cRenta').value), estado: ESTADOS[Number(sel.value) || 0][0], presencial: $('cPresencial').checked, acepto: $('pAcepto').checked };
      err.hidden = true; b.disabled = true; b.textContent = 'Abriendo el pago…';
      fetch(API + '/api/poliza/checkout', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(datos) })
        .then(function (r) { return r.json().then(function (j) { return { ok: r.ok, j: j }; }); })
        .then(function (x) { if (x.ok && x.j.url) { window.location.href = x.j.url; return; } throw new Error(x.j.error || 'No pudimos abrir el pago.'); })
        .catch(function (e) { err.textContent = (e && e.message && e.message !== 'Failed to fetch') ? e.message : 'El pago en línea no está disponible en este momento. Contrátala por WhatsApp.'; err.hidden = false; b.disabled = false; b.textContent = 'Pagar en línea'; });
    });
  }
  if ($('lRenta')) {
    ['lRenta', 'lEtapa', 'lSoy'].forEach(function (id) { $(id).addEventListener(id === 'lRenta' ? 'input' : 'change', litigio); });
    $('lRenta').addEventListener('blur', fmt); litigio();
  }
})();

/* Celular: cada sección se despliega al tocar su título */
(function () {
  if (!window.matchMedia || !matchMedia('(max-width:600px)').matches) return;
  ['servicios', 'como', 'incluye', 'saber', 'zonas', 'litigio', 'preguntas'].forEach(function (id) {
    var s = document.getElementById(id); if (!s) return;
    var h = s.querySelector('h2'); if (!h) return;
    s.classList.add('plegable', 'plegado'); h.setAttribute('role', 'button'); h.tabIndex = 0;
    h.addEventListener('click', function () { s.classList.toggle('plegado'); });
  });
  document.querySelectorAll('a[href^="#"]').forEach(function (a) {
    a.addEventListener('click', function () { var t = document.getElementById(a.hash.slice(1)); if (t) t.classList.remove('plegado'); });
  });
})();
