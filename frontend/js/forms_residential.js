/* ============================================================
   REDESIGNED RESIDENTIAL FORM — Interactive Logic
   ============================================================ */

// ── Color Palettes Data ──
const RES_PALETTES = [
  {
    id: 'warm-neutral',
    name: 'Warm Neutral',
    nameAr: 'محايد دافئ',
    image: 'assets/Color Palette/01_Warm_Neutral.png',
    colors: ['#E7D7C9','#C5A98B','#8C6C43','#F6EFE9','#D1B492']
  },
  {
    id: 'modern-navy',
    name: 'Modern Navy',
    nameAr: 'الكحلي العصري',
    image: 'assets/Color Palette/02_Modern_Navy.png',
    colors: ['#162B4E','#FAF6F0','#CF5738','#EBDCCB','#275284']
  },
  {
    id: 'earth-tones',
    name: 'Earth Tones',
    nameAr: 'ألوان الأرض',
    image: 'assets/Color Palette/03_Earth_Tones.png',
    colors: ['#697B5E','#C2A782','#8A5836','#EAE3D9','#465D39']
  },
  {
    id: 'soft-pastels',
    name: 'Soft Pastels',
    nameAr: 'باستيل ناعم',
    image: 'assets/Color Palette/04_Soft_Pastel.png',
    colors: ['#D1C1D7','#BDD5E7','#EAD6C3','#EDE1EB','#DDEAF6']
  },
  {
    id: 'scandinavian',
    name: 'Scandinavian',
    nameAr: 'إسكندنافي',
    image: 'assets/Color Palette/05_Scandinavian.png',
    colors: ['#F5EFEA','#D0C4B8','#867C74','#FFFFFF','#B3A79D']
  },
  {
    id: 'bold-contrast',
    name: 'Bold Contrast',
    nameAr: 'تباين جريء',
    image: 'assets/Color Palette/06_Bold_Contrast.png',
    colors: ['#1D2630','#E5A524','#C95438','#FAF6F0','#636E7E']
  },
  {
    id: 'coastal',
    name: 'Coastal',
    nameAr: 'ساحلي',
    image: 'assets/Color Palette/07_Coastal.png',
    colors: ['#4A92D9','#EFE3CF','#237896','#FCFBF7','#7DC7EB']
  },
  {
    id: 'olive-cream',
    name: 'Olive & Cream',
    nameAr: 'زيتوني وكريمي',
    image: 'assets/Color Palette/08_Olive_Cream.png',
    colors: ['#687B5B','#F5EFE6','#BF9E76','#475C36','#E5D6C5']
  },
  {
    id: 'terracotta',
    name: 'Terracotta',
    nameAr: 'تيراكوتا',
    image: 'assets/Color Palette/09_Terracotta.png',
    colors: ['#CC563B','#EBD8C8','#8E5B37','#FAF6F0','#A14D28']
  },
];

let _resSelectedPalette = null;
let _resSelectedMood = null;
let _resAvoidColors = [];
let _resSelectedFurniture = [];
let _resSelectedPrefs = [];

window._roeyaSelectedPaletteMeta = null;
window._roeyaFormatPaletteValue = function (palette) {
  if (!palette) return '';
  const hexes = Array.isArray(palette.colors) ? palette.colors.join(', ') : '';
  return hexes ? `${palette.name} (${hexes})` : palette.name;
};

function resInitPalettes() {
  const grid = document.getElementById('res-palette-grid');
  if (!grid) return;
  grid.innerHTML = '';
  const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');

  RES_PALETTES.forEach(p => {
    const card = document.createElement('div');
    card.className = 'rc-palette-card';
    card.dataset.paletteId = p.id;
    if (_resSelectedPalette === p.id) {
      card.classList.add('selected');
    }
    card.onclick = () => resSelectPalette(p.id);

    const swatches = document.createElement('div');
    swatches.className = 'rc-palette-swatches';
    p.colors.forEach(c => {
      const s = document.createElement('span');
      s.style.background = c;
      swatches.appendChild(s);
    });

    const name = document.createElement('div');
    name.className = 'rc-palette-name';
    name.textContent = isAr ? (p.nameAr || p.name) : p.name;

    card.appendChild(swatches);
    card.appendChild(name);
    grid.appendChild(card);
  });

  // Sync preview panel
  resUpdatePalettePreview(_resSelectedPalette);

  // Show "Use reference image colors" if style ref was uploaded
  const refBtn = document.getElementById('res-use-ref-colors-btn');
  if (refBtn) {
    refBtn.style.display = 'none';
  }
}

