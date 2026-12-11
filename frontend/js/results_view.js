function textOrFallback(value) {
  if (Array.isArray(value)) return value.filter(Boolean).join(", ");
  return value || "Not specified";
}

function updateText(selector, value) {
  const el = document.querySelector(selector);
  if (el) el.textContent = textOrFallback(value);
}

function renderList(selector, items, mapper) {
  const el = document.querySelector(selector);
  if (!el) return;
  const values = Array.isArray(items) ? items : [];
  el.innerHTML = "";
  values.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = mapper ? mapper(item) : String(item);
    el.appendChild(li);
  });
  if (!values.length) {
    const li = document.createElement("li");
    li.textContent = textOrFallback(null);
    el.appendChild(li);
  }
}

function ensureDynamicDetailCard(id, title, listMode) {
  let card = document.getElementById(id);
  if (card) return card;

  const grid = document.querySelector(".result-details-grid");
  if (!grid) return null;

  card = document.createElement("div");
  card.className = "detail-card";
  card.id = id;

  const heading = document.createElement("h4");
  heading.textContent = title;

  const body = document.createElement(listMode ? "ul" : "p");
  if (listMode) body.className = "detail-list";

  card.appendChild(heading);
  card.appendChild(body);
  grid.insertBefore(card, grid.querySelector(".prompt-card"));
  return card;
}

function renderDynamicTextCard(id, title, value) {
  const card = ensureDynamicDetailCard(id, title, false);
  if (!card) return;
  const body = card.querySelector("p");
  if (body) body.textContent = textOrFallback(value);
}

function renderDynamicListCard(id, title, items) {
  const card = ensureDynamicDetailCard(id, title, true);
  if (!card) return;
  const list = card.querySelector("ul");
  if (!list) return;
  list.innerHTML = "";
  const values = Array.isArray(items) ? items : [];
  values.forEach((item) => {
    const li = document.createElement("li");
    li.textContent = String(item);
    list.appendChild(li);
  });
  if (!values.length) {
    const li = document.createElement("li");
    li.textContent = textOrFallback(null);
    list.appendChild(li);
  }
}

