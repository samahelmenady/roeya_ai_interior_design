/* ============================================================
   ADMINISTRATIVE FORM — compact rc-card logic
   ============================================================ */

const ADM_EQUIPMENT_BY_TYPE = {
  'Private Office':    ['Executive Desk', 'Office Chair', 'Bookshelf', 'Meeting Table', 'Whiteboard', 'Filing Cabinet', 'Sofa / Guest Seating', 'TV / Monitor'],
  'Open Workspace':    ['Workstations', 'Office Chairs', 'Storage Lockers', 'Collaboration Table', 'Whiteboard', 'Monitor Arms', 'Partition Screens', 'Printer Station'],
  'Meeting Room':      ['Conference Table', 'Conference Chairs', 'Projector / Screen', 'TV / Monitor', 'Whiteboard', 'Videoconferencing Setup', 'Credenza'],
  'Reception Area':    ['Reception Desk', 'Waiting Chairs', 'Side Tables', 'Display Shelves', 'Signage / Logo Wall', 'TV / Monitor', 'Magazine Rack'],
  'Manager Office':    ['Executive Desk', 'High-back Chair', 'Guest Chairs', 'Meeting Table', 'Bookshelf', 'Sofa Set', 'Filing Cabinet', 'TV / Monitor'],
  'Training Room':     ['Trainer Desk', 'Training Tables', 'Stacking Chairs', 'Projector / Screen', 'Whiteboard', 'Flipchart Stand', 'Storage Cabinet'],
  'Co-working Space':  ['Hot Desks', 'Office Chairs', 'Phone Booths', 'Collaboration Zone Furniture', 'Lockers', 'Printer Station', 'Coffee Bar'],
  'Full Office Floor': ['Workstations', 'Manager Offices', 'Meeting Rooms', 'Reception Desk', 'Pantry', 'Storage', 'Collaboration Areas'],
  'Other':             ['Desk', 'Chair', 'Storage', 'Meeting Table', 'Whiteboard', 'TV / Monitor'],
};

const ADM_EQUIPMENT_AR = {
  'Executive Desk': 'مكتب تنفيذي', 'Office Chair': 'كرسي مكتب', 'Bookshelf': 'مكتبة',
  'Meeting Table': 'طاولة اجتماعات', 'Whiteboard': 'سبورة', 'Filing Cabinet': 'خزانة ملفات',
  'Sofa / Guest Seating': 'صوفا / كراسي ضيوف', 'TV / Monitor': 'شاشة / تلفزيون',
  'Workstations': 'محطات عمل', 'Office Chairs': 'كراسي مكتبية', 'Storage Lockers': 'خزائن تخزين',
  'Collaboration Table': 'طاولة تعاون', 'Monitor Arms': 'أذرع شاشة', 'Partition Screens': 'فواصل',
  'Printer Station': 'ركن الطابعة', 'Conference Table': 'طاولة مؤتمرات',
  'Conference Chairs': 'كراسي مؤتمرات', 'Projector / Screen': 'جهاز عرض / شاشة',
  'Videoconferencing Setup': 'نظام مؤتمرات مرئية', 'Credenza': 'خزانة كريدنزا',
  'Reception Desk': 'مكتب استقبال', 'Waiting Chairs': 'كراسي انتظار', 'Side Tables': 'طاولات جانبية',
  'Display Shelves': 'أرفف عرض', 'Signage / Logo Wall': 'جدار الشعار والهوية', 'Magazine Rack': 'رف المجلات',
  'High-back Chair': 'كرسي مرتفع الظهر', 'Guest Chairs': 'كراسي ضيوف', 'Sofa Set': 'طقم أريكة',
  'Trainer Desk': 'مكتب المدرب', 'Training Tables': 'طاولات تدريب', 'Stacking Chairs': 'كراسي قابلة للتكديس',
  'Flipchart Stand': 'حامل فليبشارت', 'Storage Cabinet': 'خزانة تخزين', 'Hot Desks': 'مكاتب مشتركة',
  'Phone Booths': 'وحدات خصوصية (بودات)', 'Collaboration Zone Furniture': 'أثاث التعاون',
  'Lockers': 'خزائن شخصية', 'Coffee Bar': 'بار قهوة', 'Manager Offices': 'مكاتب المدراء',
  'Meeting Rooms': 'غرف اجتماعات', 'Pantry': 'بانتري', 'Storage': 'تخزين',
  'Collaboration Areas': 'مناطق تعاون', 'Desk': 'مكتب', 'Chair': 'كرسي',
};