function resUpdatePalettePreview(id) {
  const imgEl = document.getElementById('res-palette-preview-img');
  const badgeEl = document.getElementById('res-palette-preview-badge');
  const placeholderBg = document.getElementById('res-palette-placeholder-bg');
  const titleEl = document.getElementById('res-palette-preview-title');
  if (!titleEl) return;

  const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');

  if (!id) {
    if (imgEl) {
      imgEl.src = '';
      imgEl.style.display = 'none';
    }
    if (badgeEl) badgeEl.style.display = '';
    if (placeholderBg) placeholderBg.style.display = 'flex';
    titleEl.style.display = '';
    const descElReset = titleEl.nextElementSibling;
    if (descElReset) descElReset.style.display = '';
    titleEl.textContent = isAr ? 'لم تُختر لوحة بعد' : 'No palette selected yet';
    titleEl.setAttribute('data-i18n', 'rc_no_palette_yet');
    return;
  }

  if (id === 'suggest') {
    if (imgEl) {
      imgEl.src = '';
      imgEl.style.display = 'none';
    }
    if (badgeEl) badgeEl.style.display = '';
    if (placeholderBg) placeholderBg.style.display = 'flex';
    titleEl.textContent = isAr ? '✦ اقترح لي' : '✦ Suggest for me';
    titleEl.removeAttribute('data-i18n');
    return;
  }

  if (id === 'reference') {
    if (imgEl) {
      imgEl.src = '';
      imgEl.style.display = 'none';
      if (badgeEl) badgeEl.style.display = '';
      if (placeholderBg) placeholderBg.style.display = 'flex';
    }
    titleEl.textContent = isAr ? 'ألوان الصورة المرجعية' : 'Reference image colors';
    titleEl.removeAttribute('data-i18n');
    return;
  }

  const palette = RES_PALETTES.find(p => p.id === id);
  if (palette) {
    if (imgEl) {
      imgEl.src = palette.image;
      imgEl.style.display = 'block';
    }
    if (placeholderBg) placeholderBg.style.display = 'none';
    // Show badge as bottom-left name pill over the image
    if (badgeEl) {
      badgeEl.style.display = '';
      const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');
      const nameSpan = badgeEl.querySelector('span') || badgeEl;
      nameSpan.textContent = isAr ? (palette.nameAr || palette.name) : palette.name;
      nameSpan.removeAttribute('data-i18n');
    }
    // Hide extra text labels
    titleEl.style.display = 'none';
    const descEl = titleEl.nextElementSibling;
    if (descEl) descEl.style.display = 'none';
  }
}

function resOnColorDescInput(val) {
  window._roeyaSelectedPaletteMeta = null;
  // Store custom color description; also deselect any palette card
  window._roeyaCustomColors = val.trim() || null;
  if (val.trim()) {
    document.querySelectorAll('.rc-palette-card').forEach(c => c.classList.remove('selected'));
    document.querySelectorAll('.rc-pill--suggest, .rc-pill--ref').forEach(b => b.classList.remove('active'));
    _resSelectedPalette = 'custom';
    const hidden = document.getElementById('res-pref-colors-hidden');
    if (hidden) hidden.value = val.trim();
    resUpdatePalettePreview(null);
  }
}