const RES_SHOWCASE_T = {
  ar: {
    h1: "صالة",
    sub: "مفهوم التصميم جاهز للعرض على العميل",
    edit: "تعديل المتطلبات",
    pdf: "تصدير PDF",
    fresh: "ابدأ تصميمًا جديدًا",
    big: "تكبير",
    regen: "إعادة التوليد",
    dl: "تحميل الصورة",
    busy: "جارٍ توليد نسخة جديدة…",
    summary: "ملخص التصميم",
    kType: "نوع المشروع",
    vType: "غرفة معيشة سكنية",
    kStyle: "الأسلوب",
    vStyle: "جاباندي عصري",
    kMood: "الجو العام",
    vMood: "هادئ، دافئ، عملي",
    kColors: "الألوان",
    kLayout: "التوزيع المقترح",
    concept: "فكرة التصميم",
    quote:
      "مساحة هادئة تجمع بساطة التصميم الياباني ودفء الطابع الإسكندنافي، يحتضنها قوس بلون زيتوني عميق ويغمرها ضوء النهار الناعم.",
    more:
      "تتوزع الجلسة المنحنية حول طاولة من خشب البلوط لتشجّع على الحوار، بينما تمنح الأقمشة ذات الملمس الواضح والقطع الخزفية المصنوعة يدويًا عمقًا بصريًا دون ازدحام.",
    colors: "لوحة الألوان",
    colorsHint:
      "عرض كل لون يعكس حصته المقترحة في الغرفة. اضغط على اللون لنسخ رمزه.",
    materials: "الخامات المقترحة",
    furniture: "مقترحات الأثاث",
    lighting: "مقترحات الإضاءة",
    prompt: "برومبت توليد الصورة",
    promptHint: "النص المستخدم لإنشاء هذا التصوّر",
    copy: "نسخ البرومبت",
    close: "إغلاق",
    hexCopied: "تم نسخ رمز اللون ",
    alt: "غرفة معيشة بكنبة منحنية فاتحة وطاولة خشبية دائرية وقوس جداري زيتوني",
    promptText:
      "أنشئ تصورًا واقعيًا لغرفة معيشة سكنية بأسلوب جاباندي عصري، بأجواء هادئة ودافئة وعملية. كنبة منحنية منخفضة من البوكليه العاجي، طاولة قهوة دائرية من البلوط بقاعدة أسطوانية، كرسي جانبي زيتوني، وكونسول خشبي مضلّع داخل قوس جداري زيتوني عميق تتوسطه لوحة لمنظر طبيعي. نوافذ مقوسة بإطارات سوداء، ستائر كتان بكامل الارتفاع، خزف مطفي، وسجادة منسوجة بلون محايد. لوحة الألوان: بيج، أبيض عاجي، زيتوني وخشب دافئ. إضاءة LED مخفية دافئة 2700 كلفن.",
    showcaseRegenToast: "هذه معاينة ثابتة لشكل النتائج — ابدأ تصميمًا لتوليد صور بالذكاء الاصطناعي.",
  },
  en: {
    h1: "Living room",
    sub: "Your design concept is ready to present",
    edit: "Edit requirements",
    pdf: "Export PDF",
    fresh: "Start new design",
    big: "Enlarge",
    regen: "Regenerate",
    dl: "Download image",
    busy: "Generating a new version…",
    summary: "Design summary",
    kType: "Project",
    vType: "Residential living room",
    kStyle: "Style",
    vStyle: "Modern Japandi",
    kMood: "Mood",
    vMood: "Calm, warm, functional",
    kColors: "Colors",
    kLayout: "Layout",
    concept: "Design concept",
    quote:
      "A quiet room that joins Japanese restraint with Scandinavian warmth, held by a deep olive arch and washed in soft daylight.",
    more:
      "Curved seating gathers around an oak table to invite conversation, while tactile fabrics and hand-finished ceramics add depth without clutter.",
    colors: "Color palette",
    colorsHint:
      "Each color's width reflects its suggested share of the room. Select a color to copy its code.",
    materials: "Recommended materials",
    furniture: "Furniture",
    lighting: "Lighting",
    prompt: "Image generation prompt",
    promptHint: "The text used to create this visualization",
    copy: "Copy prompt",
    close: "Close",
    hexCopied: "Color code copied ",
    alt: "Living room with a curved ivory sofa, round wooden table and olive wall arch",
    promptText:
      "Create a photorealistic residential living room in a Modern Japandi style. Mood: calm, warm, functional. A low curved ivory bouclé sofa, a round oak coffee table with a drum base, an olive accent chair and a fluted wood console set inside a deep olive arched niche with a framed landscape painting. Arched black-framed windows, full-height linen curtains, matte ceramics and a woven neutral rug. Palette: beige, off-white, olive and warm wood. Lighting: warm concealed LED with a table lamp, 2700K. Professional interior photography, natural perspective.",
    showcaseRegenToast: "This is a static results preview — start a design to generate live AI images.",
  },
};

const RES_SHOWCASE_COLORS = [
  { hex: "#E8DCC8", ar: "بيج", en: "Beige", useAr: "الجدران والسجاد", useEn: "Walls and rug" },
  { hex: "#FFF9F0", ar: "أبيض عاجي", en: "Off-white", useAr: "الكنبة والستائر", useEn: "Sofa and curtains" },
  { hex: "#6B7A5B", ar: "زيتوني", en: "Olive", useAr: "القوس والمنسوجات", useEn: "Arch and textiles" },
  { hex: "#C4A07C", ar: "خشب دافئ", en: "Warm wood", useAr: "الطاولة والكونسول", useEn: "Table and console" },
];

