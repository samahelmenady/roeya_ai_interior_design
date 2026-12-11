/* ============================================================
   HOSPITALITY FORM — compact rc-card logic
   ============================================================ */

const HOS_FIXTURES_BY_TYPE = {
  'Hotel Room':       ['King Bed', 'Twin Beds', 'Wardrobe', 'Work Desk', 'Lounge Chair', 'Minibar', 'TV', 'Luggage Rack'],
  'Hotel Suite':      ['King Bed', 'Living Area Sofa', 'Dining Table', 'Wardrobe', 'Work Desk', 'Kitchenette', 'TV', 'Bar Unit', 'Bathtub'],
  'Resort Villa':     ['King Bed', 'Living Room Furniture', 'Private Pool', 'Outdoor Terrace', 'Dining Area', 'Kitchenette', 'Wardrobe', 'TV'],
  'Chalet':           ['Beds / Bunk Beds', 'Fireplace Seating', 'Dining Table', 'Kitchenette', 'TV', 'Storage / Wardrobe', 'Outdoor Seating'],
  'Lobby':            ['Reception Desk', 'Lounge Seating', 'Side Tables', 'Display / Artwork', 'Concierge Desk', 'Luggage Trolley Area'],
  'Guest Lounge':     ['Lounge Sofas', 'Coffee Tables', 'Bar / Refreshment Counter', 'TV / Entertainment', 'Reading Corner'],
  'Restaurant / F&B': ['Dining Tables', 'Restaurant Chairs', 'Bar Counter', 'Service Station', 'Buffet Counter', 'Host Stand', 'Outdoor Seating'],
  'Spa / Wellness':   ['Treatment Beds', 'Relaxation Chairs', 'Steam Room', 'Jacuzzi', 'Lockers', 'Reception Desk', 'Retail Display'],
  'Pool Area':        ['Sun Loungers', 'Umbrellas', 'Pool Bar', 'Outdoor Dining', 'Cabanas', 'Towel Station'],
  'Other':            ['Seating Area', 'Tables', 'Storage', 'TV / Monitor', 'Minibar'],
};

const HOS_FIXTURES_AR = {
  'King Bed': 'سرير كينج', 'Twin Beds': 'سريران مفردان', 'Wardrobe': 'خزانة ملابس',
  'Work Desk': 'مكتب عمل', 'Lounge Chair': 'كرسي جلوس', 'Minibar': 'ميني بار',
  'TV': 'تلفزيون', 'Luggage Rack': 'حامل حقائب', 'Living Area Sofa': 'أريكة صالة معيشة',
  'Dining Table': 'طاولة طعام', 'Kitchenette': 'مطبخ صغير', 'Bar Unit': 'وحدة بار',
  'Bathtub': 'بانيو', 'Living Room Furniture': 'أثاث غرفة معيشة', 'Private Pool': 'مسبح خاص',
  'Outdoor Terrace': 'تراس خارجي', 'Dining Area': 'منطقة طعام', 'Beds / Bunk Beds': 'أسرّة / سرير بطابقين',
  'Fireplace Seating': 'جلسة مدفأة', 'Outdoor Seating': 'جلوس خارجي', 'Storage / Wardrobe': 'تخزين / خزانة',
  'Reception Desk': 'مكتب استقبال', 'Lounge Seating': 'جلوس صالة', 'Side Tables': 'طاولات جانبية',
  'Display / Artwork': 'عرض فني / لوحات', 'Concierge Desk': 'مكتب كونسيرج', 'Luggage Trolley Area': 'منطقة عربات الأمتعة',
  'Lounge Sofas': 'أرائك صالة', 'Coffee Tables': 'طاولات قهوة', 'Bar / Refreshment Counter': 'بار / كاونتر مرطبات',
  'TV / Entertainment': 'ترفيه / تلفزيون', 'Reading Corner': 'ركن قراءة', 'Dining Tables': 'طاولات طعام',
  'Restaurant Chairs': 'كراسي مطعم', 'Bar Counter': 'كاونتر بار', 'Service Station': 'ستاند خدمة',
  'Buffet Counter': 'بوفيه', 'Host Stand': 'ستاند ترحيب', 'Treatment Beds': 'أسرّة علاج',
  'Relaxation Chairs': 'كراسي استرخاء', 'Steam Room': 'غرفة بخار', 'Jacuzzi': 'جاكوزي',
  'Lockers': 'خزائن', 'Retail Display': 'عرض منتجات', 'Sun Loungers': 'مقاعد تشمس',
  'Umbrellas': 'مظلات', 'Pool Bar': 'بار المسبح', 'Cabanas': 'كابانا', 'Towel Station': 'ستاند مناشف',
  'Seating Area': 'منطقة جلوس', 'Tables': 'طاولات', 'Storage': 'تخزين', 'TV / Monitor': 'شاشة / تلفزيون',
};