function resSelectPalette(id) {
  _resSelectedPalette = id;
  // Update visual state
  document.querySelectorAll('.rc-palette-card').forEach(c => c.classList.remove('selected'));
  document.querySelectorAll('.rc-pill--suggest, .rc-pill--ref').forEach(b => b.classList.remove('active'));
  if (id === 'suggest') {
    document.querySelector('.rc-pill--suggest')?.classList.add('active');
  } else if (id === 'reference') {
    document.getElementById('res-use-ref-colors-btn')?.classList.add('active');
  } else {
    const card = document.querySelector(`.rc-palette-card[data-palette-id="${id}"]`);
    if (card) card.classList.add('selected');
  }

  // Update preview panel with the corresponding image & name
  resUpdatePalettePreview(id);

  // Update hidden input
  const hidden = document.getElementById('res-pref-colors-hidden');
  if (hidden) {
    if (id === 'suggest') {
      hidden.value = 'Suggest for me';
      window._roeyaSelectedPaletteMeta = null;
    } else if (id === 'reference') {
      hidden.value = 'Use reference image colors';
      window._roeyaSelectedPaletteMeta = null;
    } else {
      const palette = RES_PALETTES.find(p => p.id === id);
      hidden.value = window._roeyaFormatPaletteValue(palette);
      window._roeyaSelectedPaletteMeta = palette
        ? { id: palette.id, name: palette.name, colors: palette.colors || [], image: palette.image || '' }
        : null;
    }
  }
}

// ── Mood toggle buttons ──
function resInitMoodButtons() {
  document.querySelectorAll('#res-mood-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      if (_resSelectedMood === val) {
        _resSelectedMood = null;
        btn.classList.remove('active');
      } else {
        _resSelectedMood = val;
        document.querySelectorAll('#res-mood-group .rc-toggle-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      const hidden = document.getElementById('res-mood-hidden');
      if (hidden) hidden.value = _resSelectedMood || '';
    });
  });
}

// ── Avoid colors toggle ──
function resInitAvoidColors() {
  document.querySelectorAll('#res-avoid-colors-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _resAvoidColors.indexOf(val);
      if (idx > -1) {
        _resAvoidColors.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _resAvoidColors.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('res-avoid-colors-hidden');
      if (hidden) hidden.value = _resAvoidColors.join(', ');
    });
  });
}

// ── Preferences toggle ──
function resInitPrefs() {
  document.querySelectorAll('#res-prefs-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _resSelectedPrefs.indexOf(val);
      if (idx > -1) {
        _resSelectedPrefs.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _resSelectedPrefs.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('res-prefs-hidden');
      if (hidden) hidden.value = _resSelectedPrefs.join(', ');
    });
  });
}

// ── Furniture: dynamic items per room type ──
const RES_FURNITURE_BY_ROOM = {
  'Bedroom':        ['Bed', 'Wardrobe', 'Bedside Table', 'Dresser', 'Desk', 'Mirror', 'TV Unit', 'Bookshelf'],
  'Living Room':    ['Sofa', 'Armchairs', 'Coffee Table', 'TV Unit', 'Bookcase', 'Side Table', 'Console', 'Rug'],
  'Kitchen':        ['Cabinets', 'Countertop', 'Sink', 'Stove', 'Refrigerator', 'Kitchen Island', 'Dining Table', 'Chairs'],
  'Bathroom':       ['Sink', 'Toilet', 'Shower', 'Bathtub', 'Storage Unit', 'Mirror', 'Towel Rack'],
  'Dining Room':    ['Dining Table', 'Chairs', 'Buffet', 'Display Cabinet', 'Rug', 'Sideboard'],
  'Kids Room':      ['Bed', 'Wardrobe', 'Desk', 'Toy Storage', 'Bookshelf', 'Rug', 'Play Table'],
  'Balcony':        ['Outdoor Seating', 'Table', 'Planter', 'Swing', 'Rug', 'Sun Lounger'],
  'Full Apartment': ['Sofa', 'Dining Table', 'Bed', 'Wardrobe', 'TV Unit', 'Desk', 'Bookshelf', 'Console'],
  'Villa':          ['Sofa', 'Dining Table', 'Bed', 'Wardrobe', 'TV Unit', 'Desk', 'Bookshelf', 'Outdoor Seating'],
};

