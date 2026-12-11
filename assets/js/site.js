(function () {
  var header = document.querySelector('.header');
  var cta = document.querySelector('.mobile-cta');
  var onScroll = function () {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle('is-stuck', y > 12);
    if (cta) cta.classList.toggle('show', y > 420);
  };
  onScroll();
  window.addEventListener('scroll', onScroll, { passive: true });

  var sheet = document.getElementById('sheet');
  var openBtn = document.getElementById('menuOpen');
  var closeBtn = document.getElementById('menuClose');
  function setSheet(open) {
    if (!sheet) return;
    sheet.classList.toggle('open', open);
    sheet.setAttribute('aria-hidden', open ? 'false' : 'true');
    document.body.style.overflow = open ? 'hidden' : '';
    if (open && closeBtn) closeBtn.focus();
    if (!open && openBtn) openBtn.focus();
  }
  if (openBtn) openBtn.addEventListener('click', function () { setSheet(true); });
  if (closeBtn) closeBtn.addEventListener('click', function () { setSheet(false); });
  if (sheet) {
    sheet.querySelectorAll('a').forEach(function (a) {
      a.addEventListener('click', function () { setSheet(false); });
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && sheet.classList.contains('open')) setSheet(false);
    });
  }

  var items = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window && items.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add('in');
          io.unobserve(en.target);
        }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  var year = document.getElementById('year');
  if (year) year.textContent = new Date().getFullYear();

  // order form -> WhatsApp with a prepared message
  var form = document.getElementById('orderForm');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var lang = document.documentElement.lang === 'en' ? 'en' : 'ar';
      var val = function (id) {
        var el = document.getElementById(id);
        return el && el.value ? el.value.trim() : '';
      };
      var lines = lang === 'en'
        ? ['Hello ALMOHANDIS SYSTEMS, I would like a quote.', '', 'Name: ' + val('fName'), 'Project type: ' + val('fType'), 'Budget: ' + val('fBudget'), 'Details: ' + val('fDetails')]
        : ['مرحباً ALMOHANDIS SYSTEMS، أريد عرض سعر لمشروع.', '', 'الاسم: ' + val('fName'), 'نوع المشروع: ' + val('fType'), 'الميزانية: ' + val('fBudget'), 'التفاصيل: ' + val('fDetails')];
      var text = lines.join('\n').replace(/\n{2,}/g, '\n');
      window.open('https://wa.me/201013376681?text=' + encodeURIComponent(text), '_blank', 'noopener');
      if (window.umami) window.umami.track('whatsapp');
    });
  }
  // WhatsApp click tracking for Umami
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href*="wa.me"],a[href*="api.whatsapp.com"],a[href^="whatsapp:"]') : null;
    if (a && window.umami) window.umami.track('whatsapp');
  }, true);
})();
