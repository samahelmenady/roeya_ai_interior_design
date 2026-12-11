/* ============================================================
   REDESIGNED COMMERCIAL FORM — Interactive Logic
   ============================================================ */

// ── Equipment per business type ──
const COM_EQUIPMENT_BY_TYPE = {
  'Café':                  ['Coffee Machine', 'Counter / Bar', 'Display Case', 'Dining Tables', 'Chairs', 'Sofa Seating', 'Shelves', 'Cashier Unit', 'Chalkboard / Menu Board'],
  'Restaurant':            ['Dining Tables', 'Chairs', 'Bar Counter', 'Booth Seating', 'Service Station', 'Display Shelves', 'Cashier Unit', 'Outdoor Furniture'],
  'Retail / Clothing Store':['Display Racks', 'Shelving Units', 'Fitting Rooms', 'Cashier Counter', 'Mannequins', 'Mirrors', 'Seating', 'Window Display'],
  'Beauty Salon':          ['Styling Chairs', 'Wash Stations', 'Reception Desk', 'Waiting Sofa', 'Trolleys', 'Mirrors', 'Storage Cabinets', 'Retail Display'],
  'Clinic':                ['Reception Desk', 'Waiting Chairs', 'Examination Bed', 'Doctor Desk', 'Medical Storage', 'Patient Chairs', 'Shelving'],
  'Showroom':              ['Display Platforms', 'Product Shelves', 'Reception Desk', 'Seating Area', 'Lighting Rigs', 'Storage', 'Digital Displays'],
  'Pharmacy':              ['Dispensary Counter', 'Display Shelves', 'Waiting Area', 'Consultation Desk', 'Refrigerated Units', 'Storage Cabinets'],
  'Bookstore':             ['Bookshelves', 'Display Tables', 'Reading Nooks', 'Cashier Counter', 'Seating', 'Storage', 'Magazine Racks'],
  'Gym / Fitness':         ['Cardio Machines', 'Free Weights Area', 'Reception Desk', 'Lockers', 'Stretching Area', 'Mirrors', 'Storage'],
  'Other':                 ['Reception Desk', 'Seating Area', 'Display Units', 'Counter', 'Storage', 'Shelving'],
};

// Arabic labels for commercial equipment
const COM_EQUIPMENT_AR = {
  'Coffee Machine': 'ماكينة قهوة', 'Counter / Bar': 'كاونتر / بار', 'Display Case': 'خزانة عرض',
  'Dining Tables': 'طاولات طعام', 'Chairs': 'كراسي', 'Sofa Seating': 'كنبة / جلسة',
  'Shelves': 'أرفف', 'Cashier Unit': 'وحدة كاشير', 'Chalkboard / Menu Board': 'لوحة المينيو',
  'Bar Counter': 'كاونتر بار', 'Booth Seating': 'مقاعد بوث', 'Service Station': 'ستاند خدمة',
  'Display Shelves': 'أرفف عرض', 'Outdoor Furniture': 'أثاث خارجي',
  'Display Racks': 'حوامل عرض', 'Shelving Units': 'وحدات أرفف', 'Fitting Rooms': 'غرف القياس',
  'Cashier Counter': 'كاونتر كاشير', 'Mannequins': 'مانيكانات', 'Mirrors': 'مرايا',
  'Seating': 'جلسة', 'Window Display': 'واجهة عرض',
  'Styling Chairs': 'كراسي التصفيف', 'Wash Stations': 'مغاسل', 'Reception Desk': 'مكتب استقبال',
  'Waiting Sofa': 'كنبة انتظار', 'Trolleys': 'ترولي', 'Storage Cabinets': 'خزائن تخزين',
  'Retail Display': 'عرض منتجات',
  'Waiting Chairs': 'كراسي انتظار', 'Examination Bed': 'سرير فحص', 'Doctor Desk': 'مكتب طبيب',
  'Medical Storage': 'تخزين طبي', 'Patient Chairs': 'كراسي مرضى',
  'Display Platforms': 'منصات عرض', 'Lighting Rigs': 'حوامل إضاءة', 'Storage': 'تخزين',
  'Digital Displays': 'شاشات رقمية',
  'Dispensary Counter': 'كاونتر صيدلية', 'Consultation Desk': 'مكتب استشارة',
  'Refrigerated Units': 'وحدات تبريد',
  'Bookshelves': 'أرفف كتب', 'Display Tables': 'طاولات عرض', 'Reading Nooks': 'ركن قراءة',
  'Magazine Racks': 'حوامل مجلات',
  'Cardio Machines': 'أجهزة كارديو', 'Free Weights Area': 'منطقة أوزان حرة',
  'Lockers': 'خزائن', 'Stretching Area': 'منطقة إطالة',
  'Counter': 'كاونتر', 'Display Units': 'وحدات عرض',
  'Seating Area': 'منطقة جلوس',
};