const RES_SHOWCASE_MATS = [
  { color: "#9a6b43", ar: "بلوط طبيعي", en: "Natural oak", useAr: "الطاولة والكونسول", useEn: "Table and console" },
  { color: "#d9ccb4", ar: "كتان", en: "Linen", useAr: "الستائر والوسائد", useEn: "Curtains and cushions" },
  { color: "#c9bca4", ar: "سيراميك مطفي", en: "Matte ceramic", useAr: "المزهريات وقاعدة المصباح", useEn: "Vases and lamp base" },
];

const RES_SHOWCASE_FURN = [
  {
    path: "M5 27V18q0-4 4-4h3v8h28v-8h3q4 0 4 4v9zM12 17q2-6 14-6t14 6M9 27v4M43 27v4",
    ar: "كنبة منحنية منخفضة",
    en: "Low curved sofa",
    useAr: "بوكليه عاجي مع وسائد زيتونية",
    useEn: "Ivory bouclé with olive cushions",
  },
  {
    path: "M4 15q22-8 44 0-22 8-44 0zM4 15v4q22 8 44 0v-4M16 23v10q10 4 20 0V23",
    ar: "طاولة قهوة دائرية",
    en: "Round coffee table",
    useAr: "بلوط بلون دافئ، قاعدة أسطوانية، قطر 120 سم",
    useEn: "Warm-toned oak, drum base, 120 cm diameter",
  },
  {
    path: "M12 22V12q0-6 8-6h12q8 0 8 6v10M9 20h6v6h22v-6h6v12H9zM13 32v3M39 32v3",
    ar: "كرسي جانبي مستدير",
    en: "Rounded accent chair",
    useAr: "قماش زيتوني منسوج قرب مدخل الضوء",
    useEn: "Woven olive fabric, placed near the light",
  },
];

const RES_SHOWCASE_LIGHTS = [
  {
    path: "M4 7h44M8 7v4h36V7M14 17l-3 7M26 17v8M38 17l3 7",
    ar: "إنارة LED مخفية",
    en: "Concealed LED cove",
    useAr: "على محيط السقف لضوء غير مباشر",
    useEn: "Around the ceiling for indirect light",
  },
  {
    path: "M19 6h14l6 13H13zM26 19v4M20 29q0-6 6-6t6 6-6 6-6-6M14 35h24",
    ar: "مصباح طاولة خزفي",
    en: "Ceramic table lamp",
    useAr: "على الكونسول بغطاء كتاني",
    useEn: "On the console, with a linen shade",
  },
  {
    path: "M26 3v14M14 27q0-10 12-10t12 10zM22 32v3M30 32v3",
    ar: "إضاءة معلقة",
    en: "Pendant light",
    useAr: "قطعة واحدة بسيطة فوق منطقة الجلوس",
    useEn: "One simple fitting above the seating area",
  },
];

function safeHex(hex, fallback) {
  return /^#[0-9a-f]{6}$/i.test(hex || "") ? hex : fallback;
}

function isDarkHex(hex) {
  const clean = safeHex(hex, "#E8DCC8").slice(1);
  const r = parseInt(clean.slice(0, 2), 16);
  const g = parseInt(clean.slice(2, 4), 16);
  const b = parseInt(clean.slice(4, 6), 16);
  const lum = (0.299 * r + 0.587 * g + 0.114 * b) / 255;
  return lum < 0.56;
}

function copyTextWithToast(text, successMsg) {
  if (navigator.clipboard && navigator.clipboard.writeText) {
    navigator.clipboard.writeText(text).then(
      () => showToast(successMsg),
      () => showToast(successMsg),
    );
  } else {
    const ta = document.createElement("textarea");
    ta.value = text;
    document.body.appendChild(ta);
    ta.select();
    try {
      document.execCommand("copy");
    } catch (_) {}
    ta.remove();
    showToast(successMsg);
  }
}

