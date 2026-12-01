'use strict';
// Nadie puede escribirnos (WhatsApp, correo o formulario) sin aceptar antes el aviso de privacidad.
(function () {
  var cajas = document.querySelectorAll('.gate-ok'), gates = document.querySelectorAll('[data-gate]');
  function aceptado() { return Array.prototype.some.call(cajas, function (c) { return c.checked; }); }
  function pintar() {
    var ok = aceptado();
    gates.forEach(function (g) { if (g.tagName === 'BUTTON') g.disabled = !ok; else g.classList.toggle('bloq', !ok); g.setAttribute('aria-disabled', String(!ok)); });
  }
  cajas.forEach(function (c) { c.addEventListener('change', function () { cajas.forEach(function (o) { o.checked = c.checked; }); pintar(); }); });
  gates.forEach(function (g) {
    g.addEventListener('click', function (e) {
      if (aceptado()) return;
      e.preventDefault();
      var caja = cajas[0]; if (!caja) return;
      caja.closest('label').classList.add('pide'); caja.focus(); caja.scrollIntoView({ behavior: 'smooth', block: 'center' });
      setTimeout(function () { caja.closest('label').classList.remove('pide'); }, 1800);
    });
  });
  pintar();

  var f = document.getElementById('fContacto');
  if (f) f.addEventListener('submit', function (e) {
    e.preventDefault();
    var err = document.getElementById('cErr'), nombre = document.getElementById('cNombre').value.trim();
    if (!aceptado()) { err.textContent = 'Acepta el aviso de privacidad para continuar.'; err.hidden = false; return; }
    if (nombre.length < 2) { err.textContent = 'Escribe tu nombre.'; err.hidden = false; return; }
    err.hidden = true;
    var tema = document.getElementById('cArea').value, msg = document.getElementById('cMsg').value.trim();
    var texto = 'Hola, Morales Rossbach. Soy ' + nombre + '. Tema: ' + tema + '.' + (msg ? '\n' + msg : '') + '\n(Acepté el aviso de privacidad en su sitio.)';
    window.location.href = 'https://wa.me/' + (window.MR_WA || '') + '?text=' + encodeURIComponent(texto);
  });
})();