// Arabic labels for furniture items (value stays English for payload)
const RES_FURNITURE_AR = {
  'Bed': 'سرير', 'Wardrobe': 'خزانة ملابس', 'Bedside Table': 'طاولة سرير',
  'Dresser': 'تسريحة', 'Desk': 'مكتب', 'Mirror': 'مرآة', 'TV Unit': 'وحدة تلفاز',
  'Bookshelf': 'رف كتب', 'Sofa': 'أريكة', 'Armchairs': 'كراسي بذراعين',
  'Coffee Table': 'طاولة قهوة', 'Bookcase': 'خزانة كتب', 'Side Table': 'طاولة جانبية',
  'Console': 'طاولة كونسول', 'Rug': 'سجادة', 'Cabinets': 'خزائن', 'Countertop': 'سطح عمل',
  'Sink': 'حوض', 'Stove': 'موقد', 'Refrigerator': 'ثلاجة', 'Kitchen Island': 'جزيرة مطبخ',
  'Dining Table': 'طاولة طعام', 'Chairs': 'كراسي', 'Toilet': 'مرحاض', 'Shower': 'دش',
  'Bathtub': 'حوض استحمام', 'Storage Unit': 'وحدة تخزين', 'Towel Rack': 'عارضة مناشف',
  'Buffet': 'بوفيه', 'Display Cabinet': 'خزانة عرض', 'Sideboard': 'خزانة جانبية',
  'Toy Storage': 'تخزين ألعاب', 'Play Table': 'طاولة لعب', 'Outdoor Seating': 'جلسة خارجية',
  'Table': 'طاولة', 'Planter': 'أصيص نباتات', 'Swing': 'أرجوحة', 'Sun Lounger': 'كرسي شمس',
};

function resFurnitureLabel(item) {
  if (typeof currentLang !== 'undefined' && currentLang === 'ar') {
    return RES_FURNITURE_AR[item] || item;
  }
  // fallback: check html dir or body class
  if (document.body.classList.contains('rtl')) {
    return RES_FURNITURE_AR[item] || item;
  }
  return item;
}

// ── Inline furniture dropdown (Space Details card) ──

function resPopulateFurnitureOptions(roomType) {
  const wrap = document.getElementById('res-space-furniture-wrap');
  const optionsEl = document.getElementById('res-ff-options');
  const chipsEl = document.getElementById('res-ff-chips');
  if (!wrap || !optionsEl) return;

  if (!roomType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  // Clear previous selections
  _resSelectedFurniture = [];
  resUpdateFurnitureHidden();
  if (chipsEl) chipsEl.innerHTML = '';

  const items = RES_FURNITURE_BY_ROOM[roomType] || [];
  optionsEl.innerHTML = '';
  items.forEach(item => {
    const label = document.createElement('label');
    label.className = 'rc-ff-option';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.value = item;
    cb.addEventListener('change', () => resFurnitureOptionChanged(item, cb.checked));
    const span = document.createElement('span');
    span.textContent = resFurnitureLabel(item);
    label.appendChild(cb);
    label.appendChild(span);
    optionsEl.appendChild(label);
  });
}

function resFurnitureOptionChanged(item, checked) {
  if (checked) {
    if (!_resSelectedFurniture.includes(item)) _resSelectedFurniture.push(item);
  } else {
    _resSelectedFurniture = _resSelectedFurniture.filter(x => x !== item);
  }
  resRenderFurnitureChips();
  resUpdateFurnitureHidden();
}

function resRenderFurnitureChips() {
  const chipsEl = document.getElementById('res-ff-chips');
  if (!chipsEl) return;
  chipsEl.innerHTML = '';
  _resSelectedFurniture.forEach(item => {
    const chip = document.createElement('span');
    chip.className = 'rc-ff-chip';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Remove');
    btn.textContent = '×';
    btn.onclick = () => resFurnitureRemoveChip(item);
    chip.appendChild(document.createTextNode(resFurnitureLabel(item) + ' '));
    chip.appendChild(btn);
    chipsEl.appendChild(chip);
  });
}

function resFurnitureRemoveChip(item) {
  _resSelectedFurniture = _resSelectedFurniture.filter(x => x !== item);
  const optionsEl = document.getElementById('res-ff-options');
  if (optionsEl) {
    optionsEl.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      if (cb.value === item) cb.checked = false;
    });
  }
  resRenderFurnitureChips();
  resUpdateFurnitureHidden();
}

