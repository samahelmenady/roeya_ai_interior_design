/* ===================================================
   ROEYA — Furniture Price Estimator & Recommendations
   =================================================== */
(() => {
  const ICONS = {
    sofas_armchairs: '<path d="M4 11V7a2 2 0 0 1 2-2h12a2 2 0 0 1 2 2v4"/><path d="M2 11h20v5a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2v-5z"/><path d="M6 18v2m12-2v2"/>',
    beds_mattresses: '<path d="M2 18v-8a2 2 0 0 1 2-2h16a2 2 0 0 1 2 2v8"/><path d="M2 14h20"/><path d="M6 10V7h4v3m4 0V7h4v3"/>',
    tables_chairs: '<path d="M4 9h16M6 9v10M18 9v10M9 13h6"/>',
    storage_organization: '<rect x="4" y="3" width="16" height="18" rx="1"/><path d="M4 9h16M4 15h16M12 3v18"/>',
    office_furniture: '<path d="M3 10h18M5 10v9M19 10v9M9 6h6v4H9z"/>',
    kitchen_furniture: '<rect x="3" y="4" width="18" height="16" rx="1"/><path d="M3 11h18M9 11v9M15 11v9"/>',
    bathroom_furniture: '<rect x="5" y="3" width="14" height="18" rx="1"/><path d="M5 12h14M10 7h4"/>',
    outdoor_furniture: '<path d="M12 3L3 10h18L12 3z"/><path d="M12 10v11M7 21h10"/>',
    kids_furniture: '<circle cx="12" cy="8" r="4"/><path d="M5 20a7 7 0 0 1 14 0"/>',
    lighting: '<path d="M9 18h6M10 21h4M8 14a5 5 0 1 1 8 0c-1 1-1.5 2-1.5 4h-5c0-2-.5-3-1.5-4z"/>',
    rugs_textiles: '<rect x="4" y="6" width="16" height="12" rx="1"/><path d="M8 6v12M16 6v12M2 9h2m16 0h2M2 15h2m16 0h2"/>',
    home_decor: '<path d="M9 3h6l1 4-2 3v9a2 2 0 0 1-2 2h0a2 2 0 0 1-2-2v-9L8 7l1-4z"/>',
  };

  const CAT_AR = {
    sofas_armchairs: "الكنب والكراسي",
    beds_mattresses: "الأسرّة والمراتب",
    tables_chairs: "الطاولات والكراسي",
    storage_organization: "وحدات التخزين والتنظيم",
    office_furniture: "أثاث المكاتب",
    kitchen_furniture: "أثاث المطابخ",
    bathroom_furniture: "أثاث الحمامات",
    outdoor_furniture: "الأثاث الخارجي",
    kids_furniture: "أثاث الأطفال",
    lighting: "الإضاءة",
    rugs_textiles: "السجاد والمفروشات",
    home_decor: "ديكور المنزل",
  };

  const I18N = {
    en: {
      tag: "✦ ML-POWERED ESTIMATE",
      title: "Furniture Price Estimator",
      sub: "Pick a category, refine the specifications, and get an estimated price in Egyptian pounds alongside real IKEA catalog matches.",
      lbl_search: "Search Types (Arabic / English)",
      ph_search: "Search subcategory or furniture type...",
      lbl_sub: "Subcategory",
      lbl_ftype: "Furniture Type",
      lbl_range: "Product Series (Optional)",
      lbl_mat: "Material",
      lbl_uph: "Upholstery",
      lbl_col: "Color",
      lbl_cfg: "Configuration",
      lbl_bed: "Bed Size",
      lbl_firm: "Mattress Firmness",
      lbl_seats: "Number of Seats",
      lbl_drawers: "Drawers",
      lbl_storage: "Storage",
      lbl_dims: "Dimensions (W × D × H in inches, Optional)",
      dim_w: "W",
      dim_d: "D",
      dim_h: "H",
      lbl_qty: "Quantity",
      more_options: "More Options (Optional)",
      btn_est: "Estimate Price",
      btn_estimating: "Estimating...",
      est_label: "Estimated Price (ML Model — IKEA US Catalog converted to EGP, not guaranteed retail price)",
      price_note: "Estimated from IKEA US 2025 catalog prices converted to EGP (1 USD = 54.50 EGP).",
      btn_add_est: "+ Add Estimated Item to Planner",
      rec_heading: "Suggested Real Products (Actual Catalog Prices)",
      planner_title: "Furniture Planner",
      planner_empty: "No items added yet.",
      tot_est: "Estimated Items Total",
      tot_act: "Selected Catalog Products Total",
      btn_reset: "Reset",
      items_word: "items",
      specs_suffix: "Specifications",
      ph_sub: "All Subcategories",
      ph_ftype: "Any Furniture Type",
      ph_range: "Any Series",
      ph_mat: "Any Material",
      ph_uph: "Any Upholstery",
      ph_col: "Any Color",
      ph_cfg: "Standard",
      ph_bed: "Any Bed Size",
      ph_firm: "Any Firmness",
      ph_seats: "Any Seats",
      ph_drawers: "Any Drawers",
      ph_any: "Any",
      with_storage: "With Storage",
      rec_exact: "Matching products from IKEA US 2025 catalog:",
      rec_fallback: "No exact match for all filters — showing closest alternatives in this category:",
      rec_empty: "No catalog recommendations found.",
      btn_load_more: "Load More",
      btn_view_all: "View All Results",
      back_to_est: "← Back to Estimator",
      lbl_sort: "Sort by",
      sort_match: "Best Match",
      sort_price_asc: "Price: Low to High",
      sort_price_desc: "Price: High to Low",
      sort_closest: "Closest to Estimate",
      clear_all: "Clear All",
      results_word: "Results",
      add_prod: "+ Add to Planner",
      view_prod: "View ↗",
      badge_actual: "Catalog Product",
      badge_est: "ML Estimate",
      each: "each",
      remove: "Remove",
      egp: "EGP",
      loading_cats: "Loading categories...",
      err_cats: "Could not load furniture categories. Make sure the backend is running.",
      err_filters: "Failed to load category filters.",
      err_predict: "Could not estimate price. Please check your inputs.",
      err_recommend: "Could not load product recommendations.",
    },
    ar: {
      tag: "✦ تقدير بالذكاء الاصطناعي",
      title: "مقدّر أسعار الأثاث والترشيحات",
      sub: "اختر التصنيف وحدد المواصفات المتاحة للحصول على السعر التقديري بالجنيه المصري مع أقرب منتجات إيكيا الحقيقية.",
      lbl_search: "ابحث في التصنيفات (عربي / إنجليزي)",
      ph_search: "ابحث عن التصنيف الفرعي أو نوع القطعة...",
      lbl_sub: "التصنيف الفرعي",
      lbl_ftype: "نوع القطعة",
      lbl_range: "السلسلة / الموديل (اختياري)",
      lbl_mat: "الخامة الأساسية",
      lbl_uph: "التنجيد",
      lbl_col: "اللون",
      lbl_cfg: "التكوين / الشكل",
      lbl_bed: "مقاس السرير",
      lbl_firm: "صلابة المرتبة",
      lbl_seats: "عدد المقاعد",
      lbl_drawers: "عدد الأدراج",
      lbl_storage: "مساحة تخزين",
      lbl_dims: "الأبعاد (عرض × عمق × ارتفاع بالبوصة - اختياري)",
      dim_w: "عرض",
      dim_d: "عمق",
      dim_h: "ارتفاع",
      lbl_qty: "الكمية",
      more_options: "خيارات إضافية (اختياري)",
      btn_est: "احسب السعر التقديري",
      btn_estimating: "جارٍ الحساب...",
      est_label: "السعر التقديري (نموذج ML — مبني على كتالوج إيكيا الأمريكي محولًا للجنيه المصري وليس سعر بيع مؤكد)",
      price_note: "تقدير مبني على أسعار كتالوج إيكيا الأمريكي 2025 محولة للجنيه المصري (1 دولار = 54.50 ج.م).",
      btn_add_est: "+ أضف القطعة التقديرية للقائمة",
      rec_heading: "منتجات حقيقية مقترحة (الأسعار الفعلية)",
      planner_title: "مخطط قطع الأثاث",
      planner_empty: "لم يتم إضافة أي قطع بعد.",
      tot_est: "إجمالي القطع التقديرية",
      tot_act: "إجمالي المنتجات المختارة فعليًا",
      btn_reset: "إعادة تعيين",
      items_word: "منتج",
      specs_suffix: "المواصفات",
      ph_sub: "كل التصنيفات الفرعية",
      ph_ftype: "كل أنواع القطع",
      ph_range: "أي سلسلة / موديل",
      ph_mat: "أي خامة",
      ph_uph: "أي تنجيد",
      ph_col: "أي لون",
      ph_cfg: "قياسي",
      ph_bed: "أي مقاس سرير",
      ph_firm: "أي صلابة",
      ph_seats: "أي عدد مقاعد",
      ph_drawers: "أي عدد أدراج",
      ph_any: "الكل",
      with_storage: "يتضمن مساحة تخزين",
      rec_exact: "منتجات مطابقة من كتالوج إيكيا US 2025:",
      rec_fallback: "لا يوجد تطابق كامل لكل الفلاتر — عرض أقرب البدائل المتاحة:",
      rec_empty: "لا توجد ترشيحات مطابقة في الكتالوج.",
      btn_load_more: "عرض المزيد",
      btn_view_all: "عرض كل النتائج",
      back_to_est: "← العودة إلى التقدير",
      lbl_sort: "ترتيب حسب",
      sort_match: "الأقرب للمواصفات",
      sort_price_asc: "السعر: من الأقل للأعلى",
      sort_price_desc: "السعر: من الأعلى للأقل",
      sort_closest: "الأقرب للسعر التقديري",
      clear_all: "مسح الكل",
      results_word: "نتيجة",
      add_prod: "+ أضف إلى المخطط",
      view_prod: "عرض ↗",
      badge_actual: "منتج فعلي",
      badge_est: "تقدير ذكي",
      each: "للقطعة",
      remove: "حذف",
      egp: "ج.م",
      loading_cats: "جارٍ تحميل التصنيفات...",
      err_cats: "تعذر تحميل تصنيفات الأثاث. تأكد من تشغيل الـ Backend.",
      err_filters: "تعذر تحميل فلاتر التصنيف المختار.",
      err_predict: "تعذر حساب السعر التقديري. يرجى مراجعة المدخلات.",
      err_recommend: "تعذر تحميل المنتجات المقترحة.",
    },
  };

  const state = {
    categories: [],
    category: null,
    categoryName: "",
    lastFilters: null,
    lastEstimate: null,
    lastRecommendations: [],
    totalMatches: 0,
    hasMore: false,
    lastFallbackUsed: false,
    allResults: [],
    allPage: 1,
    allPageSize: 12,
    allTotal: 0,
    sortBy: "match",
    items: [],
    labelCache: {},
    searchQuery: "",
  };

  const $ = (id) => document.getElementById(id);
  const getLang = () => (document.body.classList.contains("rtl") ? "ar" : "en");
  const t = (k) => I18N[getLang()][k] || I18N.en[k] || k;
  const catLabel = (id, fallback) => {
    if (getLang() !== "ar") return fallback || id;
    const found = state.categories.find((c) => c.id === id);
    return (found && found.name_ar) || CAT_AR[id] || fallback || id;
  };
  const fmtEGP = (n) => `${Math.round(Number(n || 0)).toLocaleString()} ${t("egp")}`;

  function cacheFilterLabels(labelsAr) {
    if (!labelsAr || typeof labelsAr !== "object") return;
    Object.values(labelsAr).forEach((group) => {
      if (group && typeof group === "object") {
        Object.entries(group).forEach(([k, v]) => {
          if (k && v) state.labelCache[k] = v;
        });
      }
    });
  }

  function optLabel(val, fieldKey = null) {
    if (val === null || val === undefined) return "";
    const s = String(val);
    if (!s || getLang() !== "ar") return s;
    const labels = state.lastFilters && state.lastFilters.labels_ar;
    if (labels && fieldKey && labels[fieldKey] && labels[fieldKey][s]) {
      return labels[fieldKey][s];
    }
    if (labels) {
      for (const grp of Object.values(labels)) {
        if (grp && typeof grp === "object" && grp[s]) return grp[s];
      }
    }
    return state.labelCache[s] || s;
  }

  function renderCategories() {
    const grid = $("fe-cats");
    if (!grid || !state.categories.length) return;
    grid.innerHTML = state.categories.map((c) => {
      const catImg = `assets/ROEYA_Furniture_Categories/${c.id}.png`;
      const thumb = `<img src="${catImg}" alt="${catLabel(c.id, c.name)}" loading="lazy" onerror="this.style.display='none';this.nextElementSibling.style.display='block';"><svg viewBox="0 0 24 24" style="display:none;">${ICONS[c.id] || ""}</svg>`;
      return `
      <button type="button" class="fe-cat ${state.category === c.id ? "on" : ""}" data-id="${c.id}" data-name="${c.name}">
        <div class="fe-cat-circle">${thumb}</div>
        <span class="fe-cat-name">${catLabel(c.id, c.name)}</span>
      </button>`;
    }).join("");

    grid.querySelectorAll(".fe-cat").forEach((btn) => {
      btn.addEventListener("click", () => selectCategory(btn.dataset.id, btn.dataset.name, btn));
    });
  }

  function renderProductCards(list, targetEl, sourceKey) {
    if (!targetEl) return;
    const isAr = getLang() === "ar";
    targetEl.innerHTML = list.map((r, idx) => {
      const catText = isAr ? (r.category_ar || optLabel(r.category, "subcategories")) : r.category;
      const specText = isAr
        ? (r.specifications_ar || `${r.material_ar || optLabel(r.material, "materials")} • ${r.dimensions}`)
        : (r.specifications || `${r.material} • ${r.dimensions}`);
      return `
      <div class="fe-prod">
        <a href="${r.product_url}" target="_blank" rel="noopener noreferrer" class="fe-prod-img-wrap">
          <img src="${r.image_url}" alt="${r.name}" loading="lazy" onerror="this.classList.add('fe-img-missing')">
        </a>
        <div class="fe-prod-body">
          <a href="${r.product_url}" target="_blank" rel="noopener noreferrer" class="fe-prod-name">${r.name}</a>
          <div class="fe-prod-meta">${catText ? catText + " · " : ""}${specText}</div>
          <div class="fe-prod-price-row">
            <span class="fe-prod-price">${fmtEGP(r.price_egp)}</span>
            <a href="${r.product_url}" target="_blank" rel="noopener noreferrer" class="fe-prod-link">${t("view_prod")}</a>
          </div>
          <button type="button" class="fe-btn fe-btn-ghost fe-prod-add-btn" data-source="${sourceKey}" data-add-rec="${idx}">${t("add_prod")}</button>
        </div>
      </div>`;
    }).join("") || `<p class="fe-hint">${t("rec_empty")}</p>`;
  }

  function updateRecommendationActions() {
    const actionsEl = $("fe-rec-actions");
    const loadMoreBtn = $("fe-load-more");
    const countLabel = $("fe-total-count-label");
    if (!actionsEl || !loadMoreBtn) return;

    const shown = state.lastRecommendations.length;
    const total = state.totalMatches || shown;
    loadMoreBtn.hidden = !state.hasMore;
    loadMoreBtn.textContent = t("btn_load_more");

    if (countLabel) {
      if (total > 0) {
        countLabel.textContent = getLang() === "ar"
          ? `عرض ${shown.toLocaleString()} من أصل ${total.toLocaleString()} منتج`
          : `Showing ${shown.toLocaleString()} of ${total.toLocaleString()} products`;
        countLabel.hidden = false;
      } else {
        countLabel.hidden = true;
      }
    }
    actionsEl.hidden = total === 0;
  }

  function renderRecommendations() {
    const prodsEl = $("fe-prods");
    if (!prodsEl) return;
    $("fe-rec-note").textContent = state.lastFallbackUsed ? t("rec_fallback") : t("rec_exact");
    renderProductCards(state.lastRecommendations, prodsEl, "workspace");
    updateRecommendationActions();
  }

  function applyFeLanguage() {
    document.querySelectorAll("[data-fe-i18n]").forEach((el) => {
      const k = el.getAttribute("data-fe-i18n");
      el.textContent = t(k);
    });
    const searchEl = $("fe-search");
    if (searchEl) searchEl.placeholder = t("ph_search");
    if ($("fe-w")) $("fe-w").placeholder = t("dim_w");
    if ($("fe-d")) $("fe-d").placeholder = t("dim_d");
    if ($("fe-h")) $("fe-h").placeholder = t("dim_h");

    const stOpts = $("fe-storage");
    if (stOpts && stOpts.options.length >= 2) {
      stOpts.options[0].textContent = t("ph_any");
      stOpts.options[1].textContent = t("with_storage");
    }
    renderCategories();
    if (state.category) {
      $("fe-spec-title").textContent = `${catLabel(state.category, state.categoryName)} — ${t("specs_suffix")}`;
      if (state.lastFilters) applyFiltersToDom(state.lastFilters, $("fe-sub").value);
    }
    if (state.lastEstimate) {
      $("fe-pr").textContent = fmtEGP(state.lastEstimate.unitPrice);
      $("fe-rng").textContent = t("price_note");
      renderRecommendations();
    }
    if (!$("fe-view-results").hidden) {
      renderAllResultsHeader();
      renderActiveChips();
      renderProductCards(state.allResults, $("fe-all-prods"), "all");
      renderPagination();
    }
    renderItemsList();
  }

  function showError(msg) {
    const el = $("fe-error");
    if (!el) return;
    el.textContent = msg || "";
    el.hidden = !msg;
  }

  function filterBySearch(options, fieldKey) {
    const q = (state.searchQuery || "").trim().toLowerCase();
    if (!q || !options) return options || [];
    return options.filter((v) => {
      const orig = String(v).toLowerCase();
      const ar = (optLabel(v, fieldKey) || "").toLowerCase();
      return orig.includes(q) || ar.includes(q);
    });
  }

  function fillSelect(sel, options, placeholder, keepValue = false, fieldKey = null) {
    const prev = keepValue ? sel.value : "";
    const list = options || [];
    sel.innerHTML = `<option value="">${placeholder}</option>` +
      list.map((v) => `<option value="${String(v).replace(/"/g, "&quot;")}">${optLabel(v, fieldKey)}</option>`).join("");
    if (prev && list.map(String).includes(prev)) {
      sel.value = prev;
    }
    sel.disabled = !list.length;
  }

  function toggleWrap(wrapId, show, selectEl, options, placeholder, fieldKey = null) {
    const wrap = $(wrapId);
    if (!wrap) return;
    if (show && options && options.length) {
      wrap.hidden = false;
      if (selectEl) fillSelect(selectEl, options, placeholder, true, fieldKey);
    } else {
      wrap.hidden = true;
      if (selectEl) selectEl.value = "";
    }
  }

  function applyFiltersToDom(data, subcategory) {
    const rel = new Set(data.relevant_fields || []);
    const subOpts = filterBySearch(data.subcategories, "subcategories");
    const ftypeOpts = filterBySearch(data.furniture_types, "furniture_types");

    fillSelect($("fe-sub"), subOpts, t("ph_sub"), true, "subcategories");
    toggleWrap("fe-ftype-wrap", rel.has("furniture_type"), $("fe-ftype"), ftypeOpts, t("ph_ftype"), "furniture_types");
    fillSelect($("fe-mat"), data.materials, t("ph_mat"), true, "materials");
    fillSelect($("fe-col"), data.colors, t("ph_col"), true, "colors");
    toggleWrap("fe-uph-wrap", rel.has("upholstery_material"), $("fe-uph"), data.upholstery_materials, t("ph_uph"), "upholstery_materials");
    toggleWrap("fe-bed-wrap", rel.has("bed_size"), $("fe-bed"), data.bed_sizes, t("ph_bed"), "bed_sizes");
    toggleWrap("fe-seats-wrap", rel.has("n_seats"), $("fe-seats"), data.n_seats_options, t("ph_seats"));

    // Advanced optional fields
    fillSelect($("fe-range"), data.product_ranges, t("ph_range"), true);
    toggleWrap("fe-cfg-wrap", rel.has("configuration"), $("fe-cfg"), data.configurations, t("ph_cfg"), "configurations");
    toggleWrap("fe-firm-wrap", data.mattress_firmnesses && data.mattress_firmnesses.length > 0, $("fe-firm"), data.mattress_firmnesses, t("ph_firm"), "mattress_firmnesses");
    toggleWrap("fe-drawers-wrap", rel.has("n_drawers"), $("fe-drawers"), data.n_drawers_options, t("ph_drawers"));

    const storageWrap = $("fe-storage-wrap");
    if (storageWrap) {
      storageWrap.hidden = !(rel.has("has_storage") && data.has_storage_available);
      if (storageWrap.hidden) $("fe-storage").value = "";
    }
  }

  async function loadCategories() {
    const status = $("fe-cats-status");
    const grid = $("fe-cats");
    if (!grid) return;
    status.textContent = t("loading_cats");
    status.hidden = false;
    try {
      const res = await fetch("/furniture/categories");
      if (!res.ok) throw new Error("Failed to fetch categories");
      const data = await res.json();
      state.categories = data.categories || [];
      status.hidden = true;
      renderCategories();
    } catch (err) {
      status.textContent = t("err_cats");
    }
  }

  async function selectCategory(catId, catName, btnEl) {
    state.category = catId;
    state.categoryName = catName;
    state.searchQuery = "";
    if ($("fe-search")) $("fe-search").value = "";
    $("fe-cats").querySelectorAll(".fe-cat").forEach((b) => b.classList.remove("on"));
    btnEl.classList.add("on");
    $("fe-spec").hidden = false;
    $("fe-spec-title").textContent = `${catLabel(catId, catName)} — ${t("specs_suffix")}`;
    $("fe-res").hidden = true;
    $("fe-sub").value = "";
    $("fe-ftype").value = "";
    showError("");
    await loadFilters(catId, "", "");
  }

  async function loadFilters(catId, subcategory, furnitureType) {
    $("fe-est").disabled = true;
    try {
      const qs = new URLSearchParams({ category: catId });
      if (subcategory) qs.set("subcategory", subcategory);
      if (furnitureType) qs.set("furniture_type", furnitureType);
      const res = await fetch(`/furniture/filters?${qs.toString()}`);
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || t("err_filters"));
      state.lastFilters = data;
      cacheFilterLabels(data.labels_ar);
      applyFiltersToDom(data, subcategory);
      $("fe-est").disabled = false;
    } catch (err) {
      showError(err.message || t("err_filters"));
    }
  }

  function buildPayload() {
    const p = {
      category: state.category,
      subcategory: $("fe-sub").value || null,
      furniture_type: !$("fe-ftype-wrap").hidden ? ($("fe-ftype").value || null) : null,
      product_range: $("fe-range").value || null,
      material: $("fe-mat").value || null,
      upholstery_material: !$("fe-uph-wrap").hidden ? ($("fe-uph").value || null) : null,
      color: $("fe-col").value || null,
      configuration: !$("fe-cfg-wrap").hidden ? ($("fe-cfg").value || null) : null,
      bed_size: !$("fe-bed-wrap").hidden ? ($("fe-bed").value || "none") : "none",
      mattress_firmness: !$("fe-firm-wrap").hidden ? ($("fe-firm").value || "none") : "none",
      has_storage: !$("fe-storage-wrap").hidden && $("fe-storage").value === "1",
    };
    if (!$("fe-seats-wrap").hidden && $("fe-seats").value) p.n_seats = Number($("fe-seats").value);
    if (!$("fe-drawers-wrap").hidden && $("fe-drawers").value) p.n_drawers = Number($("fe-drawers").value);
    if ($("fe-w").value) p.width = Number($("fe-w").value);
    if ($("fe-d").value) p.depth = Number($("fe-d").value);
    if ($("fe-h").value) p.height = Number($("fe-h").value);
    return p;
  }

  async function estimateAndRecommend() {
    if (!state.category) return;
    showError("");
    const btn = $("fe-est");
    btn.disabled = true;
    btn.textContent = t("btn_estimating");

    try {
      const payload = buildPayload();
      const predRes = await fetch("/furniture/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const predData = await predRes.json();
      if (!predRes.ok) throw new Error(predData.error || "Prediction error");

      const recRes = await fetch("/furniture/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...payload,
          predicted_price_egp: predData.predicted_price_egp,
          limit: 6,
          offset: 0,
          sort_by: "match",
        }),
      });
      const recData = await recRes.json();
      if (!recRes.ok) throw new Error(recData.error || "Recommendation error");

      state.lastEstimate = {
        kind: "estimated",
        categoryId: state.category,
        categoryName: state.categoryName,
        subRaw: payload.furniture_type || payload.subcategory || "",
        matRaw: payload.material || "",
        colRaw: payload.color || "",
        unitPrice: predData.predicted_price_egp,
        imageUrl: (state.categories.find((c) => c.id === state.category) || {}).image_url || "",
      };
      state.lastRecommendations = recData.recommendations || [];
      state.totalMatches = recData.total_matches ?? state.lastRecommendations.length;
      state.hasMore = !!recData.has_more;
      state.lastFallbackUsed = !!recData.fallback_used;

      $("fe-pr").textContent = fmtEGP(predData.predicted_price_egp);
      $("fe-rng").textContent = t("price_note");
      renderRecommendations();

      $("fe-res").hidden = false;
    } catch (err) {
      showError(err.message);
    } finally {
      btn.disabled = false;
      btn.textContent = t("btn_est");
    }
  }

  async function loadMoreRecommendations() {
    if (!state.category || !state.lastEstimate) return;
    const btn = $("fe-load-more");
    if (btn) btn.disabled = true;
    try {
      const payload = buildPayload();
      const res = await fetch("/furniture/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...payload,
          predicted_price_egp: state.lastEstimate.unitPrice,
          limit: 6,
          offset: state.lastRecommendations.length,
          sort_by: "match",
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || t("err_recommend"));
      const existingIds = new Set(state.lastRecommendations.map((x) => x.product_id));
      const nextItems = (data.recommendations || []).filter((x) => !existingIds.has(x.product_id));
      state.lastRecommendations = state.lastRecommendations.concat(nextItems);
      state.totalMatches = data.total_matches ?? state.lastRecommendations.length;
      state.hasMore = !!data.has_more;
      renderRecommendations();
    } catch (err) {
      showError(err.message);
    } finally {
      if (btn) btn.disabled = false;
    }
  }

  function renderAllResultsHeader() {
    const titleEl = $("fe-all-title");
    if (!titleEl) return;
    const total = state.allTotal || state.totalMatches || 0;
    titleEl.textContent = `${total} ${t("results_word")} · ${catLabel(state.category, state.categoryName)}`;
  }

  function renderActiveChips() {
    const row = $("fe-active-chips");
    if (!row) return;
    const chips = [];
    const addChip = (elId, fieldKey, label) => {
      const el = $(elId);
      if (el && el.value && el.value !== "none") {
        chips.push({ elId, text: optLabel(el.value, fieldKey) || label || el.value });
      }
    };
    addChip("fe-sub", "subcategories");
    if (!$("fe-ftype-wrap").hidden) addChip("fe-ftype", "furniture_types");
    addChip("fe-mat", "materials");
    addChip("fe-col", "colors");
    if (!$("fe-bed-wrap").hidden) addChip("fe-bed", "bed_sizes");
    if (!$("fe-uph-wrap").hidden) addChip("fe-uph", "upholstery_materials");

    if (!chips.length) {
      row.innerHTML = "";
      return;
    }
    row.innerHTML = chips.map((ch) =>
      `<button type="button" class="fe-filter-chip" data-clear-id="${ch.elId}">${ch.text} ×</button>`
    ).join("") + `<button type="button" class="fe-clear-chips" id="fe-clear-all-chips">${t("clear_all")}</button>`;
  }

  function renderPagination() {
    const pag = $("fe-pagination");
    if (!pag) return;
    const totalPages = Math.max(1, Math.ceil((state.allTotal || 0) / state.allPageSize));
    if (totalPages <= 1) {
      pag.innerHTML = "";
      return;
    }
    const btns = [];
    btns.push(`<button type="button" class="fe-btn fe-btn-ghost fe-page-btn" data-page="${Math.max(1, state.allPage - 1)}" ${state.allPage <= 1 ? "disabled" : ""}>‹</button>`);
    for (let p = 1; p <= totalPages; p += 1) {
      const activeCls = p === state.allPage ? "fe-btn-primary" : "fe-btn-ghost";
      btns.push(`<button type="button" class="fe-btn ${activeCls} fe-page-btn" data-page="${p}">${p}</button>`);
    }
    btns.push(`<button type="button" class="fe-btn fe-btn-ghost fe-page-btn" data-page="${Math.min(totalPages, state.allPage + 1)}" ${state.allPage >= totalPages ? "disabled" : ""}>›</button>`);
    pag.innerHTML = btns.join("");
  }

  async function loadAllResultsPage(page = 1) {
    if (!state.category) return;
    state.allPage = page;
    const offset = (page - 1) * state.allPageSize;
    try {
      const payload = buildPayload();
      const res = await fetch("/furniture/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...payload,
          predicted_price_egp: state.lastEstimate ? state.lastEstimate.unitPrice : undefined,
          limit: state.allPageSize,
          offset,
          sort_by: state.sortBy || "match",
        }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || t("err_recommend"));
      state.allResults = data.recommendations || [];
      state.allTotal = data.total_matches ?? state.allResults.length;
      renderAllResultsHeader();
      renderActiveChips();
      renderProductCards(state.allResults, $("fe-all-prods"), "all");
      renderPagination();
    } catch (err) {
      showError(err.message);
    }
  }

  function openAllResultsView() {
    $("fe-view-workspace").hidden = true;
    $("fe-view-results").hidden = false;
    loadAllResultsPage(1);
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function closeAllResultsView() {
    $("fe-view-results").hidden = true;
    $("fe-view-workspace").hidden = false;
  }

  function renderItemsList() {
    const ul = $("fe-ul");
    const empty = $("fe-empty");
    const countEl = $("fe-planner-count");
    const toggleCountEl = $("fe-toggle-count");
    if (!ul || !empty) return;
    empty.hidden = state.items.length > 0;
    const totalCount = state.items.reduce((sum, it) => sum + it.qty, 0);
    if (countEl) countEl.textContent = String(totalCount);
    if (toggleCountEl) toggleCountEl.textContent = String(totalCount);

    ul.innerHTML = state.items.map((item, idx) => {
      const title = item.kind === "estimated"
        ? `${catLabel(item.categoryId, item.categoryName)}${item.subRaw ? " — " + optLabel(item.subRaw) : ""}`
        : item.title;
      const meta = item.kind === "estimated"
        ? `${item.matRaw ? optLabel(item.matRaw, "materials") : t("ph_any")} / ${item.colRaw ? optLabel(item.colRaw, "colors") : t("ph_any")}`
        : (getLang() === "ar" ? (item.metaAr || item.meta) : (item.metaEn || item.meta));
      const thumb = item.imageUrl
        ? `<img src="${item.imageUrl}" alt="${title}" onerror="this.style.display='none'">`
        : `<span>${item.kind === "actual" ? "IKEA" : "ML"}</span>`;
      return `
      <li class="fe-li">
        <div class="fe-li-thumb">${thumb}</div>
        <div class="fe-li-body">
          <div class="fe-li-title">${title}</div>
          <div class="fe-li-sub">${item.kind === "actual" ? t("badge_actual") : t("badge_est")} · ${meta}</div>
          <div class="fe-li-bottom">
            <span class="fe-qty-stepper">
              <button type="button" data-act="dec" data-idx="${idx}">−</button>
              <span>${item.qty}</span>
              <button type="button" data-act="inc" data-idx="${idx}">+</button>
            </span>
            <span class="fe-li-price">${fmtEGP(item.unitPrice * item.qty)}</span>
          </div>
        </div>
        <button type="button" class="fe-li-rm" data-act="del" data-idx="${idx}" title="${t("remove")}">×</button>
      </li>`;
    }).join("");

    const estTotal = state.items
      .filter((it) => it.kind === "estimated")
      .reduce((sum, it) => sum + it.unitPrice * it.qty, 0);
    const actTotal = state.items
      .filter((it) => it.kind === "actual")
      .reduce((sum, it) => sum + it.unitPrice * it.qty, 0);

    $("fe-tot-est").textContent = fmtEGP(estTotal);
    $("fe-tot-act").textContent = fmtEGP(actTotal);
  }

  function addProductToPlanner(rec) {
    if (!rec) return;
    const qty = Math.max(1, parseInt(($("fe-qty") && $("fe-qty").value) || "1", 10));
    state.items.push({
      kind: "actual",
      title: rec.name,
      imageUrl: rec.image_url || "",
      meta: `${optLabel(rec.material, "materials")} • ${rec.dimensions}`,
      metaAr: rec.specifications_ar || `${rec.material_ar || optLabel(rec.material, "materials")} • ${rec.dimensions}`,
      metaEn: rec.specifications || `${rec.material} • ${rec.dimensions}`,
      unitPrice: rec.price_egp,
      qty,
    });
    renderItemsList();
  }

  document.addEventListener("DOMContentLoaded", () => {
    if (!$("fe-cats")) return;
    loadCategories();
    applyFeLanguage();

    const toggleSidebar = () => {
      const layout = $("fe-layout");
      const toggleBtn = $("fe-sidebar-toggle");
      if (!layout) return;
      const collapsed = layout.classList.toggle("fe-sidebar-collapsed");
      if (toggleBtn) toggleBtn.setAttribute("aria-expanded", String(!collapsed));
    };
    if ($("fe-sidebar-toggle")) $("fe-sidebar-toggle").addEventListener("click", toggleSidebar);
    if ($("fe-sidebar-close")) $("fe-sidebar-close").addEventListener("click", toggleSidebar);

    const langBtn = $("lang-btn");
    if (langBtn) {
      langBtn.addEventListener("click", () => setTimeout(applyFeLanguage, 20));
    }

    if ($("fe-search")) {
      $("fe-search").addEventListener("input", (e) => {
        state.searchQuery = e.target.value || "";
        if (state.lastFilters) applyFiltersToDom(state.lastFilters, $("fe-sub").value);
      });
    }

    $("fe-sub").addEventListener("change", () => {
      if (state.category) loadFilters(state.category, $("fe-sub").value, "");
    });
    $("fe-ftype").addEventListener("change", () => {
      if (state.category) loadFilters(state.category, $("fe-sub").value, $("fe-ftype").value);
    });
    $("fe-est").addEventListener("click", estimateAndRecommend);
    if ($("fe-load-more")) $("fe-load-more").addEventListener("click", loadMoreRecommendations);
    if ($("fe-view-all")) $("fe-view-all").addEventListener("click", openAllResultsView);
    if ($("fe-back-workspace")) $("fe-back-workspace").addEventListener("click", closeAllResultsView);

    if ($("fe-sort")) {
      $("fe-sort").addEventListener("change", (e) => {
        state.sortBy = e.target.value || "match";
        loadAllResultsPage(1);
      });
    }

    if ($("fe-active-chips")) {
      $("fe-active-chips").addEventListener("click", (e) => {
        const chip = e.target.closest("button[data-clear-id]");
        if (chip) {
          const el = $(chip.dataset.clearId);
          if (el) el.value = el.id === "fe-bed" ? "none" : "";
          loadAllResultsPage(1);
          return;
        }
        if (e.target.id === "fe-clear-all-chips") {
          ["fe-sub", "fe-ftype", "fe-mat", "fe-col", "fe-uph"].forEach((id) => {
            if ($(id)) $(id).value = "";
          });
          if ($("fe-bed")) $("fe-bed").value = "none";
          loadAllResultsPage(1);
        }
      });
    }

    if ($("fe-pagination")) {
      $("fe-pagination").addEventListener("click", (e) => {
        const btn = e.target.closest("button[data-page]");
        if (!btn || btn.disabled) return;
        loadAllResultsPage(parseInt(btn.dataset.page, 10));
      });
    }

    $("fe-add").addEventListener("click", () => {
      if (!state.lastEstimate) return;
      const qty = Math.max(1, parseInt($("fe-qty").value || "1", 10));
      state.items.push({ ...state.lastEstimate, qty });
      renderItemsList();
    });

    $("fe-prods").addEventListener("click", (e) => {
      const btn = e.target.closest("button[data-add-rec]");
      if (!btn) return;
      addProductToPlanner(state.lastRecommendations[parseInt(btn.dataset.addRec, 10)]);
    });

    if ($("fe-all-prods")) {
      $("fe-all-prods").addEventListener("click", (e) => {
        const btn = e.target.closest("button[data-add-rec]");
        if (!btn) return;
        addProductToPlanner(state.allResults[parseInt(btn.dataset.addRec, 10)]);
      });
    }

    $("fe-ul").addEventListener("click", (e) => {
      const btn = e.target.closest("button[data-act]");
      if (!btn) return;
      const idx = parseInt(btn.dataset.idx, 10);
      const act = btn.dataset.act;
      if (act === "inc") state.items[idx].qty += 1;
      else if (act === "dec") state.items[idx].qty = Math.max(1, state.items[idx].qty - 1);
      else if (act === "del") state.items.splice(idx, 1);
      renderItemsList();
    });

    $("fe-reset").addEventListener("click", () => {
      state.category = null;
      state.lastFilters = null;
      state.lastEstimate = null;
      state.lastRecommendations = [];
      state.totalMatches = 0;
      state.hasMore = false;
      state.allResults = [];
      state.items = [];
      state.searchQuery = "";
      if ($("fe-search")) $("fe-search").value = "";
      if ($("fe-qty")) $("fe-qty").value = "1";
      showError("");
      closeAllResultsView();
      $("fe-cats").querySelectorAll(".fe-cat").forEach((b) => b.classList.remove("on"));
      $("fe-spec").hidden = true;
      $("fe-res").hidden = true;
      $("fe-w").value = "";
      $("fe-d").value = "";
      $("fe-h").value = "";
      renderItemsList();
    });

    renderItemsList();
  });
})();