const HOS_AMENITIES_BY_TYPE = {
  'Hotel Room':       ['Sleeping Area', 'Bathroom', 'Work Corner', 'Storage'],
  'Hotel Suite':      ['Master Bedroom', 'Living Area', 'Dining Area', 'Private Bathroom', 'Walk-in Closet', 'Kitchenette'],
  'Resort Villa':     ['Bedrooms', 'Living Area', 'Private Pool', 'Terrace / Garden', 'Dining Area', 'Bathroom'],
  'Chalet':           ['Sleeping Area', 'Living Room', 'Kitchen Area', 'Outdoor Deck', 'Storage'],
  'Lobby':            ['Check-in Counter', 'Waiting Lounge', 'Concierge Area', 'Display / Gallery', 'Elevator Lobby'],
  'Guest Lounge':     ['Seating Zone', 'Bar Area', 'Entertainment Area', 'Reading Corner'],
  'Restaurant / F&B': ['Main Dining', 'Bar Area', 'Private Dining Room', 'Outdoor Terrace', 'Service Area'],
  'Spa / Wellness':   ['Reception', 'Treatment Rooms', 'Relaxation Lounge', 'Wet Area', 'Retail Area'],
  'Pool Area':        ['Pool Deck', 'Cabana Zone', 'Pool Bar', 'Outdoor Shower', 'Towel Station'],
  'Other':            ['Main Area', 'Service Zone', 'Storage', 'Waiting Area'],
};

const HOS_AMENITIES_AR = {
  'Sleeping Area': 'منطقة النوم', 'Bathroom': 'حمام', 'Work Corner': 'ركن عمل', 'Storage': 'تخزين',
  'Master Bedroom': 'غرفة نوم رئيسية', 'Living Area': 'منطقة معيشة', 'Dining Area': 'منطقة طعام',
  'Private Bathroom': 'حمام خاص', 'Walk-in Closet': 'خزانة ملابس واسعة', 'Kitchenette': 'مطبخ صغير',
  'Bedrooms': 'غرف نوم', 'Private Pool': 'مسبح خاص', 'Terrace / Garden': 'تراس / حديقة',
  'Living Room': 'غرفة معيشة', 'Kitchen Area': 'منطقة مطبخ', 'Outdoor Deck': 'تراس خارجي',
  'Check-in Counter': 'كاونتر تسجيل الوصول', 'Waiting Lounge': 'صالة انتظار', 'Concierge Area': 'منطقة كونسيرج',
  'Display / Gallery': 'معرض / جاليري', 'Elevator Lobby': 'لوبي المصعد', 'Seating Zone': 'منطقة جلوس',
  'Bar Area': 'منطقة البار', 'Entertainment Area': 'منطقة ترفيه', 'Reading Corner': 'ركن قراءة',
  'Main Dining': 'صالة الطعام الرئيسية', 'Private Dining Room': 'غرفة طعام خاصة',
  'Outdoor Terrace': 'تراس خارجي', 'Service Area': 'منطقة الخدمة', 'Reception': 'استقبال',
  'Treatment Rooms': 'غرف علاج', 'Relaxation Lounge': 'صالة استرخاء', 'Wet Area': 'المنطقة الرطبة',
  'Retail Area': 'منطقة تجزئة', 'Pool Deck': 'طابق المسبح', 'Cabana Zone': 'منطقة الكابانا',
  'Pool Bar': 'بار المسبح', 'Outdoor Shower': 'دش خارجي', 'Towel Station': 'ستاند مناشف',
  'Main Area': 'المنطقة الرئيسية', 'Service Zone': 'منطقة الخدمة', 'Waiting Area': 'منطقة انتظار',
};