function resToggleFurnitureDropdown() {
  const dd = document.getElementById('res-ff-dropdown');
  if (!dd) return;
  const isOpen = dd.style.display !== 'none';
  dd.style.display = isOpen ? 'none' : '';
  if (!isOpen) {
    setTimeout(() => {
      function outsideClick(e) {
        const triggerWrap = document.querySelector('.rc-ff-dropdown-wrap');
        if (triggerWrap && !triggerWrap.contains(e.target)) {
          dd.style.display = 'none';
          document.removeEventListener('click', outsideClick);
        }
      }
      document.addEventListener('click', outsideClick);
    }, 0);
  }
}

function resSuggestFurnitureInline() {
  _resSelectedFurniture = [];
  const optionsEl = document.getElementById('res-ff-options');
  if (optionsEl) optionsEl.querySelectorAll('input').forEach(cb => { cb.checked = false; });
  resRenderFurnitureChips();
  const hidden = document.getElementById('res-furniture-hidden');
  if (hidden) hidden.value = 'Suggest for me';
}

function resToggleFurnitureOtherInline() {
  const wrap = document.getElementById('res-ff-other-wrap');
  if (!wrap) return;
  const isHidden = wrap.style.display === 'none' || wrap.style.display === '';
  wrap.style.display = isHidden ? '' : 'none';
  if (wrap.style.display !== 'none') {
    const inp = wrap.querySelector('input');
    if (inp) inp.focus();
  }
}

function resUpdateFurnitureHidden() {
  const hidden = document.getElementById('res-furniture-hidden');
  const otherInput = document.getElementById('res-ff-other-wrap') ?
    document.getElementById('res-ff-other-wrap').querySelector('input') :
    document.querySelector('[name="furnitureOther"]');
  const other = otherInput ? otherInput.value.trim() : '';
  let val = _resSelectedFurniture.join(', ');
  if (other) val += (val ? ', ' : '') + other;
  if (hidden) hidden.value = val;
}

function resSuggestMaterials() {
  const wrap = document.getElementById('res-materials-chips');
  if (wrap) {
    wrap.querySelectorAll('input[type="checkbox"]').forEach(cb => { cb.checked = false; });
  }
  // The backend can handle the absence of specific materials as "suggest"
}

// ── Auto-generate project name ──
function resAutoProjectName() {
  const spaceSelect = document.querySelector('#res-form [name="spaceType"]');
  const style = window._roeyaSelectedStyle || '';
  const space = spaceSelect ? spaceSelect.value : '';
  const hidden = document.getElementById('res-auto-project-name');
  if (!hidden) return;
  if (space) {
    const parts = [space];
    if (style) parts.push(style);
    parts.push('Design');
    hidden.value = parts.join(' ');
  } else {
    hidden.value = 'Residential Design';
  }
}

// ── Space type change handler ──
function onResSpaceTypeChange(select) {
  // Wet areas toggle
  const wetWrap = document.getElementById('res-wet-areas-wrap');
  if (wetWrap) {
    const val = select.value;
    const showWet = (val === 'Full Apartment' || val === 'Villa');
    wetWrap.style.display = showWet ? '' : 'none';
    if (!showWet) {
      wetWrap.querySelectorAll('input[type="checkbox"]').forEach(cb => { cb.checked = false; });
    }
  }
  // Populate furniture dropdown for selected space type
  resPopulateFurnitureOptions(select.value);
  // Auto-generate project name
  resAutoProjectName();
}

// ── Initialize all residential compact UI on page load ──
function resInitCompactForm() {
  resInitPalettes();
  resInitMoodButtons();
  resInitAvoidColors();
  resInitPrefs();
  // Furniture dropdown is hidden until a space type is selected
  resPopulateFurnitureOptions('');
}