function applyResultsChromeLanguage() {
  const dict = RES_SHOWCASE_T[currentLang] || RES_SHOWCASE_T.en;
  document.querySelectorAll("#results [data-res-t]").forEach((el) => {
    const key = el.getAttribute("data-res-t");
    if (key && dict[key] !== undefined) {
      if (!window._roeyaHasLiveResult || (key !== "h1" && key !== "sub")) {
        el.textContent = dict[key];
      }
    }
  });
  if (!window._roeyaHasLiveResult) {
    renderStaticResultsShowcase();
  }
}

function renderPalette(colors) {
  const palette = Array.isArray(colors) ? colors : [];
  const fallbacks = ["#E8DCC8", "#FFF9F0", "#6B7A5B", "#C4A07C", "#1F3A5F"];
  const dict = RES_SHOWCASE_T[currentLang] || RES_SHOWCASE_T.en;

  const dotsContainer = document.getElementById("res-colors-dots");
  if (dotsContainer) {
    dotsContainer.innerHTML = "";
    palette.forEach((color, index) => {
      const hex = safeHex(color && color.hex, fallbacks[index] || "#D8D1C7");
      const dot = document.createElement("i");
      dot.style.background = hex;
      dot.title = (color && (color.name || color.usage)) || hex;
      dotsContainer.appendChild(dot);
    });
  }

  const swatches = document.getElementById("res-palette");
  if (!swatches) return;
  swatches.innerHTML = "";
  if (!palette.length) {
    const empty = document.createElement("div");
    empty.style.padding = "20px";
    empty.style.color = "#636a76";
    empty.textContent = textOrFallback(null);
    swatches.appendChild(empty);
    return;
  }

  palette.forEach((color, index) => {
    const hex = safeHex(color && color.hex, fallbacks[index] || "#D8D1C7");
    const btn = document.createElement("button");
    btn.type = "button";
    btn.className = "res-sw";
    btn.dataset.hex = hex;
    btn.style.background = hex;
    btn.style.color = isDarkHex(hex) ? "#fff" : "#1d2a3e";
    btn.style.flex = "1 1 0";
    btn.style.setProperty("--hover", "1.3");

    const topSpan = document.createElement("span");
    const strong = document.createElement("strong");
    strong.textContent = (color && color.name) || (currentLang === "ar" ? "لون" : "Color");
    topSpan.appendChild(strong);
    if (color && color.usage) {
      topSpan.appendChild(document.createElement("br"));
      const small = document.createElement("small");
      small.textContent = color.usage;
      topSpan.appendChild(small);
    }

    const code = document.createElement("code");
    code.textContent = hex;

    btn.appendChild(topSpan);
    btn.appendChild(code);
    btn.onclick = () => copyTextWithToast(hex, `${dict.hexCopied}${hex}`);
    swatches.appendChild(btn);
  });
}

function renderTrioList(listId, items, mode, fallbackColors) {
  const el = document.getElementById(listId);
  if (!el) return;
  el.innerHTML = "";
  const list = Array.isArray(items) ? items : [];
  if (!list.length) {
    const li = document.createElement("li");
    li.style.gridTemplateColumns = "1fr";
    const div = document.createElement("div");
    const p = document.createElement("p");
    p.textContent = textOrFallback(null);
    div.appendChild(p);
    li.appendChild(div);
    el.appendChild(li);
    return;
  }

  const iconsFurn = RES_SHOWCASE_FURN.map((f) => f.path);
  const iconsLight = RES_SHOWCASE_LIGHTS.map((l) => l.path);
  const matColors = fallbackColors || ["#9a6b43", "#d9ccb4", "#c9bca4", "#6B7A5B"];

  list.forEach((item, idx) => {
    const li = document.createElement("li");

    if (mode === "material") {
      const chip = document.createElement("span");
      chip.className = "res-chip";
      chip.style.background =
        (item && item.color) || matColors[idx % matColors.length];
      li.appendChild(chip);
    } else {
      const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
      svg.setAttribute("viewBox", "0 0 52 40");
      svg.setAttribute("aria-hidden", "true");
      const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
      const iconPool = mode === "furniture" ? iconsFurn : iconsLight;
      path.setAttribute(
        "d",
        (item && item.path) || iconPool[idx % iconPool.length],
      );
      svg.appendChild(path);
      li.appendChild(svg);
    }

    const body = document.createElement("div");
    const title = document.createElement("h3");
    const desc = document.createElement("p");

    if (typeof item === "string") {
      const parts = item.split(/[:\-–—]/);
      if (parts.length > 1) {
        title.textContent = parts[0].trim();
        desc.textContent = parts.slice(1).join(" - ").trim();
      } else {
        title.textContent = item;
        desc.textContent = "";
      }
    } else if (item && typeof item === "object") {
      title.textContent = item.title || item.name || textOrFallback(null);
      desc.textContent = item.desc || item.usage || "";
    }

    body.appendChild(title);
    if (desc.textContent) body.appendChild(desc);
    li.appendChild(body);
    el.appendChild(li);
  });
}