// Capacity label key varies by space type
const HOS_CAPACITY_KEY_BY_TYPE = {
  'Restaurant / F&B': 'hos_capacity_seats',
  'Guest Lounge':     'hos_capacity_seats',
  'Lobby':            'hos_capacity_seats',
};

let _hosSelectedPalette  = null;
let _hosSelectedMood     = null;
let _hosAvoidColors      = [];
let _hosSelectedFixtures = [];
let _hosSelectedPrefs    = [];

// ── Style banner ──
function updateHosStyleBanner() {
  const t          = translations[currentLang];
  const banner     = document.getElementById('hos-style-banner');
  const styleText  = document.getElementById('hos-style-banner-text');
  const sourceText = document.getElementById('hos-style-banner-source');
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

function hosChangeStyle() {
  _prevStepBeforeForm = 'style';
  showSection('select-style');
}

// ── Palette grid ──
function hosInitPalettes() {
  const grid = document.getElementById('hos-palette-grid');
  if (!grid) return;
  grid.innerHTML = '';
  const isAr = (typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl');

  RES_PALETTES.forEach(p => {
    const card = document.createElement('div');
    card.className = 'rc-palette-card';
    card.dataset.paletteId = p.id;
    if (_hosSelectedPalette === p.id) card.classList.add('selected');
    card.onclick = () => hosSelectPalette(p.id);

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

  hosUpdatePalettePreview(_hosSelectedPalette);

  const refBtn  = document.getElementById('hos-use-ref-colors-btn');
  const logoBtn = document.getElementById('hos-use-logo-colors-btn');
  if (refBtn)  refBtn.style.display  = 'none';
  if (logoBtn) logoBtn.style.display = window._roeyaBrandLogoB64 ? '' : 'none';
}

function hosUpdatePalettePreview(id) {
  const imgEl        = document.getElementById('hos-palette-preview-img');
  const badgeEl      = document.getElementById('hos-palette-preview-badge');
  const placeholderBg= document.getElementById('hos-palette-placeholder-bg');
  const titleEl      = document.getElementById('hos-palette-preview-title');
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

function hosOnColorDescInput(val) {
  window._roeyaSelectedPaletteMeta = null;
  window._hosCustomColors = val.trim() || null;
  if (val.trim()) {
    document.querySelectorAll('#hos-palette-grid .rc-palette-card').forEach(c => c.classList.remove('selected'));
    _hosSelectedPalette = 'custom';
    const hidden = document.getElementById('hos-pref-colors-hidden');
    if (hidden) hidden.value = val.trim();
    hosUpdatePalettePreview(null);
  }
}

function hosSelectPalette(id) {
  _hosSelectedPalette = id;
  document.querySelectorAll('#hos-palette-grid .rc-palette-card').forEach(c => c.classList.remove('selected'));
  document.querySelectorAll('#hos-use-ref-colors-btn, #hos-use-logo-colors-btn').forEach(b => b.classList.remove('active'));

  if (id === 'reference') {
    document.getElementById('hos-use-ref-colors-btn')?.classList.add('active');
  } else if (id === 'logo') {
    document.getElementById('hos-use-logo-colors-btn')?.classList.add('active');
  } else {
    const card = document.querySelector(`#hos-palette-grid .rc-palette-card[data-palette-id="${id}"]`);
    if (card) card.classList.add('selected');
  }

  hosUpdatePalettePreview(id);

  const hidden = document.getElementById('hos-pref-colors-hidden');
  if (hidden) {
    if (id === 'reference') { hidden.value = 'Use reference image colors'; window._roeyaSelectedPaletteMeta = null; }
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
function hosInitMoodButtons() {
  document.querySelectorAll('#hos-mood-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      if (_hosSelectedMood === val) {
        _hosSelectedMood = null;
        btn.classList.remove('active');
      } else {
        _hosSelectedMood = val;
        document.querySelectorAll('#hos-mood-group .rc-toggle-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
      }
      const hidden = document.getElementById('hos-mood-hidden');
      if (hidden) hidden.value = _hosSelectedMood || '';
    });
  });
}

// ── Avoid colors toggle ──
function hosInitAvoidColors() {
  document.querySelectorAll('#hos-avoid-colors-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _hosAvoidColors.indexOf(val);
      if (idx > -1) {
        _hosAvoidColors.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _hosAvoidColors.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('hos-avoid-colors-hidden');
      if (hidden) hidden.value = _hosAvoidColors.join(', ');
    });
  });
}

// ── Preferences toggle ──
function hosInitPrefs() {
  document.querySelectorAll('#hos-prefs-group .rc-toggle-btn').forEach(btn => {
    btn.addEventListener('click', () => {
      const val = btn.dataset.value;
      const idx = _hosSelectedPrefs.indexOf(val);
      if (idx > -1) {
        _hosSelectedPrefs.splice(idx, 1);
        btn.classList.remove('active');
      } else {
        _hosSelectedPrefs.push(val);
        btn.classList.add('active');
      }
      const hidden = document.getElementById('hos-prefs-hidden');
      if (hidden) hidden.value = _hosSelectedPrefs.join(', ');
    });
  });
}

// ── Fixture helpers ──
function hosFixtureLabel(item) {
  if ((typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl')) {
    return HOS_FIXTURES_AR[item] || item;
  }
  return item;
}

function hosAmenityLabel(zone) {
  if ((typeof currentLang !== 'undefined' && currentLang === 'ar') || document.body.classList.contains('rtl')) {
    return HOS_AMENITIES_AR[zone] || zone;
  }
  return zone;
}

// ── Fixtures dropdown ──
function hosPopulateFixtures(spaceType) {
  const wrap      = document.getElementById('hos-space-fixtures-wrap');
  const optionsEl = document.getElementById('hos-fx-options');
  const chipsEl   = document.getElementById('hos-fx-chips');
  if (!wrap || !optionsEl) return;

  if (!spaceType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  _hosSelectedFixtures = [];
  hosUpdateFixturesHidden();
  if (chipsEl) chipsEl.innerHTML = '';

  const items = HOS_FIXTURES_BY_TYPE[spaceType] || HOS_FIXTURES_BY_TYPE['Other'];
  optionsEl.innerHTML = '';
  items.forEach(item => {
    const label = document.createElement('label');
    label.className = 'rc-ff-option';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.value = item;
    cb.addEventListener('change', () => hosFixtureOptionChanged(item, cb.checked));
    const span = document.createElement('span');
    span.textContent = hosFixtureLabel(item);
    label.appendChild(cb);
    label.appendChild(span);
    optionsEl.appendChild(label);
  });
}

function hosFixtureOptionChanged(item, checked) {
  if (checked) {
    if (!_hosSelectedFixtures.includes(item)) _hosSelectedFixtures.push(item);
  } else {
    _hosSelectedFixtures = _hosSelectedFixtures.filter(x => x !== item);
  }
  hosRenderFixtureChips();
  hosUpdateFixturesHidden();
}

function hosRenderFixtureChips() {
  const chipsEl = document.getElementById('hos-fx-chips');
  if (!chipsEl) return;
  chipsEl.innerHTML = '';
  _hosSelectedFixtures.forEach(item => {
    const chip = document.createElement('span');
    chip.className = 'rc-ff-chip';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.setAttribute('aria-label', 'Remove');
    btn.textContent = '×';
    btn.onclick = () => hosFixtureRemoveChip(item);
    chip.appendChild(document.createTextNode(hosFixtureLabel(item) + ' '));
    chip.appendChild(btn);
    chipsEl.appendChild(chip);
  });
}

function hosFixtureRemoveChip(item) {
  _hosSelectedFixtures = _hosSelectedFixtures.filter(x => x !== item);
  const optionsEl = document.getElementById('hos-fx-options');
  if (optionsEl) {
    optionsEl.querySelectorAll('input[type="checkbox"]').forEach(cb => {
      if (cb.value === item) cb.checked = false;
    });
  }
  hosRenderFixtureChips();
  hosUpdateFixturesHidden();
}

function hosToggleFixturesDropdown() {
  const dd = document.getElementById('hos-fx-dropdown');
  if (!dd) return;
  const isOpen = dd.style.display !== 'none';
  dd.style.display = isOpen ? 'none' : '';
  if (!isOpen) {
    setTimeout(() => {
      function outsideClick(e) {
        const triggerWrap = document.querySelector('#hos-space-fixtures-wrap .rc-ff-dropdown-wrap');
        if (triggerWrap && !triggerWrap.contains(e.target)) {
          dd.style.display = 'none';
          document.removeEventListener('click', outsideClick);
        }
      }
      document.addEventListener('click', outsideClick);
    }, 0);
  }
}

function hosSuggestFixtures() {
  _hosSelectedFixtures = [];
  const optionsEl = document.getElementById('hos-fx-options');
  if (optionsEl) optionsEl.querySelectorAll('input').forEach(cb => { cb.checked = false; });
  hosRenderFixtureChips();
  const hidden = document.getElementById('hos-fixtures-hidden');
  if (hidden) hidden.value = 'Suggest for me';
}

function hosToggleFixturesOther() {
  const wrap = document.getElementById('hos-fx-other-wrap');
  if (!wrap) return;
  const isHidden = wrap.style.display === 'none' || wrap.style.display === '';
  wrap.style.display = isHidden ? '' : 'none';
  if (wrap.style.display !== 'none') {
    const inp = wrap.querySelector('input');
    if (inp) inp.focus();
  }
}

function hosUpdateFixturesHidden() {
  const hidden     = document.getElementById('hos-fixtures-hidden');
  const otherWrap  = document.getElementById('hos-fx-other-wrap');
  const otherInput = otherWrap ? otherWrap.querySelector('input') : null;
  const other      = otherInput ? otherInput.value.trim() : '';
  let val = _hosSelectedFixtures.join(', ');
  if (other) val += (val ? ', ' : '') + other;
  if (hidden) hidden.value = val;
}

function hosSuggestMaterials() {
  const wrap = document.getElementById('hos-materials-chips');
  if (wrap) wrap.querySelectorAll('input[type="checkbox"]').forEach(cb => { cb.checked = false; });
}

// ── Amenities row ──
function hosPopulateAmenities(spaceType) {
  const wrap = document.getElementById('hos-amenities-wrap');
  const row  = document.getElementById('hos-amenities-row');
  if (!wrap || !row) return;

  if (!spaceType) {
    wrap.style.display = 'none';
    return;
  }
  wrap.style.display = '';

  const amenities = HOS_AMENITIES_BY_TYPE[spaceType] || HOS_AMENITIES_BY_TYPE['Other'];
  row.innerHTML = '';
  amenities.forEach(zone => {
    const label = document.createElement('label');
    label.className = 'check-item';
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.name = 'zones';
    cb.value = zone;
    const span = document.createElement('span');
    span.textContent = hosAmenityLabel(zone);
    label.appendChild(cb);
    label.appendChild(span);
    row.appendChild(label);
  });
}

// ── Capacity label adapts to space type ──
function hosUpdateCapacityLabel(spaceType) {
  const labelEl = document.getElementById('hos-capacity-label');
  if (!labelEl) return;
  const t   = translations[currentLang];
  const key = HOS_CAPACITY_KEY_BY_TYPE[spaceType] || 'hos_capacity_guests';
  labelEl.textContent  = t[key] || (currentLang === 'ar' ? 'عدد الضيوف' : 'Number of Guests');
  labelEl.dataset.i18n = key;
}

// ── Auto-generate project name ──
function hosAutoProjectName() {
  const typeSelect = document.querySelector('#hos-form [name="spaceType"]');
  const style      = window._roeyaSelectedStyle || '';
  const type       = typeSelect ? typeSelect.value : '';
  const hidden     = document.getElementById('hos-auto-project-name');
  if (!hidden) return;
  if (type) {
    const parts = [type];
    if (style) parts.push(style);
    parts.push('Design');
    hidden.value = parts.join(' ');
  } else {
    hidden.value = 'Hospitality Design';
  }
}

// ── Space type change handler ──
function onHosSpaceTypeChange(select) {
  hosPopulateFixtures(select.value);
  hosPopulateAmenities(select.value);
  hosUpdateCapacityLabel(select.value);
  hosAutoProjectName();
}

// ── Full hospitality compact form init ──
function hosInitCompactForm() {
  hosInitPalettes();
  hosInitMoodButtons();
  hosInitAvoidColors();
  hosInitPrefs();
  hosPopulateFixtures('');
  hosPopulateAmenities('');
}