const ADM_ZONES_BY_TYPE = {
  'Private Office':    ['Desk Area', 'Guest Seating', 'Storage', 'Meeting Corner'],
  'Open Workspace':    ['Workstations', 'Collaboration Zone', 'Storage / Lockers', 'Quiet Zone', 'Printer / Copy Area', 'Coffee Corner'],
  'Meeting Room':      ['Presentation Area', 'Conference Table', 'AV / Tech Area', 'Storage'],
  'Reception Area':    ['Reception Counter', 'Waiting Area', 'Display Zone', 'Signage Wall'],
  'Manager Office':    ['Desk Area', 'Meeting Corner', 'Guest Seating', 'Storage', 'Private Lounge'],
  'Training Room':     ['Trainer Zone', 'Trainee Seating', 'Presentation Area', 'Storage'],
  'Co-working Space':  ['Hot Desk Area', 'Private Pods', 'Collaboration Zone', 'Phone Booths', 'Coffee Bar', 'Lockers'],
  'Full Office Floor': ['Reception', 'Open Work Area', 'Manager Offices', 'Meeting Rooms', 'Pantry', 'Prayer Room', 'Storage'],
  'Other':             ['Work Area', 'Meeting Zone', 'Storage', 'Waiting Area'],
};

const ADM_ZONES_AR = {
  'Desk Area': 'منطقة المكتب', 'Guest Seating': 'جلوس الضيوف', 'Storage': 'تخزين',
  'Meeting Corner': 'ركن اجتماعات', 'Workstations': 'محطات العمل', 'Collaboration Zone': 'منطقة تعاون',
  'Storage / Lockers': 'تخزين / خزائن', 'Quiet Zone': 'منطقة هادئة', 'Printer / Copy Area': 'منطقة الطباعة',
  'Coffee Corner': 'ركن القهوة', 'Presentation Area': 'منطقة العرض', 'Conference Table': 'طاولة مؤتمرات',
  'AV / Tech Area': 'منطقة تقنية / AV', 'Reception Counter': 'كاونتر الاستقبال', 'Waiting Area': 'منطقة انتظار',
  'Display Zone': 'منطقة عرض', 'Signage Wall': 'جدار الهوية', 'Private Lounge': 'جلسة خاصة',
  'Trainer Zone': 'منطقة المدرب', 'Trainee Seating': 'جلوس المتدربين', 'Hot Desk Area': 'مكاتب مشتركة',
  'Private Pods': 'وحدات خاصة', 'Phone Booths': 'وحدات المكالمات', 'Coffee Bar': 'بار قهوة',
  'Lockers': 'خزائن شخصية', 'Reception': 'استقبال', 'Open Work Area': 'مساحة عمل مفتوحة',
  'Manager Offices': 'مكاتب المدراء', 'Meeting Rooms': 'غرف اجتماعات', 'Pantry': 'بانتري',
  'Prayer Room': 'غرفة صلاة', 'Work Area': 'منطقة عمل', 'Meeting Zone': 'منطقة اجتماعات',
};

// Capacity label key varies by space type
const ADM_CAPACITY_KEY_BY_TYPE = {
  'Meeting Room':   'adm_capacity_seats',
  'Training Room':  'adm_capacity_seats',
  'Reception Area': 'adm_capacity_seats',
};

let _admSelectedPalette   = null;
let _admSelectedMood      = null;
let _admAvoidColors       = [];
let _admSelectedEquipment = [];
let _admSelectedPrefs     = [];

