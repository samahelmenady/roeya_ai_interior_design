/* ============================================================
   LEGACY PREVIEW SUBMISSION
   ============================================================ */
function submitFormPreviewOnly(e) {
  e.preventDefault();
  const form = e.target;
  const nameEl = form.querySelector('[name="projectName"]');

  if (nameEl && !nameEl.value.trim()) {
    nameEl.focus();
    showToast(
      currentLang === "ar"
        ? "من فضلك أدخل اسم المشروع."
        : "Please enter a project name.",
    );
    return;
  }

  // Update result summary with project name & type
  const resTypeEl = document.getElementById("res-type");
  if (resTypeEl) {
    const typeName = selectedType
      ? translations[currentLang][`type_${selectedType.substring(0, 3)}`] ||
        selectedType
      : "Design Project";
    const spaceEl =
      form.querySelector('[name="spaceType"]') ||
      form.querySelector('[name="businessType"]');
    const spaceName = spaceEl ? spaceEl.value : "";
    resTypeEl.textContent = spaceName ? `${typeName} — ${spaceName}` : typeName;
  }

  showSection("results");
  showToast(
    currentLang === "ar"
      ? "✦ تم توليد مفهوم التصميم!"
      : "✦ Design concept generated!",
  );
}

/* ============================================================
   API FORM SUBMISSION
   ============================================================ */
function getProjectTypeFromForm(form) {
  const section = form.closest(".section");
  if (!section || !section.id) return selectedType || "design";
  return section.id.replace("form-", "") || selectedType || "design";
}

function normalizeFieldName(name) {
  return name.replace(/_(res|com|adm|hos)$/i, "");
}

function cleanValue(value) {
  if (typeof value !== "string") return value;
  const trimmed = value.trim();
  return trimmed ? trimmed : null;
}

function collectFormData(form) {
  const data = {
    projectType: getProjectTypeFromForm(form),
    language: currentLang,
  };
  const grouped = {};
  const fieldMap = {
    prefColors: "preferredColors",
    avoidColors: "colorsToAvoid",
    furniture: "furnitureRequirements",
    inspiration: "personalInspiration",
    condition: "currentCondition",
  };

  form.querySelectorAll("input, select, textarea").forEach((field) => {
    if (!field.name || field.disabled) return;
    const rawName = normalizeFieldName(field.name);
    const name = fieldMap[rawName] || rawName;

    if (field.type === "file") {
      if (field.files && field.files.length) {
        data.uploads = data.uploads || {};
        data.uploads[name] = Array.from(field.files).map((file) => ({
          name: file.name,
          type: file.type || "not specified",
          size: file.size,
        }));
      }
      return;
    }

    if (field.type === "checkbox") {
      if (field.checked) {
        grouped[name] = grouped[name] || [];
        grouped[name].push(field.value);
      }
      return;
    }

    const value = cleanValue(field.value);
    if (value !== null) data[name] = value;
  });

  Object.keys(grouped).forEach((name) => {
    if (name === "fixtures") {
      data.lighting = data.lighting || {};
      data.lighting.fixtures = grouped[name];
    } else {
      data[name] = grouped[name];
    }
  });

  const lightingMap = {
    lightPurpose: "purpose",
    naturalLight: "natural_light",
    lightTemp: "temperature",
  };

  Object.keys(lightingMap).forEach((source) => {
    if (data[source]) {
      data.lighting = data.lighting || {};
      data.lighting[lightingMap[source]] = data[source];
      delete data[source];
    }
  });

  if (!data.uploads) {
    data.uploads = {
      status: "placeholder_only",
      imagesProvided: false,
      note: "Upload UI exists, but no image file was submitted.",
    };
  }

  // Merge images collected on the upload page (base64 data URIs)
  if (window._roeyaSpacePhotoB64 || window._roeyaBrandLogoB64) {
    data.uploads = { imagesProvided: true };
    if (window._roeyaSpacePhotoB64) data.uploads.spacePhoto     = window._roeyaSpacePhotoB64;
    if (window._roeyaBrandLogoB64)  data.uploads.brandLogo      = window._roeyaBrandLogoB64;
  }

  // Merge style chosen on the style-selection page (only if not already set by the form)
  if (!data.interiorStyle && window._roeyaSelectedStyle) {
    data.interiorStyle = window._roeyaSelectedStyle;
  }
  if (!data.customStyle && window._roeyaCustomStyle) {
    data.customStyle = window._roeyaCustomStyle;
  }
  if (window._roeyaSelectedPaletteMeta && data.prefColors && data.prefColors.startsWith(window._roeyaSelectedPaletteMeta.name)) {
    data.colorPaletteMeta = window._roeyaSelectedPaletteMeta;
  }

  return data;
}