function renderStaticResultsShowcase() {
  const isAr = currentLang === "ar";
  const dict = RES_SHOWCASE_T[isAr ? "ar" : "en"];

  const img = document.getElementById("res-room-img");
  const placeholder = document.getElementById("res-img-placeholder");
  if (img) {
    img.src = "assets/results-showcase.jpg";
    img.alt = dict.alt;
    img.style.display = "block";
  }
  if (placeholder) placeholder.hidden = true;

  const zimg = document.getElementById("res-zimg");
  if (zimg) zimg.alt = dict.alt;

  const dlBtn = document.getElementById("btn-download-img");
  if (dlBtn) dlBtn.hidden = false;
  const regenBtn = document.getElementById("btn-regenerate-img");
  if (regenBtn) regenBtn.hidden = false;

  updateText("#res-title-h1", dict.h1);
  updateText("#res-title-sub", dict.sub);
  updateText("#res-type", dict.vType);
  updateText("#res-style", dict.vStyle);
  updateText("#res-mood", dict.vMood);

  const layoutRow = document.getElementById("res-row-layout");
  if (layoutRow) layoutRow.hidden = true;

  updateText("#res-quote", dict.quote);
  const moreEl = document.getElementById("res-concept-more");
  if (moreEl) {
    moreEl.textContent = dict.more;
    moreEl.hidden = false;
  }
  const noteEl = document.getElementById("res-note");
  if (noteEl) noteEl.hidden = true;

  renderPalette(
    RES_SHOWCASE_COLORS.map((c) => ({
      hex: c.hex,
      name: isAr ? c.ar : c.en,
      usage: isAr ? c.useAr : c.useEn,
    })),
  );

  renderTrioList(
    "res-mats",
    RES_SHOWCASE_MATS.map((m) => ({
      color: m.color,
      title: isAr ? m.ar : m.en,
      desc: isAr ? m.useAr : m.useEn,
    })),
    "material",
  );

  renderTrioList(
    "res-furn",
    RES_SHOWCASE_FURN.map((f) => ({
      path: f.path,
      title: isAr ? f.ar : f.en,
      desc: isAr ? f.useAr : f.useEn,
    })),
    "furniture",
  );

  renderTrioList(
    "res-lights",
    RES_SHOWCASE_LIGHTS.map((l) => ({
      path: l.path,
      title: isAr ? l.ar : l.en,
      desc: isAr ? l.useAr : l.useEn,
    })),
    "lighting",
  );

  const promptText = document.getElementById("prompt-text");
  if (promptText) promptText.textContent = dict.promptText;
}

function openResultZoom() {
  const img = document.getElementById("res-room-img");
  const zoomDlg = document.getElementById("res-zoom");
  const zimg = document.getElementById("res-zimg");
  if (!img || !zoomDlg || !zimg || img.style.display === "none") return;
  zimg.src = img.src;
  zimg.alt = img.alt || "";
  if (typeof zoomDlg.showModal === "function") {
    zoomDlg.showModal();
  }
}

