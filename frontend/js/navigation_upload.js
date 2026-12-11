/* ============================================================
   LIGHTING HTML BUILDER
   ============================================================ */
function buildLightingHTML(suffix) {
  const t = translations[currentLang];
  // "Display Lighting" is only relevant for commercial/hospitality spaces
  const includeDisplay = suffix !== 'res';
  return `
    <div class="lighting-section">
      <div class="form-grid">
        <div class="field-group">
          <label>${t.light_purpose}</label>
          <select name="lightPurpose_${suffix}">
            <option value="">${t.light_purpose_ph}</option>
            <option>${t.light_functional}</option>
            <option>${t.light_mood}</option>
            <option>${t.light_decorative}</option>
            ${includeDisplay ? `<option>${t.light_display}</option>` : ''}
            <option>${t.light_relaxing}</option>
            <option>${t.light_work}</option>
          </select>
        </div>
        <div class="field-group">
          <label>${t.light_natural}</label>
          <select name="naturalLight_${suffix}">
            <option value="">${t.light_natural_ph}</option>
            <option>${t.light_strong}</option>
            <option>${t.light_medium}</option>
            <option>${t.light_weak}</option>
            <option>${t.light_none}</option>
          </select>
        </div>
        <div class="field-group">
          <label>${t.light_temp}</label>
          <select name="lightTemp_${suffix}">
            <option value="">${t.light_temp_ph}</option>
            <option>${t.light_warm}</option>
            <option>${t.light_neutral}</option>
            <option>${t.light_cool}</option>
          </select>
        </div>
      </div>

      <div class="field-group" style="margin-top:8px;">
        <label>${t.light_fixtures}</label>
        <p style="font-size:.78rem;color:var(--muted);margin-bottom:10px;">${t.light_fixture_note}</p>
        <div class="checkbox-grid">
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="LED" /><span>${t.light_led}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Spotlights" /><span>${t.light_spot}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Pendant" /><span>${t.light_pendant}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Chandelier" /><span>${t.light_chandelier}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Sconce" /><span>${t.light_sconce}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Floor Lamp" /><span>${t.light_floor}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Table Lamp" /><span>${t.light_table}</span></label>
          <label class="check-item"><input type="checkbox" name="fixtures_${suffix}" value="Track" /><span>${t.light_track}</span></label>
        </div>
      </div>

      <div class="lighting-hint">${t.light_hint}</div>
    </div>
  `;
}

function injectLightingContent() {
  const ids = ["res", "com", "adm", "hos"];
  ids.forEach((id) => {
    const el = document.getElementById(`lighting-${id}-content`);
    if (el) el.innerHTML = buildLightingHTML(id);
  });
}


/* ============================================================
   PROJECT TYPE SELECTION — routes to upload page first
   ============================================================ */
function selectType(type) {
  selectedType = type;
  const formId = `form-${type}`;
  previousFormId = formId;
  // Reset upload state for a fresh flow
  resetUploadPage();

  // Show the logo slot only for non-residential project types
  const logoSlot = document.getElementById('slot-logo');
  const uploadSlots = document.querySelector('.upload-slots');
  if (logoSlot) {
    const showLogo = (type !== 'residential');
    logoSlot.style.display = showLogo ? '' : 'none';
    if (uploadSlots) {
      uploadSlots.classList.toggle('three-slots', showLogo);
    }
  }

  showSection('upload-images');
}

/* ============================================================
   IMAGE UPLOAD — state, handlers, navigation
   ============================================================ */
const uploadedFiles = { space: null, style: null, logo: null };

// Tracks which step preceded the detail form so Back works correctly.
// 'upload' = style ref was present (skipped style step)
// 'style'  = style step was shown
let _prevStepBeforeForm = 'upload';

function resetUploadPage() {
  removeUpload('space');
  removeUpload('style');
  removeUpload('logo');
  // Clear any previously stored style from this flow
  window._roeyaSelectedStyle    = null;
  window._roeyaCustomStyle      = null;
  window._roeyaSpacePhotoB64    = null;
  window._roeyaBrandLogoB64     = null;
  _prevStepBeforeForm = 'upload';

  const cards = document.querySelectorAll('.style-card');
  cards.forEach((c) => c.classList.remove('selected'));
  const customInput = document.getElementById('custom-style-input');
  if (customInput) customInput.value = '';
  updateContinueButtonStyle(null);
}

