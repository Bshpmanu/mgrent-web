'use strict';
// Botón flotante de WhatsApp. Un clic abre el chat; la primera vez pide aceptar el aviso de privacidad.
(function () {
  var s = document.currentScript, num = (s && s.getAttribute('data-wa')) || window.MR_WA || '';
  if (!num) return;
  var mg = document.body.classList.contains('mgsite');
  var CLAVE = 'mr_aviso_ok';
  var texto = (mg ? 'Hola, MG Rent.' : 'Hola, Morales Rossbach.') + ' Quisiera información.\n(Acepté el aviso de privacidad en su sitio.)';
  var url = 'https://wa.me/' + num + '?text=' + encodeURIComponent(texto);

  function leer() { try { return localStorage.getItem(CLAVE) === '1'; } catch (e) { return false; } }
  function guardar() { try { localStorage.setItem(CLAVE, '1'); } catch (e) {} }
  function aceptado() {
    return leer() || Array.prototype.some.call(document.querySelectorAll('.gate-ok'), function (c) { return c.checked; });
  }
  function abrir() { guardar(); window.open(url, '_blank', 'noopener'); cerrar(); }

  var caja = document.createElement('div');
  caja.className = 'waf';
  caja.innerHTML =
    '<div class="waf-pop" id="wafPop" role="dialog" aria-label="Escríbenos por WhatsApp" hidden>' +
      '<p>Te atendemos por WhatsApp. Al continuar aceptas nuestro <a href="aviso-de-privacidad.html" target="_blank" rel="noopener">aviso de privacidad</a>.</p>' +
      '<button type="button" class="waf-ok">Acepto y abrir WhatsApp</button>' +
    '</div>' +
    '<button type="button" class="waf-btn" aria-haspopup="dialog" aria-controls="wafPop" aria-label="Escríbenos por WhatsApp">' +
      '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 18.5V6.8A2.8 2.8 0 0 1 6.8 4h10.4A2.8 2.8 0 0 1 20 6.8v6.9a2.8 2.8 0 0 1-2.8 2.8H8.6L4 20.5z"/><path d="M8.5 9.3h7M8.5 12.6h4.6"/></svg>' +
      '<span>WhatsApp</span>' +
    '</button>';
  document.body.appendChild(caja);

  var pop = caja.querySelector('.waf-pop'), btn = caja.querySelector('.waf-btn');
  function cerrar() { pop.hidden = true; btn.setAttribute('aria-expanded', 'false'); }
  btn.addEventListener('click', function () {
    if (aceptado()) { abrir(); return; }
    pop.hidden = !pop.hidden;
    btn.setAttribute('aria-expanded', String(!pop.hidden));
    if (!pop.hidden) caja.querySelector('.waf-ok').focus();
  });
  caja.querySelector('.waf-ok').addEventListener('click', abrir);
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') cerrar(); });
  document.addEventListener('click', function (e) { if (!caja.contains(e.target)) cerrar(); });
})();