// Track in-flight request so we can abort it and prevent duplicates
let _activeController = null;

function setSubmitLoading(button, isLoading, stageText) {
  if (!button) return;
  if (isLoading) {
    if (!button.dataset.originalText) {
      button.dataset.originalText = button.textContent;
    }
    button.disabled = true;
    button.textContent = stageText || (currentLang === 'ar' ? 'جارٍ توليد مفهوم التصميم…' : 'Generating your design concept…');
  } else {
    button.disabled = false;
    button.textContent =
      button.dataset.originalText || translations[currentLang].generate_btn;
    delete button.dataset.originalText;
  }
}


async function submitForm(e) {
  e.preventDefault();
  const form = e.target;
  const nameEl = form.querySelector('[name="projectName"]');
  const submitButton = form.querySelector('[type="submit"]');

  // ── Duplicate submission guard ───────────────────────────────────────────
  if (submitButton && submitButton.disabled) {
    console.warn('ROEYA: generate already in progress — ignoring duplicate submit.');
    return;
  }

  // Auto-generate project name for the redesigned residential form
  if (form.id === 'res-form') {
    resAutoProjectName();
    resUpdateFurnitureHidden();
  }
  // Auto-generate project name for the redesigned commercial form
  if (form.id === 'com-form') {
    comAutoProjectName();
    comUpdateEquipmentHidden();
  }
  // Auto-generate project name for the redesigned administrative form
  if (form.id === 'adm-form') {
    admAutoProjectName();
    admUpdateEquipmentHidden();
  }
  // Auto-generate project name for the redesigned hospitality form
  if (form.id === 'hos-form') {
    hosAutoProjectName();
    hosUpdateFixturesHidden();
  }

  if (nameEl && !nameEl.value.trim()) {
    if (form.id === 'res-form') {
      nameEl.value = 'Residential Design';
    } else if (form.id === 'com-form') {
      nameEl.value = 'Commercial Design';
    } else if (form.id === 'adm-form') {
      nameEl.value = 'Administrative Design';
    } else if (form.id === 'hos-form') {
      nameEl.value = 'Hospitality Design';
    } else {
      nameEl.focus();
      showToast("Please enter a project name.");
      return;
    }
  }

  const payload = collectFormData(form);
  const requiredSpace =
    payload.spaceType ||
    payload.businessType ||
    payload.space_type ||
    payload.business_type;
  if (!requiredSpace) {
    showToast("Please choose the space or business type.");
    return;
  }
  if (window._roeyaGenerating) return;
  window._lastDesignPayload = payload;
  window._roeyaGenerating = true;

  // ── Abort any stale in-flight request ────────────────────────────────────
  if (_activeController) {
    _activeController.abort();
  }
  _activeController = new AbortController();
  const signal = _activeController.signal;

  // ── 5-minute timeout aligned with Gemini (analysis+concept) + OpenRouter (180s gen + 45s download) ──
  const REQUEST_TIMEOUT_MS = 300_000;
  const timeoutId = setTimeout(() => {
    if (_activeController) _activeController.abort();
  }, REQUEST_TIMEOUT_MS);

  setSubmitLoading(
    submitButton,
    true,
    currentLang === 'ar'
      ? 'جارٍ إعداد مفهوم التصميم وتوليد الصورة…'
      : 'Preparing design concept & generating image…'
  );

  console.log("ROEYA payload sent to backend:", payload);
  console.time("ROEYA total request");

  try {
    const response = await fetch(`${API_BASE}/api/generate-design`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal,
    });

    const result = await response.json().catch(() => ({}));
    console.timeEnd("ROEYA total request");
    console.log("ROEYA backend response:", result);
    console.log(
      "Final image prompt:",
      result.image_generation_prompt || "Not generated",
    );
    console.log(
      "Image status:",
      result.image_generation_status || "Not generated",
    );

    // ── Route to correct display based on response ─────────────────────────
    // A "success: false" at concept level = Gemini unavailable → show unavailable.
    // A concept with success + failed image = still show the concept + error note.
    if (result.success === false && !result.design_brief) {
      // Pure Gemini failure — no concept generated at all.
      setSubmitLoading(submitButton, false);
      renderUnavailableState(result.error);
      return;
    }

    if (!response.ok && !result.design_brief) {
      throw new Error(result.error || "Backend request failed.");
    }

    // ── Render whatever we got ─────────────────────────────────────────────
    renderDesignResult(result);
    showSection("results");

    if (result.image_generation_status === 'failed') {
      const errMsg = result.image_generation_error || '';
      let userFriendlyErr;
      if (errMsg.includes('quota') || errMsg.includes('429') || errMsg.includes('neurons')) {
        userFriendlyErr = currentLang === 'ar'
          ? 'تم توليد مفهوم التصميم ✓ — نفد حصة توليد الصور اليومية، المحتوى النصي متاح.'
          : 'Design concept generated ✓ — daily image quota exhausted; text concept is available.';
      } else if (errMsg.includes('auth') || errMsg.includes('401') || errMsg.includes('403')) {
        userFriendlyErr = currentLang === 'ar'
          ? 'تم توليد مفهوم التصميم ✓ — خطأ في مصادقة توليد الصور.'
          : 'Design concept generated ✓ — image generation authentication error.';
      } else if (errMsg.includes('not configured') || errMsg.includes('CF_NOT_CONFIGURED')) {
        userFriendlyErr = currentLang === 'ar'
          ? 'تم توليد مفهوم التصميم ✓ — توليد الصور غير مُهيَّأ.'
          : 'Design concept generated ✓ — image generation is not configured.';
      } else {
        userFriendlyErr = currentLang === 'ar'
          ? 'تم توليد مفهوم التصميم ✓ — تعذّر توليد الصورة.'
          : 'Design concept generated ✓ — image generation failed.';
      }
      showToast(userFriendlyErr);
    } else {
      showToast(
        currentLang === 'ar' ? '✦ مفهوم التصميم جاهز!' : '✦ Design concept generated!'
      );
    }
  } catch (error) {
    console.timeEnd("ROEYA total request");
    if (error.name === 'AbortError') {
      showResultError(
        currentLang === 'ar'
          ? 'انتهت مهلة الطلب. يرجى التحقق من الاتصال والمحاولة مجدداً.'
          : 'Request timed out. Please check your connection and try again.'
      );
    } else {
      showResultError(
        currentLang === 'ar'
          ? 'عذراً، تعذر على رؤيــة توليد المفهوم الآن. يرجى مراجعة الخادم والمحاولة مجدداً.'
          : 'Sorry, ROEYA could not generate the concept right now. Please check the backend and try again.'
      );
    }
  } finally {
    window._roeyaGenerating = false;
    clearTimeout(timeoutId);
    _activeController = null;
    setSubmitLoading(submitButton, false);
  }
}

/* ============================================================
   DEMO RESULT
   ============================================================ */
function loadDemoAndShow() {
  selectedType = "residential";
  previousFormId = "form-residential";
  const resTypeEl = document.getElementById("res-type");
  if (resTypeEl)
    resTypeEl.textContent =
      translations[currentLang].sp_bedroom || "Residential Bedroom";
  showSection("results");
}

/* ============================================================
   EDIT REQUIREMENTS (back to last form)
   ============================================================ */
function editRequirements() {
  if (previousFormId) {
    showSection(previousFormId);
  } else {
    showSection("project-types");
  }
}

/* ============================================================
   COPY PROMPT
   ============================================================ */
function copyPrompt() {
  const promptText = document.getElementById("prompt-text");
  if (!promptText) return;
  const text = promptText.textContent || promptText.innerText;
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(() => {
      showToast(
        currentLang === "ar"
          ? "تم نسخ البرومبت!"
          : "Prompt copied to clipboard!",
      );
    });
  } else {
    // Fallback
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    document.execCommand("copy");
    document.body.removeChild(ta);
    showToast(
      currentLang === "ar" ? "تم نسخ البرومبت!" : "Prompt copied to clipboard!",
    );
  }
}