function handleUpload(slot, input) {
  const file = input.files && input.files[0];
  if (!file) return;

  // Validate size (10 MB)
  if (file.size > 10 * 1024 * 1024) {
    showToast(currentLang === 'ar' ? 'يجب أن يكون حجم الصورة أقل من 10 ميجابايت.' : 'Image must be under 10 MB.');
    input.value = '';
    return;
  }

  uploadedFiles[slot] = file;

  const reader = new FileReader();
  reader.onload = (e) => {
    const dataUrl = e.target.result;
    // Store base64 for later payload merge
    if (slot === 'space') window._roeyaSpacePhotoB64  = dataUrl;
    if (slot === 'logo')  window._roeyaBrandLogoB64   = dataUrl;

    // Show preview
    const previewImg = document.getElementById(`preview-${slot}-img`);
    const previewEl  = document.getElementById(`preview-${slot}`);
    const emptyEl    = document.getElementById(`empty-${slot}`);
    if (previewImg) previewImg.src = dataUrl;
    if (previewEl)  previewEl.style.display = 'block';
    if (emptyEl)    emptyEl.style.display   = 'none';
  };
  reader.readAsDataURL(file);
}

function removeUpload(slot) {
  uploadedFiles[slot] = null;
  if (slot === 'space') window._roeyaSpacePhotoB64 = null;
  if (slot === 'logo')  window._roeyaBrandLogoB64  = null;

  const previewEl = document.getElementById(`preview-${slot}`);
  const emptyEl   = document.getElementById(`empty-${slot}`);
  const inputId   = slot === 'space' ? 'input-space-photo' : 'input-logo';
  const input     = document.getElementById(inputId);
  if (previewEl) previewEl.style.display = 'none';
  if (emptyEl)   emptyEl.style.display   = 'flex';
  if (input)     input.value = '';
}

/**
 * Called by both "Continue →" and "Skip →" buttons on the upload page.
 * Always proceeds to the style-selection step.
 */
function proceedFromUpload() {
  _prevStepBeforeForm = 'style';
  showSection('select-style');
}

/**
 * Smart back-navigation from any detail form.
 * Returns to whichever step the user came from.
 */
function goBackFromForm() {
  if (_prevStepBeforeForm === 'style') {
    showSection('select-style');
  } else {
    showSection('upload-images');
  }
}

/* ============================================================
   STYLE SELECTION PAGE — 9 Core Visual Cards & Custom Style
   ============================================================ */
function _removeCustomStyleInput() {
  const wrap = document.getElementById('style-other-input-wrap');
  if (wrap) wrap.remove();
}

function _ensureCustomStyleInput() {
  let wrap = document.getElementById('style-other-input-wrap');
  if (!wrap) {
    wrap = document.createElement('div');
    wrap.id = 'style-other-input-wrap';
    wrap.className = 'style-other-input-wrap';
    const isAr = currentLang === 'ar' || document.body.classList.contains('rtl');
    wrap.innerHTML = `<input type="text" id="custom-style-input" class="style-other-input"
      placeholder="${isAr ? 'مثال: مصري دافئ بتفاصيل نحاسية...' : 'e.g. warm Egyptian modern with brass details'}"
      maxlength="120" oninput="onCustomStyleInput(this.value)" />`;
    const container = document.getElementById('style-other-container') || document.getElementById('styles-grid');
    if (container) container.insertAdjacentElement('beforeend', wrap);
  }
  const input = wrap.querySelector('input');
  if (input && window._roeyaCustomStyle) {
    input.value = window._roeyaCustomStyle;
  }
  return wrap;
}

function selectStyleCard(styleName) {
  const cards = document.querySelectorAll('.style-card');
  const wasSelected = window._roeyaSelectedStyle === styleName;

  cards.forEach((c) => c.classList.remove('selected'));
  _removeCustomStyleInput();
  window._roeyaCustomStyle = null;

  if (wasSelected) {
    // Deselect if clicked again
    window._roeyaSelectedStyle = null;
    updateContinueButtonStyle(null);
  } else {
    window._roeyaSelectedStyle = styleName;
    const active = document.querySelector(`.style-card[data-style="${styleName}"]`);
    if (active) active.classList.add('selected');
    updateContinueButtonStyle(styleName);
  }
}

