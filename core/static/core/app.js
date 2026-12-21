/* سلوكيات عامة: صفوف الأطراف، إظهار/إخفاء الحقول الشرطية، تكبير مربعات النص تلقائيا */
(function () {
  // ---- تصفية الإدخال: أرقام فقط / حروف عربية وإنجليزية فقط ----
  var FILTERS = {
    digits: /[^0-9]/g,
    letters: /[^A-Za-z\u0621-\u063A\u0641-\u064A\u064B-\u0652\u0670-\u06D3\s]/g
  };
  var AR_DIGITS = /[\u0660-\u0669\u06F0-\u06F9]/g;
  document.addEventListener('input', function (e) {
    var el = e.target, re = el.dataset && FILTERS[el.dataset.filter];
    if (!re) return;
    var v = el.value;
    if (el.dataset.filter === 'digits') v = v.replace(AR_DIGITS, function (d) { return String(d.charCodeAt(0) & 15); });
    v = v.replace(re, '');
    if (v !== el.value) el.value = v;
  });

  // ---- صفوف الأطراف ----
  function wireRow(row) {
    var radios = row.querySelectorAll('[data-type]');
    var hidden = row.querySelector('[data-type-hidden]');
    function apply() {
      var isEntity = false;
      radios.forEach(function (r) { if (r.checked && r.value === 'entity') isEntity = true; });
      if (hidden) hidden.value = isEntity ? 'entity' : 'person';
      row.querySelectorAll('[data-person]').forEach(function (el) { el.style.display = isEntity ? 'none' : ''; });
      row.querySelectorAll('[data-entity]').forEach(function (el) { el.style.display = isEntity ? '' : 'none'; });
    }
    radios.forEach(function (r) { r.addEventListener('change', apply); });
    apply();
    var more = row.querySelector('[data-more]');
    if (more) more.addEventListener('click', function () { row.classList.toggle('expanded'); });
    var rm = row.querySelector('[data-rm]');
    if (rm) rm.addEventListener('click', function () {
      var list = row.parentElement;
      row.remove();
      if (list && list.children.length === 0 && list.dataset.min === '1') addRow(list);
    });
  }

  var counter = 1000;
  function addRow(list) {
    var tpl = document.getElementById('tpl-' + list.dataset.prefix);
    if (!tpl) return;
    var html = tpl.innerHTML.replace(/__IDX__/g, String(++counter));
    var div = document.createElement('div');
    div.innerHTML = html.trim();
    var row = div.firstElementChild;
    list.appendChild(row);
    wireRow(row);
    var first = row.querySelector('input[type=text]');
    if (first) first.focus();
  }

  document.querySelectorAll('[data-party-list]').forEach(function (list) {
    list.querySelectorAll('[data-row]').forEach(wireRow);
    var add = document.querySelector('[data-add="' + list.dataset.prefix + '"]');
    if (add) add.addEventListener('click', function () { addRow(list); });
  });

  // ---- الحقول الشرطية ----
  function applyShowIf() {
    document.querySelectorAll('[data-show-if]').forEach(function (el) {
      var cond = el.dataset.showIf.split('=');
      var field = document.querySelector('[name="' + cond[0] + '"]');
      if (!field) return;
      var val = field.type === 'checkbox' ? (field.checked ? 'on' : '') : field.value;
      var ok = cond.length > 1 ? val === cond[1] : !!val;
      el.style.display = ok ? '' : 'none';
    });
  }
  document.addEventListener('change', applyShowIf);
  applyShowIf();

  // ---- مربعات نص تتمدد ----
  function grow(t) { t.style.height = 'auto'; t.style.height = (t.scrollHeight + 2) + 'px'; }
  document.querySelectorAll('textarea[data-grow]').forEach(function (t) { grow(t); t.addEventListener('input', function () { grow(t); }); });
  window.katibGrow = grow;
})();