// Zones per business type (for the dynamic zones row)
const COM_ZONES_BY_TYPE = {
  'Café':                  ['Seating Area', 'Cashier', 'Display Area', 'Reception', 'Photo Spot', 'Storage', 'Outdoor / Terrace'],
  'Restaurant':            ['Dining Area', 'Bar', 'Waiting Area', 'Cashier', 'Private Dining', 'Storage', 'Outdoor / Terrace'],
  'Retail / Clothing Store':['Display Area', 'Fitting Rooms', 'Cashier', 'Reception', 'Storage', 'Window Display'],
  'Beauty Salon':          ['Reception', 'Waiting Area', 'Styling Zone', 'Wash Zone', 'Display / Retail', 'Storage'],
  'Clinic':                ['Reception', 'Waiting Area', 'Examination Room', 'Doctor Office', 'Storage'],
  'Showroom':              ['Reception', 'Display Area', 'Seating Area', 'Demo Zone', 'Storage'],
  'Pharmacy':              ['Dispensary', 'Waiting Area', 'Consultation', 'Display / OTC', 'Storage'],
  'Bookstore':             ['Display Area', 'Cashier', 'Reading Area', 'Storage'],
  'Gym / Fitness':         ['Cardio Area', 'Weights Area', 'Stretching Area', 'Reception', 'Lockers', 'Storage'],
  'Other':                 ['Reception', 'Waiting Area', 'Display Area', 'Cashier', 'Storage'],
};

const COM_ZONES_AR = {
  'Seating Area': 'منطقة جلوس', 'Cashier': 'كاشير', 'Display Area': 'منطقة عرض',
  'Reception': 'استقبال', 'Photo Spot': 'منطقة تصوير', 'Storage': 'تخزين',
  'Outdoor / Terrace': 'خارجي / تراس', 'Dining Area': 'منطقة طعام', 'Bar': 'بار',
  'Waiting Area': 'منطقة انتظار', 'Private Dining': 'غرفة VIP', 'Display Shelves': 'أرفف عرض',
  'Fitting Rooms': 'غرف القياس', 'Window Display': 'واجهة عرض', 'Styling Zone': 'منطقة تصفيف',
  'Wash Zone': 'منطقة غسيل', 'Display / Retail': 'عرض منتجات', 'Examination Room': 'غرفة فحص',
  'Doctor Office': 'مكتب طبيب', 'Demo Zone': 'منطقة عرض تجريبي', 'Dispensary': 'صيدلية',
  'Consultation': 'استشارة', 'Display / OTC': 'عرض أدوية', 'Reading Area': 'ركن قراءة',
  'Cardio Area': 'منطقة كارديو', 'Weights Area': 'منطقة أوزان', 'Stretching Area': 'منطقة إطالة',
  'Lockers': 'خزائن',
};

let _comSelectedPalette = null;
let _comSelectedMood = null;
let _comAvoidColors = [];
let _comSelectedEquipment = [];
let _comSelectedPrefs = [];

// ── Style banner (mirrors residential) ──
function updateComStyleBanner() {
  const t = translations[currentLang];
  const banner     = document.getElementById('com-style-banner');
  const styleText  = document.getElementById('com-style-banner-text');
  const sourceText = document.getElementById('com-style-banner-source');
  if (!banner || !styleText) return;

  const selectedStyle = window._roeyaSelectedStyle || null;

  if (selectedStyle) {
    styleText.textContent  = selectedStyle;
    sourceText.textContent = t.res_style_banner_set;
    banner.style.display   = '';
  } else {
    banner.style.display   = 'none';
  }
}

function comChangeStyle() {
  _prevStepBeforeForm = 'style';
  showSection('select-style');
}

