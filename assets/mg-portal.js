'use strict';
// Páginas de pago confirmado y carga de documentos de MG Rent.
(function () {
  var API = 'https://mgrent-api.onrender.com';
  var $ = function (id) { return document.getElementById(id); };
  var q = new URLSearchParams(location.search);

  // Pago confirmado
  if ($('tTitulo')) {
    var sesion = q.get('sesion') || '', intentos = 0;
    var fallo = function (m) { $('tTitulo').textContent = 'No pudimos confirmar tu pago'; $('tLead').textContent = ''; $('tErr').textContent = m; $('tErr').hidden = false; };
    var consultar = function () {
      fetch(API + '/api/poliza/pago/' + encodeURIComponent(sesion)).then(function (r) { return r.json(); }).then(function (j) {
        if (j.error) return fallo(j.error);
        if (!j.pagado) { if (++intentos < 8) { $('tLead').textContent = 'Tu pago se está procesando…'; return setTimeout(consultar, 3000); } return fallo('Tu pago sigue en proceso. Te enviaremos un correo cuando se confirme.'); }
        $('tTitulo').textContent = 'Gracias, ' + (j.nombre || '') + '. Tu pago está confirmado.';
        $('tLead').textContent = 'Te enviamos un correo a ' + (j.correo || 'tu dirección') + ' con tu folio y el enlace para tus documentos.';
        $('tNum').textContent = j.folio; $('tClave').textContent = j.clave; $('tTotal').textContent = j.total;
        $('tSubir').href = 'mg-rent-documentos.html?folio=' + encodeURIComponent(j.folio) + '&clave=' + encodeURIComponent(j.clave);
        $('tFolio').hidden = false; $('tSig').hidden = false;
      }).catch(function () { fallo('No pudimos conectar con el servidor. Recarga la página en un minuto.'); });
    };
    if (!/^cs_/.test(sesion)) fallo('Falta la referencia del pago.'); else consultar();
  }

  // Carga de documentos
  var f = $('fDocs');
  if (f) {
    if (q.get('folio')) $('dFolio').value = q.get('folio');
    if (q.get('clave')) $('dClave').value = q.get('clave');
    var entradas = f.querySelectorAll('input[type=file]');
    entradas.forEach(function (inp) {
      inp.addEventListener('change', function () {
        var n = inp.files.length, nom = $('n-' + inp.id.slice(2));
        nom.textContent = n ? (n === 1 ? inp.files[0].name : n + ' archivos') : 'Ningún archivo';
        inp.closest('li').classList.toggle('con', n > 0);
      });
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var err = $('dErr'), fd = new FormData(), total = 0, grandes = [];
      var falla = function (m) { err.textContent = m; err.hidden = false; };
      err.hidden = true;
      if (!$('dAcepto').checked) return falla('Acepta el aviso de privacidad para continuar.');
      fd.append('folio', $('dFolio').value.trim().toUpperCase()); fd.append('clave', $('dClave').value.trim());
      fd.append('nombre', $('dNombre').value.trim()); fd.append('nota', $('dNota').value.trim());
      entradas.forEach(function (inp) {
        Array.prototype.forEach.call(inp.files, function (file) {
          total++; if (file.size > 15 * 1024 * 1024) grandes.push(file.name);
          fd.append('tipo', inp.dataset.tipo); fd.append('archivos', file, file.name);
        });
      });
      if (!total) return falla('Elige al menos un archivo.');
      if (total > 10) return falla('Envía hasta 10 archivos por tanda.');
      if (grandes.length) return falla('Estos archivos pesan más de 15 MB: ' + grandes.join(', ') + '.');
      var b = $('dEnviar'), bar = $('dBar'), prog = $('dProg');
      b.disabled = true; b.textContent = 'Enviando…'; bar.hidden = false; prog.style.width = '0%';
      var x = new XMLHttpRequest();
      x.open('POST', API + '/api/documentos');
      x.upload.onprogress = function (ev) { if (ev.lengthComputable) prog.style.width = Math.round(ev.loaded / ev.total * 90) + '%'; };
      x.onload = function () {
        var j = {}; try { j = JSON.parse(x.responseText); } catch (e2) {}
        b.disabled = false; b.textContent = 'Enviar documentos';
        if (x.status !== 200 || !j.ok) { bar.hidden = true; return falla(j.error || 'No pudimos enviar tus documentos. Intenta de nuevo.'); }
        prog.style.width = '100%';
        var ul = $('dLista'); ul.textContent = '';
        (j.guardados || []).forEach(function (g) { var li = document.createElement('li'); li.textContent = g; ul.appendChild(li); });
        f.hidden = true; $('dListo').hidden = false; window.scrollTo({ top: 0, behavior: 'smooth' });
      };
      x.onerror = function () { b.disabled = false; b.textContent = 'Enviar documentos'; bar.hidden = true; falla('No pudimos conectar con el servidor. Revisa tu conexión e intenta de nuevo.'); };
      x.send(fd);
    });
  }
})();