function exportResultsPdf() {
  const pd = document.getElementById("res-pd");
  const wasOpen = pd ? pd.open : false;
  if (pd) pd.open = true;
  window.print();
  if (pd) pd.open = wasOpen;
}

function handleResultsRegenerate() {
  if (window._lastDesignPayload) {
    regenerateDesign();
  } else {
    const dict = RES_SHOWCASE_T[currentLang] || RES_SHOWCASE_T.en;
    showToast(dict.showcaseRegenToast);
  }
}

function renderSuggestedImage(result) {
  const img = document.getElementById("res-room-img");
  const placeholder = document.getElementById("res-img-placeholder");
  const note = document.getElementById("res-placeholder-note");
  const titleEl = document.getElementById("res-placeholder-title");
  const dlBtn = document.getElementById("btn-download-img");
  const zoomBtn = document.getElementById("res-btn-zoom");
  const regenBtn = document.getElementById("btn-regenerate-img");
  if (regenBtn) regenBtn.hidden = !window._lastDesignPayload;

  if ((result.image_base64 || result.image_url) && img) {
    img.onerror = () => {
      console.error("Generated image data or URL failed to load.");
      img.style.display = "none";
      if (placeholder) placeholder.hidden = false;
      if (dlBtn) dlBtn.hidden = true;
      if (zoomBtn) zoomBtn.hidden = true;
      if (note) {
        note.textContent =
          currentLang === "ar"
            ? "تم توليد الصورة لكن تعذر عرضها. يرجى المحاولة مرة أخرى."
            : "An image was generated, but it could not be displayed. Please try again.";
      }
    };
    img.onload = () => {
      img.style.display = "block";
      if (placeholder) placeholder.hidden = true;
      if (dlBtn) dlBtn.hidden = false;
      if (zoomBtn) zoomBtn.hidden = false;
    };

    img.src = result.image_base64
      ? `data:${result.image_mime_type || "image/jpeg"};base64,${result.image_base64}`
      : result.image_url;

    img.style.display = "block";
    if (placeholder) placeholder.hidden = true;
    if (dlBtn) dlBtn.hidden = false;
    if (zoomBtn) zoomBtn.hidden = false;
    return;
  }

  if (dlBtn) dlBtn.hidden = true;
  if (zoomBtn) zoomBtn.hidden = true;

  // Never hide an API generation failure or missing image behind a fake static example image.
  if (img) img.style.display = "none";
  if (placeholder) placeholder.hidden = false;
  if (titleEl) {
    titleEl.textContent =
      currentLang === "ar"
        ? "تعذر عرض الصورة المولّدة"
        : "Generated Image Unavailable";
  }
  if (note) {
    const isTimeoutErr =
      result &&
      (result.error_type === "OPENROUTER_TIMEOUT" ||
        result.error_type === "OPENROUTER_DOWNLOAD_TIMEOUT");
    note.textContent = isTimeoutErr
      ? currentLang === "ar"
        ? "تأخر توليد الصورة وانتهت مهلة الانتظار."
        : "Image generation took too long and timed out."
      : (result && result.image_generation_error) ||
        (currentLang === "ar"
          ? "تعذر توليد الصورة حاليًا. يمكنك إعادة المحاولة."
          : "Image generation failed. You can still retry or use the prompt below.");
  }
}

function downloadGeneratedImage() {
  const img = document.getElementById("res-room-img");
  if (!img || !img.src || img.style.display === "none") return;
  const a = document.createElement("a");
  a.href = img.src;
  a.download = "roeya-design.jpg";
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
}