function updateContinueButtonStyle(styleName) {
  const btn = document.getElementById('btn-continue-style');
  if (!btn) return;
  if (styleName) {
    let displayLabel = styleName;
    if (currentLang === 'ar') {
      if (styleName === 'Other') {
        displayLabel = 'نمط مخصص';
      } else {
        const card = document.querySelector(`.style-card[data-style="${styleName}"]`);
        displayLabel = (card && card.getAttribute('data-name-ar')) || styleName;
      }
    } else if (styleName === 'Other') {
      displayLabel = 'Custom Style';
    }
    btn.textContent = currentLang === 'ar'
      ? `متابعة مع ${displayLabel}`
      : `Continue with ${displayLabel}`;
  } else {
    btn.textContent = currentLang === 'ar'
      ? 'متابعة ←'
      : 'Continue →';
  }
}

function onCustomStyleInput(val) {
  window._roeyaCustomStyle = val.trim() || null;
}

function selectStyleCardOther() {
  const cards = document.querySelectorAll('.style-card');
  const wasSelected = window._roeyaSelectedStyle === 'Other';
  cards.forEach((c) => c.classList.remove('selected'));

  if (wasSelected) {
    window._roeyaSelectedStyle = null;
    window._roeyaCustomStyle = null;
    updateContinueButtonStyle(null);
    _removeCustomStyleInput();
  } else {
    window._roeyaSelectedStyle = 'Other';
    const card = document.getElementById('style-card-other');
    if (card) card.classList.add('selected');
    updateContinueButtonStyle('Other');
    const wrap = _ensureCustomStyleInput();
    const input = wrap.querySelector('input');
    if (input) input.focus();
  }
}

function skipStyleAndContinue() {
  window._roeyaSelectedStyle = null;
  window._roeyaCustomStyle   = null;
  const cards = document.querySelectorAll('.style-card');
  cards.forEach((c) => c.classList.remove('selected'));
  _removeCustomStyleInput();

  _prevStepBeforeForm = 'style';
  goToDetailForm();
}

function confirmStyleAndContinue() {
  const customInput = document.getElementById('custom-style-input');
  const custom = customInput ? customInput.value.trim() : '';

  if (custom) {
    window._roeyaCustomStyle = custom;
  }

  _prevStepBeforeForm = 'style';
  goToDetailForm();
}

/**
 * Restore the previously-selected style values when navigating back
 * to the style-selection page.
 */
function restoreStylePageState() {
  const cards = document.querySelectorAll('.style-card');
  cards.forEach((c) => c.classList.remove('selected'));

  if (window._roeyaSelectedStyle) {
    const active = document.querySelector(`.style-card[data-style="${window._roeyaSelectedStyle}"]`);
    if (active) active.classList.add('selected');
    if (window._roeyaSelectedStyle === 'Other') {
      _ensureCustomStyleInput();
    } else {
      _removeCustomStyleInput();
    }
    updateContinueButtonStyle(window._roeyaSelectedStyle);
  } else {
    _removeCustomStyleInput();
    updateContinueButtonStyle(null);
  }
}

function goToDetailForm() {
  showSection(`form-${selectedType}`);
  if (selectedType === 'residential') {
    updateResStyleBanner();
    resInitPalettes();
    resAutoProjectName();
    // Populate furniture dropdown if a room type was already selected
    const spaceSelect = document.querySelector('#res-form [name="spaceType"]');
    resPopulateFurnitureOptions(spaceSelect ? spaceSelect.value : '');
  }
  if (selectedType === 'commercial') {
    updateComStyleBanner();
    comInitPalettes();
    comAutoProjectName();
    const typeSelect = document.querySelector('#com-form [name="businessType"]');
    const bType = typeSelect ? typeSelect.value : '';
    comPopulateEquipment(bType);
    comPopulateZones(bType);
  }
  if (selectedType === 'administrative') {
    updateAdmStyleBanner();
    admInitPalettes();
    admAutoProjectName();
    const typeSelect = document.querySelector('#adm-form [name="spaceType"]');
    const sType = typeSelect ? typeSelect.value : '';
    admPopulateEquipment(sType);
    admPopulateZones(sType);
  }
  if (selectedType === 'hospitality') {
    updateHosStyleBanner();
    hosInitPalettes();
    hosAutoProjectName();
    const typeSelect = document.querySelector('#hos-form [name="spaceType"]');
    const sType = typeSelect ? typeSelect.value : '';
    hosPopulateFixtures(sType);
    hosPopulateAmenities(sType);
  }
}