// ── Style banner ──
function updateAdmStyleBanner() {
  const t          = translations[currentLang];
  const banner     = document.getElementById('adm-style-banner');
  const styleText  = document.getElementById('adm-style-banner-text');
  const sourceText = document.getElementById('adm-style-banner-source');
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

function admChangeStyle() {
  _prevStepBeforeForm = 'style';
  showSection('select-style');
}

// ── Palette grid ──
function admInitPalettes() {
  const grid = document.getElementById('adm-palette-grid');
  if (!grid) return;
  grid.innerHTML = '';
  const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');

  RES_PALETTES.forEach(p => {
    const card = document.createElement('div');
    card.className = 'rc-palette-card';
    card.dataset.paletteId = p.id;
    if (_admSelectedPalette === p.id) card.classList.add('selected');
    card.onclick = () => admSelectPalette(p.id);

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

  admUpdatePalettePreview(_admSelectedPalette);

  const refBtn  = document.getElementById('adm-use-ref-colors-btn');
  const logoBtn = document.getElementById('adm-use-logo-colors-btn');
  if (refBtn)  refBtn.style.display  = 'none';
  if (logoBtn) logoBtn.style.display = window._roeyaBrandLogoB64 ? '' : 'none';
}

function admUpdatePalettePreview(id) {
  const imgEl        = document.getElementById('adm-palette-preview-img');
  const badgeEl      = document.getElementById('adm-palette-preview-badge');
  const placeholderBg= document.getElementById('adm-palette-placeholder-bg');
  const titleEl      = document.getElementById('adm-palette-preview-title');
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
      ? (id === 'logo' ? 'ألوان شعار الشركة' : 'ألوان الصورة المرجعية')
      : (id === 'logo' ? 'Company logo colors' : 'Reference image colors');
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

function admOnColorDescInput(val) {
  window._roeyaSelectedPaletteMeta = null;
  window._admCustomColors = val.trim() || null;
  if (val.trim()) {
    document.querySelectorAll('#adm-palette-grid .rc-palette-card').forEach(c => c.classList.remove('selected'));
    _admSelectedPalette = 'custom';
    const hidden = document.getElementById('adm-pref-colors-hidden');
    if (hidden) hidden.value = val.trim();
    admUpdatePalettePreview(null);
  }
}

function admSelectPalette(id) {
  _admSelectedPalette = id;
  document.querySelectorAll('#adm-palette-grid .rc-palette-card').forEach(c => c.classList.remove('selected'));
  document.querySelectorAll('#adm-use-ref-colors-btn, #adm-use-logo-colors-btn').forEach(b => b.classList.remove('active'));

  if (id === 'reference') {
    document.getElementById('adm-use-ref-colors-btn')?.classList.add('active');
  } else if (id === 'logo') {
    document.getElementById('adm-use-logo-colors-btn')?.classList.add('active');
  } else {
    const card = document.querySelector(`#adm-palette-grid .rc-palette-card[data-palette-id="${id}"]`);
    if (card) card.classList.add('selected');
  }

  admUpdatePalettePreview(id);

  const hidden = document.getElementById('adm-pref-colors-hidden');
  if (hidden) {
    if (id === 'reference') { hidden.value = 'Use reference image colors'; window._roeyaSelectedPaletteMeta = null; }
    else if (id === 'logo') { hidden.value = 'Use company logo colors'; window._roeyaSelectedPaletteMeta = null; }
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
function admInitMoodButtons() {
  document.querySelectorAll('#adm-mood-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      if (_admSelectedMood === val) {
        _admSelectedMood = null;
        btn.classList.remove('active');
      } else {
        _admSelectedMood = val;
        document.querySelectorAll('#adm-mood-group .rc-toggle-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      const hidden = document.getElementById('adm-mood-hidden');
      if (hidden) hidden.value = _admSelectedMood || '';
    });
  });
}

// ── Avoid colors toggle ──
function admInitAvoidColors() {
  document.querySelectorAll('#adm-avoid-colors-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _admAvoidColors.indexOf(val);
      if (idx > -1) {
        _admAvoidColors.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _admAvoidColors.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('adm-avoid-colors-hidden');
      if (hidden) hidden.value = _admAvoidColors.join(', ');
    });
  });
}

// ── Preferences toggle ──
function admInitPrefs() {
  document.querySelectorAll('#adm-prefs-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _admSelectedPrefs.indexOf(val);
      if (idx > -1) {
        _admSelectedPrefs.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _admSelectedPrefs.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('adm-prefs-hidden');
      if (hidden) hidden.value = _admSelectedPrefs.join(', ');
    });
  });
}