async function regenerateDesign() {
  if (!window._lastDesignPayload || window._roeyaGenerating) return;
  const btn = document.getElementById("btn-regenerate-img");
  const busy = document.getElementById("res-busy");
  window._roeyaGenerating = true;
  if (btn) btn.disabled = true;
  if (busy) busy.classList.add("on");

  const controller = new AbortController();
  const regenTimeoutId = setTimeout(() => controller.abort(), 240_000);

  try {
    const useImageOnly = Boolean(window._lastDesignConcept);
    const endpoint = useImageOnly ? "/api/regenerate-image" : "/api/generate-design";
    const bodyPayload = useImageOnly
      ? { concept: window._lastDesignConcept, user_data: window._lastDesignPayload }
      : window._lastDesignPayload;

    const res = await fetch(`${API_BASE}${endpoint}`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(bodyPayload),
      signal: controller.signal,
    });
    const result = await res.json().catch(() => ({}));
    if (useImageOnly && res.ok) {
      renderSuggestedImage(result);
    } else if (!useImageOnly && res.ok && (result.design_brief || result.concept_summary)) {
      renderDesignResult(result);
    } else {
      renderSuggestedImage({
        image_generation_status: "failed",
        error_type: result.error_type || "OPENROUTER_TRANSIENT",
        image_generation_error:
          result.image_generation_error ||
          result.error ||
          (currentLang === "ar"
            ? "تعذر إعادة توليد الصورة."
            : "Could not regenerate image."),
      });
    }
    const isTimeoutErr =
      result.error_type === "OPENROUTER_TIMEOUT" ||
      result.error_type === "OPENROUTER_DOWNLOAD_TIMEOUT";
    showToast(
      result.image_generation_status === "success"
        ? currentLang === "ar"
          ? "✦ تم إعادة توليد الصورة بنجاح!"
          : "✦ Image regenerated!"
        : isTimeoutErr
          ? currentLang === "ar"
            ? "تأخر توليد الصورة وانتهت مهلة الانتظار."
            : "Image generation took too long and timed out."
          : result.image_generation_error ||
              (currentLang === "ar"
                ? "تعذر إعادة توليد الصورة."
                : "Could not regenerate image."),
    );
  } catch (err) {
    const isAbort = err && err.name === "AbortError";
    const msg = isAbort
      ? currentLang === "ar"
        ? "تأخر توليد الصورة وانتهت مهلة الانتظار."
        : "Image generation took too long and timed out."
      : currentLang === "ar"
        ? "تعذر الاتصال بالخادم."
        : "Network error while regenerating.";
    renderSuggestedImage({
      image_generation_status: "failed",
      error_type: isAbort ? "OPENROUTER_TIMEOUT" : "OPENROUTER_TRANSIENT",
      image_generation_error: msg,
    });
    showToast(msg);
  } finally {
    clearTimeout(regenTimeoutId);
    window._roeyaGenerating = false;
    if (btn) btn.disabled = false;
    if (busy) busy.classList.remove("on");
  }
}

function renderUnavailableState(message) {
  window._roeyaHasLiveResult = true;
  const friendlyMessage =
    message ||
    (currentLang === "ar"
      ? "الخدمة غير متاحة مؤقتًا. يرجى المحاولة مرة أخرى بعد قليل."
      : "Gemini is temporarily unavailable. Please try again in a few minutes.");
  showSection("results");
  applyResultsChromeLanguage();
  renderSuggestedImage({
    image_generation_status: "failed",
    image_generation_error: friendlyMessage,
  });

  updateText(
    "#res-title-h1",
    currentLang === "ar" ? "تعذر إنشاء التصميم" : "Design concept unavailable",
  );
  updateText("#res-title-sub", friendlyMessage);
  updateText("#res-type", currentLang === "ar" ? "غير متاح" : "Not available");
  updateText("#res-style", currentLang === "ar" ? "غير متاح" : "Not available");
  updateText("#res-mood", currentLang === "ar" ? "غير متاح" : "Not available");
  updateText("#res-quote", friendlyMessage);

  const moreEl = document.getElementById("res-concept-more");
  if (moreEl) moreEl.hidden = true;
  const noteEl = document.getElementById("res-note");
  if (noteEl) noteEl.hidden = true;
  const layoutRow = document.getElementById("res-row-layout");
  if (layoutRow) layoutRow.hidden = true;

  renderPalette([]);
  renderTrioList("res-mats", [], "material");
  renderTrioList("res-furn", [], "furniture");
  renderTrioList("res-lights", [], "lighting");

  const promptText = document.getElementById("prompt-text");
  if (promptText) promptText.textContent = friendlyMessage;
  showToast(friendlyMessage);
}

