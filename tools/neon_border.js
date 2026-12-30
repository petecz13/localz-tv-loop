// Localz TV loop: neon border around every slide, colored by venue.
// Injected into deploy/loop.html by tools/neon_border.py.
(function () {
  var SAFE = 0.92;              // must match neon_border.py
  // Beach Bar = red, white and blue. Localz = blue and gold.
  var THEMES = {
    localz: { s: [[0, '#2f8bff'], [.35, '#2f8bff'], [.65, '#ffb52e'], [1, '#ffb52e']], bg: ['#071a3a', '#2e1e04'] },
    beach:  { s: [[0, '#ff2438'], [.3, '#ff2438'], [.42, '#ffffff'], [.58, '#ffffff'], [.7, '#2f7bff'], [1, '#2f7bff']], bg: ['#2e0710', '#07193c'] },
    both:   { s: [[0, '#2f8bff'], [.2, '#2f8bff'], [.35, '#ffb52e'], [.47, '#ffb52e'], [.56, '#ff2438'], [.7, '#ff2438'], [.8, '#ffffff'], [.9, '#2f7bff'], [1, '#2f7bff']], bg: ['#071a3a', '#07193c'] }
  };
  // Picture frames (drawn by make_frames.py): court maple on hot food, turf on football.
  var FRAMES = { wood: 'uploads/frame-court.webp', turf: 'uploads/frame-turf.webp' };
  function themeFor(label) {
    if (/Gameday|Bulls|Bucs|Watch Party|Football|Bowl/i.test(label)) return 'turf';
    if (/Burger|Philly|Cheesesteak|Steak|\bDog\b|Wingz|Totz|Skins|Pretzel|Pickles|Chicken Club|Hot Honey/i.test(label) && !/Friday/i.test(label)) return 'wood';
    if (/Localz \+/i.test(label)) return 'both';
    return /Beach Bar|Arcade|Uncle\s*Sam/i.test(label) ? 'beach' : 'localz';
  }
  var W = 1920, H = 1080, T = 9;
  var x = W * (1 - SAFE) / 2 - T / 2, y = H * (1 - SAFE) / 2 - T / 2;
  var rect = 'x="' + x + '" y="' + y + '" width="' + (W - 2 * x) + '" height="' + (H - 2 * y) + '" rx="12" fill="none"';
  var css = document.createElement('style');
  css.textContent =
    '.nb-bg,.nb-fr{position:fixed;inset:0;opacity:0;transition:opacity 1s ease;pointer-events:none}' +
    '.nb-bg{z-index:0}.nb-fr{z-index:40}.nb-on{opacity:1}' +
    '.nb-fr svg{position:absolute;inset:0;width:100%;height:100%}' +
    '.nb-fr .halo{animation:nb-pulse 5s ease-in-out infinite;will-change:opacity}' +
    '@keyframes nb-pulse{0%,100%{opacity:1}50%{opacity:.6}}';
  document.head.appendChild(css);
  var stage = document.getElementById('stage'), layers = {};
  Object.keys(THEMES).forEach(function (k) {
    var t = THEMES[k], bg = document.createElement('div'), fr = document.createElement('div');
    bg.className = 'nb-bg'; fr.className = 'nb-fr';
    bg.style.background = 'linear-gradient(100deg,' + t.bg[0] + ',#05070d 50%,' + t.bg[1] + ')';
    var grad = '<defs><linearGradient id="nbg-' + k + '" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="1920" y2="0">' +
      t.s.map(function (p) { return '<stop offset="' + p[0] + '" stop-color="' + p[1] + '"/>'; }).join('') +
      '</linearGradient><filter id="nbf-' + k + '" x="-5%" y="-8%" width="110%" height="116%"><feGaussianBlur stdDeviation="13"/></filter>' +
      '<filter id="nbs-' + k + '" x="-5%" y="-8%" width="110%" height="116%"><feGaussianBlur stdDeviation="4"/></filter></defs>';
    var s = 'stroke="url(#nbg-' + k + ')"', box = '<svg viewBox="0 0 1920 1080">';
    fr.innerHTML =
      '<svg class="halo" viewBox="0 0 1920 1080">' + grad +
        '<rect ' + rect + ' ' + s + ' stroke-width="26" filter="url(#nbf-' + k + ')"/>' +
        '<rect ' + rect + ' ' + s + ' stroke-width="14" filter="url(#nbs-' + k + ')"/></svg>' +
      box + '<rect ' + rect + ' ' + s + ' stroke-width="' + T + '"/>' +
        '<rect ' + rect + ' stroke="#fff" stroke-opacity=".88" stroke-width="3"/></svg>';
    stage.insertBefore(bg, stage.firstChild);
    document.body.appendChild(fr);
    layers[k] = [bg, fr];
  });
  Object.keys(FRAMES).forEach(function (k) {
    var im = document.createElement('img');
    im.className = 'nb-fr'; im.src = FRAMES[k]; im.alt = '';
    im.style.cssText = 'width:100%;height:100%';
    document.body.appendChild(im);
    layers[k] = [im];
  });
  // Wood and turf need a wider edge, so those slides sit a little smaller.
  window.__frameScale = function (label) {
    var k = themeFor(label || '');
    return (k === 'wood' ? 0.88 : k === 'turf' ? 0.86 : SAFE) / SAFE;
  };
  window.__neon = function (label) {
    var on = themeFor(label || '');
    Object.keys(layers).forEach(function (k) {
      layers[k].forEach(function (d) { d.classList.toggle('nb-on', k === on); });
    });
  };
})();