// ── Equipment helpers ──
function admEquipmentLabel(item) {
  if ((typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl')) {
    return ADM_EQUIPMENT_AR[item] || item;
  }
  return item;
}

function admZoneLabel(zone) {
  if ((typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl')) {
    return ADM_ZONES_AR[zone] || zone;
  }
  return zone;
}

// ── Equipment dropdown ──
function admPopulateEquipment(spaceType) {
  const wrap      = document.getElementById('adm-space-equipment-wrap');
  const optionsEl = document.getElementById('adm-eq-options');
  const chipsEl   = document.getElementById('adm-eq-chips');
  if (!wrap || !optionsEl) return;

  if (!spaceType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  _admSelectedEquipment = [];
  admUpdateEquipmentHidden();
  if (chipsEl) chipsEl.innerHTML = '';

  const items = ADM_EQUIPMENT_BY_TYPE[spaceType] || ADM_EQUIPMENT_BY_TYPE['Other'];
  optionsEl.innerHTML = '';
  items.forEach(item => {
    const label = document.createElement('label');
    label.className = 'rc-ff-option';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.value = item;
    cb.addEventListener('change', () => admEquipmentOptionChanged(item, cb.checked));
    const span = document.createElement('span');
    span.textContent = admEquipmentLabel(item);
    label.appendChild(cb);
    label.appendChild(span);
    optionsEl.appendChild(label);
  });
}

function admEquipmentOptionChanged(item, checked) {
  if (checked) {
    if (!_admSelectedEquipment.includes(item)) _admSelectedEquipment.push(item);
  } else {
    _admSelectedEquipment = _admSelectedEquipment.filter(x => x !== item);
  }
  admRenderEquipmentChips();
  admUpdateEquipmentHidden();
}

function admRenderEquipmentChips() {
  const chipsEl = document.getElementById('adm-eq-chips');
  if (!chipsEl) return;
  chipsEl.innerHTML = '';
  _admSelectedEquipment.forEach(item => {
    const chip = document.createElement('span');
    chip.className = 'rc-ff-chip';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Remove');
    btn.textContent = '×';
    btn.onclick = () => admEquipmentRemoveChip(item);
    chip.appendChild(document.createTextNode(admEquipmentLabel(item) + ' '));
    chip.appendChild(btn);
    chipsEl.appendChild(chip);
  });
}

function admEquipmentRemoveChip(item) {
  _admSelectedEquipment = _admSelectedEquipment.filter(x => x !== item);
  const optionsEl = document.getElementById('adm-eq-options');
  if (optionsEl) {
    optionsEl.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      if (cb.value === item) cb.checked = false;
    });
  }
  admRenderEquipmentChips();
  admUpdateEquipmentHidden();
}

function admToggleEquipmentDropdown() {
  const dd = document.getElementById('adm-eq-dropdown');
  if (!dd) return;
  const isOpen = dd.style.display !== 'none';
  dd.style.display = isOpen ? 'none' : '';
  if (!isOpen) {
    setTimeout(() => {
      function outsideClick(e) {
        const triggerWrap = document.querySelector('#adm-space-equipment-wrap .rc-ff-dropdown-wrap');
        if (triggerWrap && !triggerWrap.contains(e.target)) {
          dd.style.display = 'none';
          document.removeEventListener('click', outsideClick);
        }
      }
      document.addEventListener('click', outsideClick);
    }, 0);
  }
}

function admSuggestEquipment() {
  _admSelectedEquipment = [];
  const optionsEl = document.getElementById('adm-eq-options');
  if (optionsEl) optionsEl.querySelectorAll('input').forEach(cb => { cb.checked = false; });
  admRenderEquipmentChips();
  const hidden = document.getElementById('adm-equipment-hidden');
  if (hidden) hidden.value = 'Suggest for me';
}

function admToggleEquipmentOther() {
  const wrap = document.getElementById('adm-eq-other-wrap');
  if (!wrap) return;
  const isHidden = wrap.style.display === 'none' || wrap.style.display === '';
  wrap.style.display = isHidden ? '' : 'none';
  if (wrap.style.display !== 'none') {
    const inp = wrap.querySelector('input');
    if (inp) inp.focus();
  }
}

function admUpdateEquipmentHidden() {
  const hidden     = document.getElementById('adm-equipment-hidden');
  const otherWrap  = document.getElementById('adm-eq-other-wrap');
  const otherInput = otherWrap ? otherWrap.querySelector('input') : null;
  const other      = otherInput ? otherInput.value.trim() : '';
  let val = _admSelectedEquipment.join(', ');
  if (other) val += (val ? ', ' : '') + other;
  if (hidden) hidden.value = val;
}

function admSuggestMaterials() {
  const wrap = document.getElementById('adm-materials-chips');
  if (wrap) wrap.querySelectorAll('input[type="checkbox"]').forEach(cb => { cb.checked = false; });
}

// ── Zones row ──
function admPopulateZones(spaceType) {
  const wrap = document.getElementById('adm-zones-wrap');
  const row  = document.getElementById('adm-zones-row');
  if (!wrap || !row) return;

  if (!spaceType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  const zones = ADM_ZONES_BY_TYPE[spaceType] || ADM_ZONES_BY_TYPE['Other'];
  row.innerHTML = '';
  zones.forEach(zone => {
    const label = document.createElement('label');
    label.className = 'check-item';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.name = 'zones';
    cb.value = zone;
    const span = document.createElement('span');
    span.textContent = admZoneLabel(zone);
    label.appendChild(cb);
    label.appendChild(span);
    row.appendChild(label);
  });
}

// ── Capacity label adapts to space type ──
function admUpdateCapacityLabel(spaceType) {
  const labelEl = document.getElementById('adm-capacity-label');
  if (!labelEl) return;
  const t   = translations[currentLang];
  const key = ADM_CAPACITY_KEY_BY_TYPE[spaceType] || 'adm_capacity_label';
  labelEl.textContent  = t[key] || (currentLang === 'ar' ? 'عدد المستخدمين' : 'Number of Users');
  labelEl.dataset.i18n = key;
}

// ── Auto-generate project name ──
function admAutoProjectName() {
  const typeSelect = document.querySelector('#adm-form [name="spaceType"]');
  const style      = window._roeyaSelectedStyle || '';
  const type       = typeSelect ? typeSelect.value : '';
  const hidden     = document.getElementById('adm-auto-project-name');
  if (!hidden) return;
  if (type) {
    const parts = [type];
    if (style) parts.push(style);
    parts.push('Design');
    hidden.value = parts.join(' ');
  } else {
    hidden.value = 'Administrative Design';
  }
}

// ── Space type change handler ──
function onAdmSpaceTypeChange(select) {
  admPopulateEquipment(select.value);
  admPopulateZones(select.value);
  admUpdateCapacityLabel(select.value);
  admAutoProjectName();
}

// ── Full admin compact form init ──
function admInitCompactForm() {
  admInitPalettes();
  admInitMoodButtons();
  admInitAvoidColors();
  admInitPrefs();
  admPopulateEquipment('');
  admPopulateZones('');
}