/* ============================================================
   RESIDENTIAL FORM — style banner & wet-area toggles
   ============================================================ */

/**
 * Populates the style summary banner in the residential form.
 * Sources (in priority order):
 *   1. window._roeyaSelectedStyle  — chosen on the style-selection page
 * When no style is available, the picker dropdown is revealed instead.
 */
function updateResStyleBanner() {
  const t = translations[currentLang];
  const banner     = document.getElementById('res-style-banner');
  const pickerWrap = document.getElementById('res-style-picker-wrap');
  const styleText  = document.getElementById('res-style-banner-text');
  const sourceText = document.getElementById('res-style-banner-source');
  if (!banner || !pickerWrap || !styleText) return;

  const selectedStyle = window._roeyaSelectedStyle || null;

  if (selectedStyle) {
    // A style was explicitly chosen on the style page
    styleText.textContent  = selectedStyle;
    sourceText.textContent = t.res_style_banner_set;
    banner.style.display     = '';
    pickerWrap.style.display = 'none';
  } else {
    // No style at all — show inline picker
    banner.style.display     = 'none';
    pickerWrap.style.display = '';
  }
}

/**
 * Called when the user clicks "Change style" in the residential form.
 * Returns them to the style-selection page; on continue they come back here.
 */
function resChangeStyle() {
  _prevStepBeforeForm = 'style';
  showSection('select-style');
}

/* ============================================================
   SECTION NAVIGATION — single definition with style-page hook
   ============================================================ */
function showSection(id) {
  document
    .querySelectorAll('.section')
    .forEach((s) => s.classList.remove('active'));
  const target = document.getElementById(id);
  if (target) {
    target.classList.add('active');
    currentSection = id;
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  closeMobileMenu();

  // Restore style dropdown state when returning to the style page
  if (id === 'select-style') {
    restoreStylePageState();
  }
  // Refresh the style banner whenever the residential form is re-entered
  if (id === 'form-residential') {
    updateResStyleBanner();
    resInitPalettes();
    resAutoProjectName();
  }
  // Refresh the style banner whenever the commercial form is re-entered
  if (id === 'form-commercial') {
    updateComStyleBanner();
    comInitPalettes();
    comAutoProjectName();
  }
  // Refresh the style banner whenever the administrative form is re-entered
  if (id === 'form-administrative') {
    updateAdmStyleBanner();
    admInitPalettes();
    admAutoProjectName();
  }
  // Refresh hospitality style banner
  if (id === 'form-hospitality') {
    updateHosStyleBanner();
    hosInitPalettes();
    hosAutoProjectName();
  }
  if (id === 'furniture-estimator' && typeof window.feFitViewport === 'function') {
    requestAnimationFrame(() => window.feFitViewport());
  }
}


/* ============================================================
   TOAST NOTIFICATION
   ============================================================ */
function showToast(message) {
  const toast = document.getElementById("toast");
  if (!toast) return;
  toast.textContent = message;
  toast.classList.add("show");
  setTimeout(() => toast.classList.remove("show"), 2800);
}


/* ============================================================
   MOBILE MENU
   ============================================================ */
function toggleMobileMenu() {
  const links = document.getElementById("nav-links");
  if (links) links.classList.toggle("mobile-open");
}
function closeMobileMenu() {
  const links = document.getElementById("nav-links");
  if (links) links.classList.remove("mobile-open");
}

/* ============================================================
   NAVBAR SCROLL EFFECT
   ============================================================ */
window.addEventListener(
  "scroll",
  () => {
    const navbar = document.getElementById("navbar");
    if (!navbar) return;
    if (window.scrollY > 10) {
      navbar.style.boxShadow = "0 4px 24px rgba(30,58,95,0.12)";
    } else {
      navbar.style.boxShadow = "";
    }
  },
  { passive: true },
);