// ── Palette grid (mirrors residential) ──
function comInitPalettes() {
  const grid = document.getElementById('com-palette-grid');
  if (!grid) return;
  grid.innerHTML = '';
  const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');

  RES_PALETTES.forEach(p => {
    const card = document.createElement('div');
    card.className = 'rc-palette-card';
    card.dataset.paletteId = p.id;
    if (_comSelectedPalette === p.id) card.classList.add('selected');
    card.onclick = () => comSelectPalette(p.id);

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

  comUpdatePalettePreview(_comSelectedPalette);

  const refBtn  = document.getElementById('com-use-ref-colors-btn');
  const logoBtn = document.getElementById('com-use-logo-colors-btn');
  if (refBtn)  refBtn.style.display  = 'none';
  if (logoBtn) logoBtn.style.display = window._roeyaBrandLogoB64 ? '' : 'none';
}

function comUpdatePalettePreview(id) {
  const imgEl        = document.getElementById('com-palette-preview-img');
  const badgeEl      = document.getElementById('com-palette-preview-badge');
  const placeholderBg= document.getElementById('com-palette-placeholder-bg');
  const titleEl      = document.getElementById('com-palette-preview-title');
  if (!titleEl) return;

  const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');

  if (!id) {
    if (imgEl) { imgEl.src = ''; imgEl.style.display = 'none'; }
    if (badgeEl) badgeEl.style.display = '';
    if (placeholderBg) placeholderBg.style.display = 'flex';
    titleEl.style.display = '';
    const descElReset = titleEl.nextElementSibling;
    if (descElReset) descElReset.style.display = '';
    titleEl.textContent = isAr ? 'لم تُختر لوحة بعد' : 'No palette selected yet';
    return;
  }

  if (id === 'suggest') {
    if (imgEl) { imgEl.src = ''; imgEl.style.display = 'none'; }
    if (badgeEl) badgeEl.style.display = '';
    if (placeholderBg) placeholderBg.style.display = 'flex';
    titleEl.textContent = isAr ? '✦ اقترح لي' : '✦ Suggest for me';
    titleEl.removeAttribute('data-i18n');
    return;
  }

  if (id === 'reference' || id === 'logo') {
    const src = id === 'logo' ? window._roeyaBrandLogoB64 : null;
    if (imgEl && src) {
      imgEl.src = src;
      imgEl.style.display = 'block';
      if (badgeEl) badgeEl.style.display = 'none';
      if (placeholderBg) placeholderBg.style.display = 'none';
    } else if (imgEl) {
      imgEl.src = '';
      imgEl.style.display = 'none';
      if (badgeEl) badgeEl.style.display = '';
      if (placeholderBg) placeholderBg.style.display = 'flex';
    }
    titleEl.textContent = isAr
      ? (id === 'logo' ? 'ألوان الشعار' : 'ألوان الصورة المرجعية')
      : (id === 'logo' ? 'Brand logo colors' : 'Reference image colors');
    titleEl.removeAttribute('data-i18n');
    return;
  }

  const palette = RES_PALETTES.find(p => p.id === id);
  if (palette) {
    if (imgEl) { imgEl.src = palette.image; imgEl.style.display = 'block'; }
    if (placeholderBg) placeholderBg.style.display = 'none';
    if (badgeEl) {
      badgeEl.style.display = '';
      const nameSpan = badgeEl.querySelector('span') || badgeEl;
      nameSpan.textContent = isAr ? (palette.nameAr || palette.name) : palette.name;
      nameSpan.removeAttribute('data-i18n');
    }
    titleEl.style.display = 'none';
    const descEl = titleEl.nextElementSibling;
    if (descEl) descEl.style.display = 'none';
  }
}

function comOnColorDescInput(val) {
  window._roeyaSelectedPaletteMeta = null;
  window._comCustomColors = val.trim() || null;
  if (val.trim()) {
    document.querySelectorAll('#com-palette-grid .rc-palette-card').forEach(c => c.classList.remove('selected'));
    _comSelectedPalette = 'custom';
    const hidden = document.getElementById('com-pref-colors-hidden');
    if (hidden) hidden.value = val.trim();
    comUpdatePalettePreview(null);
  }
}

function comSelectPalette(id) {
  _comSelectedPalette = id;
  document.querySelectorAll('#com-palette-grid .rc-palette-card').forEach(c => c.classList.remove('selected'));
  document.querySelectorAll('#com-use-ref-colors-btn, #com-use-logo-colors-btn').forEach(b => b.classList.remove('active'));
  const suggestBtn = document.querySelector('#form-commercial .rc-pill--suggest');
  if (suggestBtn) suggestBtn.classList.remove('active');

  if (id === 'suggest') {
    if (suggestBtn) suggestBtn.classList.add('active');
  } else if (id === 'reference') {
    document.getElementById('com-use-ref-colors-btn')?.classList.add('active');
  } else if (id === 'logo') {
    document.getElementById('com-use-logo-colors-btn')?.classList.add('active');
  } else {
    const card = document.querySelector(`#com-palette-grid .rc-palette-card[data-palette-id="${id}"]`);
    if (card) card.classList.add('selected');
  }

  comUpdatePalettePreview(id);

  const hidden = document.getElementById('com-pref-colors-hidden');
  if (hidden) {
    if (id === 'suggest') { hidden.value = 'Suggest for me'; window._roeyaSelectedPaletteMeta = null; }
    else if (id === 'reference') { hidden.value = 'Use reference image colors'; window._roeyaSelectedPaletteMeta = null; }
    else if (id === 'logo') { hidden.value = 'Use brand logo colors'; window._roeyaSelectedPaletteMeta = null; }
    else {
      const palette = RES_PALETTES.find(p => p.id === id);
      hidden.value = window._roeyaFormatPaletteValue ? window._roeyaFormatPaletteValue(palette) : (palette ? palette.name : '');
      window._roeyaSelectedPaletteMeta = palette
        ? { id: palette.id, name: palette.name, colors: palette.colors || [], image: palette.image || '' }
        : null;
    }
  }
}

// ── Mood toggle ──
function comInitMoodButtons() {
  document.querySelectorAll('#com-mood-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      if (_comSelectedMood === val) {
        _comSelectedMood = null;
        btn.classList.remove('active');
      } else {
        _comSelectedMood = val;
        document.querySelectorAll('#com-mood-group .rc-toggle-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      const hidden = document.getElementById('com-mood-hidden');
      if (hidden) hidden.value = _comSelectedMood || '';
    });
  });
}