function renderDesignResult(result) {
  window._roeyaHasLiveResult = true;
  window._lastDesignConcept = result;
  applyResultsChromeLanguage();

  const materials = Array.isArray(result.materials) ? result.materials : [];
  const furniture = Array.isArray(result.furniture_suggestions)
    ? result.furniture_suggestions
    : [];
  const lighting = Array.isArray(result.lighting_suggestions)
    ? result.lighting_suggestions
    : [];
  const layout = Array.isArray(result.layout_suggestions)
    ? result.layout_suggestions
    : [];

  const spaceLabel = textOrFallback(result.space_type);
  const typeLabel = textOrFallback(result.project_type);
  updateText("#res-title-h1", spaceLabel !== "Not specified" ? spaceLabel : typeLabel);
  updateText(
    "#res-title-sub",
    currentLang === "ar"
      ? "مفهوم التصميم جاهز للعرض على العميل"
      : "Your design concept is ready to present",
  );
  updateText("#res-type", `${typeLabel} — ${spaceLabel}`);
  updateText("#res-style", textOrFallback(result.style_direction));
  updateText("#res-mood", textOrFallback(result.mood));

  const layoutRow = document.getElementById("res-row-layout");
  const layoutVal = document.getElementById("res-layout");
  if (layoutRow && layoutVal) {
    if (layout.length) {
      layoutVal.textContent = layout.slice(0, 2).join(" • ");
      layoutRow.hidden = false;
    } else {
      layoutRow.hidden = true;
    }
  }

  const quoteEl = document.getElementById("res-quote");
  const moreEl = document.getElementById("res-concept-more");
  const noteEl = document.getElementById("res-note");
  const mainConcept = textOrFallback(result.concept_summary || result.design_brief);
  const extraBrief =
    result.design_brief && result.concept_summary && result.design_brief !== result.concept_summary
      ? result.design_brief
      : "";

  if (quoteEl) quoteEl.textContent = mainConcept;
  if (moreEl) {
    moreEl.textContent = extraBrief;
    moreEl.hidden = !extraBrief;
  }
  if (noteEl) {
    const userNote =
      window._lastDesignPayload && window._lastDesignPayload.notes
        ? String(window._lastDesignPayload.notes).trim()
        : "";
    if (userNote) {
      noteEl.innerHTML = `<strong>${currentLang === "ar" ? "ملاحظات العميل: " : "Client notes: "}</strong>${userNote.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]))}`;
      noteEl.hidden = false;
    } else {
      noteEl.hidden = true;
    }
  }

  renderPalette(result.color_palette);

  const paletteColors = Array.isArray(result.color_palette)
    ? result.color_palette.map((c) => safeHex(c && c.hex, "#9a6b43"))
    : undefined;
  renderTrioList("res-mats", materials, "material", paletteColors);
  renderTrioList("res-furn", furniture, "furniture");
  renderTrioList("res-lights", lighting, "lighting");

  const promptText = document.getElementById("prompt-text");
  if (promptText) {
    promptText.textContent = textOrFallback(result.image_generation_prompt);
  }

  renderSuggestedImage(result);
}

function showResultError(message) {
  window._roeyaHasLiveResult = true;
  showSection("results");
  applyResultsChromeLanguage();
  const promptText = document.getElementById("prompt-text");
  if (promptText) promptText.textContent = message;
  updateText("#res-quote", message);
  renderSuggestedImage({
    image_generation_status: "failed",
    image_generation_error: message,
  });
  showToast(message);
}