// ── Avoid colors toggle ──
function comInitAvoidColors() {
  document.querySelectorAll('#com-avoid-colors-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _comAvoidColors.indexOf(val);
      if (idx > -1) {
        _comAvoidColors.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _comAvoidColors.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('com-avoid-colors-hidden');
      if (hidden) hidden.value = _comAvoidColors.join(', ');
    });
  });
}

// ── Preferences toggle ──
function comInitPrefs() {
  document.querySelectorAll('#com-prefs-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _comSelectedPrefs.indexOf(val);
      if (idx > -1) {
        _comSelectedPrefs.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _comSelectedPrefs.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('com-prefs-hidden');
      if (hidden) hidden.value = _comSelectedPrefs.join(', ');
    });
  });
}

// ── Equipment label helper ──
function comEquipmentLabel(item) {
  if ((typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl')) {
    return COM_EQUIPMENT_AR[item] || item;
  }
  return item;
}

function comZoneLabel(zone) {
  if ((typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl')) {
    return COM_ZONES_AR[zone] || zone;
  }
  return zone;
}

// ── Equipment dropdown ──
function comPopulateEquipment(businessType) {
  const wrap      = document.getElementById('com-space-equipment-wrap');
  const optionsEl = document.getElementById('com-eq-options');
  const chipsEl   = document.getElementById('com-eq-chips');
  if (!wrap || !optionsEl) return;

  if (!businessType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  _comSelectedEquipment = [];
  comUpdateEquipmentHidden();
  if (chipsEl) chipsEl.innerHTML = '';

  const items = COM_EQUIPMENT_BY_TYPE[businessType] || COM_EQUIPMENT_BY_TYPE['Other'];
  optionsEl.innerHTML = '';
  items.forEach(item => {
    const label = document.createElement('label');
    label.className = 'rc-ff-option';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.value = item;
    cb.addEventListener('change', () => comEquipmentOptionChanged(item, cb.checked));
    const span = document.createElement('span');
    span.textContent = comEquipmentLabel(item);
    label.appendChild(cb);
    label.appendChild(span);
    optionsEl.appendChild(label);
  });
}

function comEquipmentOptionChanged(item, checked) {
  if (checked) {
    if (!_comSelectedEquipment.includes(item)) _comSelectedEquipment.push(item);
  } else {
    _comSelectedEquipment = _comSelectedEquipment.filter(x => x !== item);
  }
  comRenderEquipmentChips();
  comUpdateEquipmentHidden();
}

function comRenderEquipmentChips() {
  const chipsEl = document.getElementById('com-eq-chips');
  if (!chipsEl) return;
  chipsEl.innerHTML = '';
  _comSelectedEquipment.forEach(item => {
    const chip = document.createElement('span');
    chip.className = 'rc-ff-chip';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Remove');
    btn.textContent = '×';
    btn.onclick = () => comEquipmentRemoveChip(item);
    chip.appendChild(document.createTextNode(comEquipmentLabel(item) + ' '));
    chip.appendChild(btn);
    chipsEl.appendChild(chip);
  });
}

function comEquipmentRemoveChip(item) {
  _comSelectedEquipment = _comSelectedEquipment.filter(x => x !== item);
  const optionsEl = document.getElementById('com-eq-options');
  if (optionsEl) {
    optionsEl.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      if (cb.value === item) cb.checked = false;
    });
  }
  comRenderEquipmentChips();
  comUpdateEquipmentHidden();
}

function comToggleEquipmentDropdown() {
  const dd = document.getElementById('com-eq-dropdown');
  if (!dd) return;
  const isOpen = dd.style.display !== 'none';
  dd.style.display = isOpen ? 'none' : '';
  if (!isOpen) {
    setTimeout(() => {
      function outsideClick(e) {
        const triggerWrap = document.querySelector('#com-space-equipment-wrap .rc-ff-dropdown-wrap');
        if (triggerWrap && !triggerWrap.contains(e.target)) {
          dd.style.display = 'none';
          document.removeEventListener('click', outsideClick);
        }
      }
      document.addEventListener('click', outsideClick);
    }, 0);
  }
}

function comSuggestEquipment() {
  _comSelectedEquipment = [];
  const optionsEl = document.getElementById('com-eq-options');
  if (optionsEl) optionsEl.querySelectorAll('input').forEach(cb => { cb.checked = false; });
  comRenderEquipmentChips();
  const hidden = document.getElementById('com-equipment-hidden');
  if (hidden) hidden.value = 'Suggest for me';
}

function comToggleEquipmentOther() {
  const wrap = document.getElementById('com-eq-other-wrap');
  if (!wrap) return;
  const isHidden = wrap.style.display === 'none' || wrap.style.display === '';
  wrap.style.display = isHidden ? '' : 'none';
  if (wrap.style.display !== 'none') {
    const inp = wrap.querySelector('input');
    if (inp) inp.focus();
  }
}

function comUpdateEquipmentHidden() {
  const hidden = document.getElementById('com-equipment-hidden');
  const otherWrap = document.getElementById('com-eq-other-wrap');
  const otherInput = otherWrap ? otherWrap.querySelector('input') : null;
  const other = otherInput ? otherInput.value.trim() : '';
  let val = _comSelectedEquipment.join(', ');
  if (other) val += (val ? ', ' : '') + other;
  if (hidden) hidden.value = val;
}

function comSuggestMaterials() {
  const wrap = document.getElementById('com-materials-chips');
  if (wrap) wrap.querySelectorAll('input[type="checkbox"]').forEach(cb => { cb.checked = false; });
}

// ── Zones row ──
function comPopulateZones(businessType) {
  const wrap = document.getElementById('com-zones-wrap');
  const row  = document.getElementById('com-zones-row');
  if (!wrap || !row) return;

  if (!businessType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  const zones = COM_ZONES_BY_TYPE[businessType] || COM_ZONES_BY_TYPE['Other'];
  row.innerHTML = '';
  zones.forEach(zone => {
    const label = document.createElement('label');
    label.className = 'check-item';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.name = 'zones';
    cb.value = zone;
    const span = document.createElement('span');
    span.textContent = comZoneLabel(zone);
    label.appendChild(cb);
    label.appendChild(span);
    row.appendChild(label);
  });
}

// ── Auto-generate project name ──
function comAutoProjectName() {
  const typeSelect = document.querySelector('#com-form [name="businessType"]');
  const style      = window._roeyaSelectedStyle || '';
  const type       = typeSelect ? typeSelect.value : '';
  const hidden     = document.getElementById('com-auto-project-name');
  if (!hidden) return;
  if (type) {
    const parts = [type];
    if (style) parts.push(style);
    parts.push('Design');
    hidden.value = parts.join(' ');
  } else {
    hidden.value = 'Commercial Design';
  }
}

// ── Space type change handler ──
function onComSpaceTypeChange(select) {
  comPopulateEquipment(select.value);
  comPopulateZones(select.value);
  comAutoProjectName();
}

// ── Full commercial compact form init ──
function comInitCompactForm() {
  comInitPalettes();
  comInitMoodButtons();
  comInitAvoidColors();
  comInitPrefs();
  comPopulateEquipment('');
  comPopulateZones('');
}

