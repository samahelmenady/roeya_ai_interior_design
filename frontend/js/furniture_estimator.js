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
      tag: "✦ Machine Learning Price Estimate",
      tag_vs: "✦ Deep Learning Visual Search",
      title: "Furniture Price Estimator",
      sub: "Pick a category, refine the specifications, and get an estimated price in Egyptian pounds alongside real IKEA catalog matches.",
      tab_specs: "Specifications",
      choose_cat: "Choose a category",
      selected_prefix: "Selected",
      btn_retry: "Retry",
      loading_filters: "Loading specifications...",
      est_loading_msg: "Calculating ML price prediction and finding real catalog matches...",
      est_banner_title: "Machine Learning Price Prediction",
      more_options: "▸ More Options (Optional)",
      btn_est: "Estimate Price",
      btn_estimating: "Estimating...",
      price_note: "Estimated from IKEA US 2025 catalog prices converted to EGP (1 USD = 54.50 EGP). Machine Learning model estimate, not a guaranteed retail price.",
      rec_heading: "Suggested Real Products (Actual Catalog Prices)",
      err_dims_range: "Dimensions must be positive numbers up to 1,000 inches.",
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
      specs_default_title: "Specifications",
      spec_toggle_hide: "Hide Specifications",
      spec_toggle_show: "Show Specifications",
      predict_bar_title: "Price Prediction",
      predict_bar_sub: "Choose a category & refine specs on the side, then click to predict the price.",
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
      view_card: "View",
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
      pd_back: "← Back to Results",
      pd_loading: "Loading product details...",
      pd_err: "Could not load product details.",
      pd_tab_images: "Images",
      pd_tab_details: "Details",
      pd_images_hint: "Browse all product images, colors, and variants:",
      pd_desc: "Description",
      pd_specs: "Specifications & Properties",
      pd_materials: "Materials",
      pd_good_to_know: "Good to Know",
      pd_care: "Care Instructions",
      pd_id: "Product ID",
      pd_series: "Series",
      pd_category: "Category",
      pd_variant: "Selected Variant / Color",
      pd_material: "Primary Material",
      pd_sec_material: "Secondary Material",
      pd_upholstery: "Upholstery",
      pd_finish: "Finish",
      pd_dims: "Dimensions",
      pd_bed_size: "Bed Size",
      pd_firmness: "Mattress Firmness",
      pd_config: "Configuration",
      pd_seats: "Seats",
      pd_doors: "Doors",
      pd_drawers: "Drawers",
      pd_shelves: "Shelves",
      pd_pieces: "Pieces",
      pd_usd_ref: "IKEA US Reference Price",
      pd_see_similar: "See similar products ↓",
      pd_sim_heading: "Similar products",
      pd_sim_loading: "Finding similar products...",
      pd_added: "Added ✓",
      pd_added_toast: "Added to your Furniture Planner",
      pd_estimator_crumb: "Price Estimator",
      pd_spec_title: "Specifications",
      pd_feat_cat: "Category",
      pd_feat_mat: "Material",
      pd_feat_var: "Variant & Finish",
      vs_btn_open: "Search by Image",
      vs_title: "Visual Search (AI Image Recognition)",
      vs_sub: "Upload a furniture photo — our Deep Learning model classifies its category and finds visually similar IKEA products.",
      vs_step1_t: "Upload a photo",
      vs_step1_d: "Choose a furniture picture from your device.",
      vs_step2_t: "Category classification",
      vs_step2_d: "The Deep Learning model identifies the category.",
      vs_step3_t: "Similar products",
      vs_step3_d: "Visually similar IKEA products appear below.",
      vs_drop_label: "Click or drag & drop a furniture photo here",
      vs_drop_hint: "JPG, PNG, or WebP (max 10 MB)",
      vs_change_hint: "Click to upload a different photo",
      vs_run_btn: "Analyze & Find Similar",
      vs_searching: "Analyzing image...",
      vs_loading_msg: "Classifying furniture image and searching visual catalog embeddings...",
      vs_clear_btn: "Clear Search",
      vs_detected_kicker: "Deep Learning classification",
      vs_detected_lbl: "Detected Category:",
      vs_similar_heading: "Similar IKEA products",
      vs_similar_sub: "Visually similar catalog products matched to your photo:",
      vs_low_conf: "Low confidence — showing closest matches across top predicted categories",
      vs_empty: "No visually similar products found for this photo.",
      vs_err_type: "Please upload a valid JPG, PNG, or WebP image.",
      vs_err_size: "Image file is too large. Maximum allowed size is 10 MB.",
      vs_err: "Could not search by image. Please try another photo.",
    },
    ar: {
      tag: "✦ تقدير بالذكاء الاصطناعي",
      tag_vs: "✦ البحث البصري بالذكاء الاصطناعي",
      title: "مقدّر أسعار الأثاث والترشيحات",
      sub: "اختر التصنيف وحدد المواصفات المتاحة للحصول على السعر التقديري بالجنيه المصري مع أقرب منتجات إيكيا الحقيقية.",
      tab_specs: "المواصفات",
      choose_cat: "اختر تصنيف الأثاث",
      selected_prefix: "المختار",
      btn_retry: "إعادة المحاولة",
      loading_filters: "جارٍ تحميل المواصفات...",
      est_loading_msg: "جارٍ حساب السعر التقديري والبحث عن أقرب منتجات الكتالوج...",
      est_banner_title: "السعر التقديري بالذكاء الاصطناعي",
      err_dims_range: "يجب أن تكون الأبعاد أرقاماً موجبة بحد أقصى 1000 بوصة.",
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
      more_options: "▸ خيارات إضافية (اختياري)",
      btn_est: "احسب السعر التقديري",
      btn_estimating: "جارٍ الحساب...",
      est_label: "السعر التقديري (نموذج ML — مبني على كتالوج إيكيا الأمريكي محولًا للجنيه المصري وليس سعر بيع مؤكد)",
      price_note: "تقدير مبني على أسعار كتالوج إيكيا الأمريكي 2025 محولة للجنيه المصري (1 دولار = 54.50 ج.م). تقدير بالذكاء الاصطناعي وليس سعر بيع مؤكد.",
      rec_heading: "منتجات حقيقية مقترحة (الأسعار الفعلية)",
      planner_title: "مخطط قطع الأثاث",
      planner_empty: "لم يتم إضافة أي قطع بعد.",
      tot_est: "إجمالي القطع التقديرية",
      tot_act: "إجمالي المنتجات المختارة فعليًا",
      btn_reset: "إعادة تعيين",
      items_word: "منتج",
      specs_suffix: "المواصفات",
      specs_default_title: "المواصفات",
      spec_toggle_hide: "إخفاء المواصفات",
      spec_toggle_show: "إظهار المواصفات",
      predict_bar_title: "توقع الأسعار",
      predict_bar_sub: "اختار الفئة وحدد المواصفات من القائمة الجانبية، وبعدين اضغط الزر لعرض السعر المتوقع والمنتجات تحته.",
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
      view_card: "عرض",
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
      pd_back: "← العودة إلى النتائج",
      pd_loading: "جارٍ تحميل تفاصيل المنتج...",
      pd_err: "تعذر تحميل تفاصيل المنتج.",
      pd_tab_images: "الصور",
      pd_tab_details: "التفاصيل",
      pd_images_hint: "استعرض جميع صور المنتج والألوان والـ Variants المختلفة:",
      pd_desc: "الوصف",
      pd_specs: "المواصفات والخصائص",
      pd_materials: "الخامات والتكوين",
      pd_good_to_know: "معلومات مفيدة",
      pd_care: "تعليمات العناية",
      pd_id: "كود المنتج",
      pd_series: "السلسلة / الموديل",
      pd_category: "التصنيف",
      pd_variant: "اللون / النسخة المختارة",
      pd_material: "الخامة الأساسية",
      pd_sec_material: "الخامة الثانوية",
      pd_upholstery: "التنجيد",
      pd_finish: "التشطيب",
      pd_dims: "الأبعاد",
      pd_bed_size: "مقاس السرير",
      pd_firmness: "صلابة المرتبة",
      pd_config: "التكوين",
      pd_seats: "عدد المقاعد",
      pd_doors: "عدد الأبواب",
      pd_drawers: "عدد الأدراج",
      pd_shelves: "عدد الأرفف",
      pd_pieces: "عدد القطع",
      pd_usd_ref: "السعر المرجعي (إيكيا أمريكا)",
      pd_see_similar: "شاهد منتجات مشابهة ↓",
      pd_sim_heading: "منتجات مشابهة",
      pd_sim_loading: "جارٍ تحميل منتجات مشابهة...",
      pd_added: "تمت الإضافة ✓",
      pd_added_toast: "تمت الإضافة إلى مخطط قطع الأثاث",
      pd_estimator_crumb: "مقدّر الأسعار",
      pd_spec_title: "المواصفات",
      pd_feat_cat: "التصنيف",
      pd_feat_mat: "الخامة",
      pd_feat_var: "اللون والتشطيب",
      vs_btn_open: "بحث بصورة",
      vs_title: "البحث بالصورة (الذكاء الاصطناعي)",
      vs_sub: "ارفع صورة لأي قطعة أثاث — الموديل هيصنفها تلقائياً ويطلعلك أقرب المنتجات المشابهة ليها من الكتالوج.",
      vs_step1_t: "ارفع صورة",
      vs_step1_d: "اختر صورة لأي قطعة أثاث من جهازك.",
      vs_step2_t: "تصنيف الفئة",
      vs_step2_d: "يقوم نموذج التعلم العميق بتحديد تصنيف القطعة.",
      vs_step3_t: "منتجات مشابهة",
      vs_step3_d: "تظهر لك أقرب المنتجات المشابهة من كتالوج إيكيا بالأسفل.",
      vs_drop_label: "اضغط هنا أو اسحب صورة الأثاث وأفلتها",
      vs_drop_hint: "JPG أو PNG أو WebP (بحد أقصى 10 MB)",
      vs_change_hint: "اضغط لاختيار صورة أخرى",
      vs_run_btn: "تحليل الصورة وعرض المشابه",
      vs_searching: "جارٍ تحليل الصورة...",
      vs_loading_msg: "جارٍ تصنيف الصورة والبحث عن أقرب المنتجات المشابهة...",
      vs_clear_btn: "مسح البحث",
      vs_detected_kicker: "تصنيف الذكاء الاصطناعي (Deep Learning)",
      vs_detected_lbl: "الفئة المتوقعة:",
      vs_similar_heading: "منتجات إيكيا المشابهة",
      vs_similar_sub: "أقرب المنتجات البصرية المطابقة لصورتك من الكتالوج:",
      vs_low_conf: "نسبة الثقة منخفضة — يتم عرض أقرب البدائل من أعلى الفئات المتوقعة",
      vs_empty: "لم يتم العثور على منتجات مطابقة لهذه الصورة.",
      vs_err_type: "يرجى رفع صورة صالحة بصيغة JPG أو PNG أو WebP فقط.",
      vs_err_size: "حجم الصورة كبير جداً. الحد الأقصى المسموح به هو 10 ميجابايت.",
      vs_err: "تعذر البحث بالصورة. يرجى تجربة صورة أخرى.",
    },
  };

  const REC_PAGE_SIZE = 5;
  const MAX_IMAGE_BYTES = 10 * 1024 * 1024;
  const ALLOWED_IMAGE_MIME = new Set(["image/jpeg", "image/png", "image/webp"]);
  const ALLOWED_IMAGE_EXT_RE = /\.(jpe?g|png|webp)$/i;

  const state = {
    activeTab: "specs",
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
    allPageSize: REC_PAGE_SIZE,
    allTotal: 0,
    sortBy: "match",
    items: [],
    labelCache: {},
    searchQuery: "",
    specCollapsed: false,
    productDetail: null,
    activeGalleryIdx: 0,
    pdSimilar: [],
    pdSimilarShown: 5,
    vsFile: null,
    vsDataUrl: null,
    vsResults: [],
    vsTotal: 0,
    vsHasMore: false,
    vsMeta: null,
    vsSelectedClass: null,
  };

  const PD_STRIP_SIZE = 5;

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
    if (!grid) return;
    if (!state.categories.length) {
      grid.innerHTML = "";
      return;
    }
    grid.innerHTML = state.categories.map((c) => {
      const catImg = `assets/ROEYA_Furniture_Categories/${c.id}.png`;
      const isSelected = state.category === c.id;
      const thumb = `<img src="${catImg}" alt="${escHtml(catLabel(c.id, c.name))}" loading="lazy" onerror="this.style.display='none';this.nextElementSibling.style.display='block';"><svg viewBox="0 0 24 24" style="display:none;">${ICONS[c.id] || ""}</svg>`;
      return `
      <button type="button" class="fe-cat ${isSelected ? "on" : ""}" aria-pressed="${isSelected ? "true" : "false"}" data-id="${c.id}" data-name="${escHtml(c.name)}">
        <span class="fe-cat-media">${thumb}</span>
        <b class="fe-cat-name">${escHtml(catLabel(c.id, c.name))}</b>
      </button>`;
    }).join("");

    grid.querySelectorAll(".fe-cat").forEach((btn) => {
      btn.addEventListener("click", () => selectCategory(btn.dataset.id, btn.dataset.name, btn));
    });
  }

  function updateSelectedCategoryBar() {
    const lbl = $("fe-selected-lbl");
    if (!lbl) return;
    const catText = state.category ? catLabel(state.category, state.categoryName) : "—";
    lbl.textContent = `${t("selected_prefix")}: ${catText}`;
  }

  function clearEstimateResults() {
    state.lastEstimate = null;
    state.lastRecommendations = [];
    state.totalMatches = 0;
    state.hasMore = false;
    state.lastFallbackUsed = false;
    if ($("fe-res")) $("fe-res").hidden = true;
    if ($("fe-est-loading")) $("fe-est-loading").hidden = true;
    showError("");
  }

  function fitViewport() {
    const section = $("furniture-estimator");
    if (!section || !section.classList.contains("active")) return;
    const wide = window.innerWidth >= 981;
    const mainBox = $("fe-main");
    const v1 = $("fe-v1");
    const v2 = $("fe-v2");
    const uploadStage = $("fe-v2-upload-stage");

    [
      [mainBox, v1, 500],
      [uploadStage, v2, 460],
    ].forEach(([el, panel, minH]) => {
      if (!el || !panel) return;
      if (panel.hidden || !wide) {
        el.style.height = "";
        return;
      }
      const rect = el.getBoundingClientRect();
      const avail = Math.max(minH, Math.floor(window.innerHeight - rect.top - 12));
      el.style.height = `${avail}px`;
    });
  }

  function switchTab(tabName) {
    state.activeTab = tabName === "visual" ? "visual" : "specs";
    const isVisual = state.activeTab === "visual";
    const v1 = $("fe-v1");
    const v2 = $("fe-v2");
    const t1 = $("fe-tab-specs");
    const t2 = $("fe-tab-vs");
    const tagEl = $("fe-page-tag");

    if (v1) v1.hidden = isVisual;
    if (v2) v2.hidden = !isVisual;
    if (t1) {
      t1.classList.toggle("act", !isVisual);
      t1.setAttribute("aria-selected", String(!isVisual));
    }
    if (t2) {
      t2.classList.toggle("act", isVisual);
      t2.setAttribute("aria-selected", String(isVisual));
    }
    if (tagEl) {
      tagEl.textContent = isVisual ? t("tag_vs") : t("tag");
    }
    if (!isVisual) {
      setSpecCollapsed(false);
    }
    window.scrollTo({ top: 0 });
    requestAnimationFrame(fitViewport);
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
      <div class="fe-prod fe-prod-clickable" role="button" tabindex="0" data-product-id="${r.product_id}">
        <div class="fe-prod-img-wrap">
          <img src="${r.image_url}" alt="${escHtml(r.name)}" loading="lazy" onerror="this.classList.add('fe-img-missing')">
        </div>
        <div class="fe-prod-body">
          <div class="fe-prod-name">${escHtml(r.name)}</div>
          <div class="fe-prod-meta">${catText ? escHtml(catText) + " · " : ""}${escHtml(specText)}</div>
          <div class="fe-prod-price-row">
            <span class="fe-prod-price">${fmtEGP(r.price_egp)}</span>
          </div>
          <div class="fe-prod-actions">
            <button type="button" class="fe-btn fe-btn-ghost fe-prod-action-btn fe-prod-add-btn" data-source="${sourceKey}" data-add-rec="${idx}">${t("add_prod")}</button>
            <button type="button" class="fe-btn fe-btn-navy fe-prod-action-btn fe-prod-view-btn" data-view-product="${r.product_id}">${t("view_card")}</button>
          </div>
        </div>
      </div>`;
    }).join("") || `<div class="fe-empty-state-box">${escHtml(sourceKey === "visual" ? t("vs_empty") : t("rec_empty"))}</div>`;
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

  function formatLocalizedPriceNote(rate, backendNote) {
    if (getLang() === "ar") {
      const rateNum = Number(rate || 54.5);
      const rateStr = Number.isFinite(rateNum) ? rateNum.toFixed(2) : "54.50";
      return `تقدير مبني على أسعار كتالوج إيكيا الأمريكي 2025 محولة للجنيه المصري (1 دولار = ${rateStr} ج.م). تقدير بالذكاء الاصطناعي وليس سعر بيع مؤكد.`;
    }
    return backendNote ? `${backendNote} Machine Learning model estimate, not a guaranteed retail price.` : t("price_note");
  }

  function applyFeLanguage() {
    document.querySelectorAll("[data-fe-i18n]").forEach((el) => {
      const k = el.getAttribute("data-fe-i18n");
      el.textContent = t(k);
    });
    const tagEl = $("fe-page-tag");
    if (tagEl) {
      tagEl.textContent = state.activeTab === "visual" ? t("tag_vs") : t("tag");
    }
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
    updateSelectedCategoryBar();
    if (state.category) {
      $("fe-spec-title").textContent = `${catLabel(state.category, state.categoryName)} — ${t("specs_suffix")}`;
      if (state.lastFilters) applyFiltersToDom(state.lastFilters, $("fe-sub").value);
    } else {
      $("fe-spec-title").textContent = t("specs_default_title");
    }
    if (state.lastEstimate) {
      $("fe-pr").textContent = fmtEGP(state.lastEstimate.unitPrice);
      $("fe-rng").textContent = formatLocalizedPriceNote(state.lastEstimate.rate, state.lastEstimate.priceNote);
      renderRecommendations();
    }
    renderItemsList();
    if (state.productDetail) {
      renderProductDetailsPage();
      renderSimilarProducts();
    }
    if (state.vsMeta) {
      renderVisualSearchResults();
    }
  }

  function renderVisualSearchResults(shouldScroll = false) {
    const meta = state.vsMeta;
    const resWrap = $("fe-vs-results");
    if (!meta || !resWrap) return;
    const isAr = getLang() === "ar";
    resWrap.hidden = false;

    const activeClassId = meta.active_class || (meta.predicted_class && meta.predicted_class.class_id);
    const activePred = (meta.top_predictions || []).find((p) => p.class_id === activeClassId) || meta.predicted_class;
    if ($("fe-vs-detected-pill") && activePred) {
      const label = isAr ? activePred.name_ar : activePred.name_en;
      const pct = Math.round((activePred.confidence || 0) * 100);
      $("fe-vs-detected-pill").textContent = `${label} (${pct}%)`;
    }
    if ($("fe-vs-low-conf")) {
      $("fe-vs-low-conf").hidden = !meta.low_confidence;
    }

    const chipsEl = $("fe-vs-top-chips");
    if (chipsEl) {
      chipsEl.innerHTML = (meta.top_predictions || []).map((p) => {
        const label = isAr ? p.name_ar : p.name_en;
        const pct = Math.round((p.confidence || 0) * 100);
        const cls = p.class_id === activeClassId ? "active" : "";
        return `<button type="button" class="fe-vs-chip ${cls}" data-vs-class="${escHtml(p.class_id)}">${escHtml(label)} · ${pct}%</button>`;
      }).join("");
    }

    renderProductCards(state.vsResults, $("fe-vs-prods"), "visual");

    const actionsEl = $("fe-vs-rec-actions");
    const moreBtn = $("fe-vs-load-more");
    const countLbl = $("fe-vs-total-label");
    const shown = state.vsResults.length;
    const total = state.vsTotal || shown;
    if (moreBtn) {
      moreBtn.hidden = !state.vsHasMore;
      moreBtn.textContent = t("btn_load_more");
    }
    if (countLbl) {
      countLbl.textContent = isAr
        ? `عرض ${shown.toLocaleString()} من أصل ${total.toLocaleString()} منتج`
        : `Showing ${shown.toLocaleString()} of ${total.toLocaleString()} products`;
    }
    if (actionsEl) actionsEl.hidden = total === 0;

    if (shouldScroll) {
      resWrap.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  function showVsError(msg) {
    const el = $("fe-vs-error");
    if (!el) return;
    el.textContent = msg || "";
    el.hidden = !msg;
  }

  async function runVisualSearch(append = false) {
    if (!state.vsFile && !state.vsDataUrl) return;
    showVsError("");
    const runBtn = $("fe-vs-run");
    const moreBtn = $("fe-vs-load-more");
    const loadingEl = $("fe-vs-loading");
    const resultsEl = $("fe-vs-results");
    if (!append && runBtn) {
      runBtn.disabled = true;
      runBtn.textContent = t("vs_searching");
    }
    if (append && moreBtn) moreBtn.disabled = true;
    if (!append && loadingEl) loadingEl.hidden = false;
    if (!append && resultsEl) resultsEl.hidden = true;

    try {
      const offset = append ? state.vsResults.length : 0;
      let res;
      if (state.vsFile) {
        const fd = new FormData();
        fd.append("image", state.vsFile);
        fd.append("limit", String(REC_PAGE_SIZE));
        fd.append("offset", String(offset));
        if (state.vsSelectedClass) fd.append("selected_class", state.vsSelectedClass);
        res = await fetch("/furniture/visual-search", { method: "POST", body: fd });
      } else {
        res = await fetch("/furniture/visual-search", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            image_data_uri: state.vsDataUrl,
            limit: REC_PAGE_SIZE,
            offset,
            selected_class: state.vsSelectedClass,
          }),
        });
      }
      const data = await res.json();
      if (!res.ok) {
        const errMsg = getLang() === "ar" && data.error_ar ? data.error_ar : (data.error || t("vs_err"));
        throw new Error(errMsg);
      }

      state.vsMeta = data;
      const incoming = data.recommendations || [];
      if (append) {
        const existing = new Set(state.vsResults.map((x) => x.product_id));
        state.vsResults = state.vsResults.concat(incoming.filter((x) => !existing.has(x.product_id)));
      } else {
        state.vsResults = incoming.slice(0, REC_PAGE_SIZE);
      }
      state.vsTotal = data.total_matches ?? state.vsResults.length;
      state.vsHasMore = !!data.has_more;
      renderVisualSearchResults(!append);
    } catch (err) {
      if (!append) {
        state.vsMeta = null;
        state.vsResults = [];
        if (resultsEl) resultsEl.hidden = true;
      }
      showVsError(err.message || t("vs_err"));
    } finally {
      if (loadingEl) loadingEl.hidden = true;
      if (moreBtn) moreBtn.disabled = false;
      if (runBtn) {
        runBtn.disabled = !(state.vsFile || state.vsDataUrl);
        runBtn.textContent = t("vs_run_btn");
      }
    }
  }

  function handleVisualFileSelected(file) {
    if (!file) return;
    showVsError("");
    const mimeOk = file.type ? ALLOWED_IMAGE_MIME.has(file.type.toLowerCase()) : ALLOWED_IMAGE_EXT_RE.test(file.name || "");
    if (!mimeOk) {
      showVsError(t("vs_err_type"));
      return;
    }
    if (file.size > MAX_IMAGE_BYTES) {
      showVsError(t("vs_err_size"));
      return;
    }

    state.vsFile = file;
    state.vsSelectedClass = null;
    state.vsMeta = null;
    state.vsResults = [];
    if ($("fe-vs-results")) $("fe-vs-results").hidden = true;

    const reader = new FileReader();
    reader.onload = (ev) => {
      state.vsDataUrl = ev.target && ev.target.result ? String(ev.target.result) : null;
      if ($("fe-vs-preview-img") && state.vsDataUrl) {
        $("fe-vs-preview-img").src = state.vsDataUrl;
      }
      if ($("fe-vs-filename")) $("fe-vs-filename").textContent = file.name || "image";
      if ($("fe-vs-drop-empty")) $("fe-vs-drop-empty").hidden = true;
      if ($("fe-vs-preview")) $("fe-vs-preview").hidden = false;
      if ($("fe-vs-run")) $("fe-vs-run").disabled = false;
    };
    reader.readAsDataURL(file);
  }

  function clearVisualSearch() {
    state.vsFile = null;
    state.vsDataUrl = null;
    state.vsResults = [];
    state.vsTotal = 0;
    state.vsHasMore = false;
    state.vsMeta = null;
    state.vsSelectedClass = null;
    if ($("fe-vs-file")) $("fe-vs-file").value = "";
    if ($("fe-vs-preview-img")) $("fe-vs-preview-img").src = "";
    if ($("fe-vs-filename")) $("fe-vs-filename").textContent = "";
    if ($("fe-vs-drop-empty")) $("fe-vs-drop-empty").hidden = false;
    if ($("fe-vs-preview")) $("fe-vs-preview").hidden = true;
    if ($("fe-vs-run")) $("fe-vs-run").disabled = true;
    if ($("fe-vs-loading")) $("fe-vs-loading").hidden = true;
    if ($("fe-vs-results")) $("fe-vs-results").hidden = true;
    showVsError("");
    window.scrollTo({ top: 0, behavior: "smooth" });
  }

  function escHtml(str) {
    return String(str || "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function getActiveProductVariant() {
    const detail = state.productDetail;
    if (!detail || !detail.variants || !detail.variants.length) return null;
    const gallery = detail.images || [];
    const activeImg = gallery[state.activeGalleryIdx];
    if (activeImg) {
      const found = detail.variants.find((v) => v.product_id === activeImg.variant_product_id);
      if (found) return found;
    }
    return detail.selected_variant || detail.variants[0];
  }

  let _toastTimer = null;
  function showFeToast(msg) {
    const toastEl = $("toast");
    if (!toastEl || !msg) return;
    toastEl.textContent = msg;
    toastEl.classList.add("show", "on");
    clearTimeout(_toastTimer);
    _toastTimer = setTimeout(() => toastEl.classList.remove("show", "on"), 2200);
  }

  function renderSimilarProducts() {
    const sec = $("pd-similar");
    const grid = $("pd-sim-grid");
    const moreWrap = $("pd-sim-more-wrap");
    const jumpLink = $("pd-jump-similar");
    if (!sec || !grid) return;

    const list = state.pdSimilar || [];
    if (!list.length) {
      sec.hidden = true;
      if (jumpLink) jumpLink.hidden = true;
      return;
    }

    sec.hidden = false;
    if (jumpLink) jumpLink.hidden = false;
    const isAr = getLang() === "ar";
    const visibleCount = Math.min(state.pdSimilarShown || 5, list.length);
    const visible = list.slice(0, visibleCount);

    grid.innerHTML = visible.map((r, idx) => {
      const catText = isAr ? (r.category_ar || optLabel(r.category, "subcategories")) : r.category;
      return `
      <article class="pd-sim-card" role="button" tabindex="0" data-product-id="${escHtml(r.product_id)}">
        <img class="pd-sim-card-img" src="${escHtml(r.image_url)}" alt="${escHtml(r.name)}" loading="lazy">
        <div class="pd-sim-card-body">
          <h3>${escHtml(r.name)}</h3>
          ${catText ? `<span class="fe-hint">${escHtml(catText)}</span>` : ""}
          <b class="pd-sim-card-pr">${fmtEGP(r.price_egp)}</b>
          <div class="pd-sim-card-act">
            <button type="button" class="pd-sim-add" data-sim-add="${idx}">${t("add_prod")}</button>
            <button type="button" class="pd-sim-view" data-sim-view="${escHtml(r.product_id)}">${t("view_card")}</button>
          </div>
        </div>
      </article>`;
    }).join("");

    if (moreWrap) {
      moreWrap.hidden = visibleCount >= list.length;
    }
  }

  async function loadSimilarProducts(activeVar, currentGroupId) {
    const sec = $("pd-similar");
    const loadEl = $("pd-sim-loading");
    const jumpLink = $("pd-jump-similar");
    state.pdSimilar = [];
    state.pdSimilarShown = 5;

    if (!activeVar || !activeVar.ui_category_id) {
      if (sec) sec.hidden = true;
      if (jumpLink) jumpLink.hidden = true;
      return;
    }

    if (sec) sec.hidden = false;
    if (loadEl) loadEl.hidden = false;
    if ($("pd-sim-grid")) $("pd-sim-grid").innerHTML = "";
    if ($("pd-sim-more-wrap")) $("pd-sim-more-wrap").hidden = true;

    try {
      const res = await fetch("/furniture/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          category: activeVar.ui_category_id,
          subcategory: activeVar.category || null,
          material: activeVar.material && activeVar.material !== "Other" ? activeVar.material : null,
          predicted_price_egp: activeVar.price_egp,
          limit: 12,
          offset: 0,
          sort_by: "match",
        }),
      });
      if (!res.ok) throw new Error("Similar fetch failed");
      const data = await res.json();
      const filtered = (data.recommendations || []).filter(
        (item) => item.product_group_id !== currentGroupId && item.product_id !== activeVar.product_id
      );
      state.pdSimilar = filtered.slice(0, 10);
      renderSimilarProducts();
    } catch (_err) {
      state.pdSimilar = [];
      if (sec) sec.hidden = true;
      if (jumpLink) jumpLink.hidden = true;
    } finally {
      if (loadEl) loadEl.hidden = true;
    }
  }

  function renderProductDetailsPage() {
    const detail = state.productDetail;
    if (!detail) return;
    const isAr = getLang() === "ar";
    const gallery = detail.images || [];
    if (state.activeGalleryIdx < 0 || state.activeGalleryIdx >= gallery.length) {
      state.activeGalleryIdx = 0;
    }
    const activeImgObj = gallery[state.activeGalleryIdx] || null;
    const activeVar = getActiveProductVariant() || detail.selected_variant;
    if (!activeVar) return;

    const mainImgEl = $("pd-main-img");
    if (mainImgEl) {
      mainImgEl.src = (activeImgObj && activeImgObj.image_url) || activeVar.image_url || "";
      mainImgEl.alt = activeVar.name || detail.product_base_name;
    }

    const prevBtn = $("pd-img-prev");
    const nextBtn = $("pd-img-next");
    const counterEl = $("pd-img-counter");
    if (prevBtn) prevBtn.hidden = gallery.length <= 1;
    if (nextBtn) nextBtn.hidden = gallery.length <= 1;
    if (counterEl) {
      counterEl.textContent = gallery.length > 1 ? `${state.activeGalleryIdx + 1} / ${gallery.length}` : "";
    }

    // Editorial material tag overlay on stage
    const stageTag = $("pd-stage-tag");
    if (stageTag) {
      const matStr = activeVar.material && activeVar.material !== "Other"
        ? (isAr ? (activeVar.material_ar || activeVar.material) : activeVar.material)
        : "";
      const uphStr = activeVar.upholstery_material && activeVar.upholstery_material !== "none"
        ? (isAr ? (activeVar.upholstery_ar || activeVar.upholstery_material) : activeVar.upholstery_material)
        : "";
      const tagParts = [uphStr, matStr].filter(Boolean);
      if (tagParts.length) {
        stageTag.textContent = tagParts.join(" · ");
        stageTag.hidden = false;
      } else {
        stageTag.hidden = true;
      }
    }

    // Interactive Breadcrumb trail
    const crumbEl = $("pd-breadcrumb");
    if (crumbEl) {
      const uiCat = activeVar.ui_category_id ? catLabel(activeVar.ui_category_id, activeVar.ui_category_name) : "";
      const subCat = isAr ? (activeVar.category_ar || activeVar.category) : activeVar.category;
      const itemsHtml = [
        `<li><button type="button" class="pd-crumb-link" data-crumb-back="1">${escHtml(t("pd_estimator_crumb"))}</button></li>`,
      ];
      if (uiCat) itemsHtml.push(`<li><span>${escHtml(uiCat)}</span></li>`);
      if (subCat && subCat !== uiCat) itemsHtml.push(`<li><span>${escHtml(subCat)}</span></li>`);
      itemsHtml.push(`<li aria-current="page">${escHtml(detail.product_base_name || activeVar.name)}</li>`);
      crumbEl.innerHTML = itemsHtml.join("");
    }

    if ($("pd-cat-tag")) {
      $("pd-cat-tag").textContent = isAr
        ? (activeVar.category_ar || activeVar.ui_category_ar || activeVar.category)
        : (activeVar.category || activeVar.ui_category_name);
    }
    if ($("pd-title")) $("pd-title").textContent = detail.product_base_name || activeVar.name;

    const varLabel = isAr && activeVar.color_ar
      ? activeVar.variant_label.replace(activeVar.color, activeVar.color_ar)
      : activeVar.variant_label;
    if ($("pd-variant-pill")) $("pd-variant-pill").textContent = varLabel || activeVar.name;
    if ($("pd-price")) {
      $("pd-price").innerHTML = `${Math.round(Number(activeVar.price_egp || 0)).toLocaleString()}<small>${escHtml(t("egp"))}</small>`;
    }
    if ($("pd-price-usd")) $("pd-price-usd").textContent = `${t("pd_usd_ref")}: $${Number(activeVar.price_usd || 0).toLocaleString()}`;
    if ($("pd-ikea-link")) $("pd-ikea-link").href = activeVar.product_url || "#";

    const addBtn = $("pd-add-planner");
    if (addBtn) {
      addBtn.disabled = false;
      addBtn.textContent = t("add_prod");
    }

    // 3-Column Feature Strip from real product data
    const featEl = $("pd-feat");
    if (featEl) {
      const feats = [];
      const catDisplay = isAr ? (activeVar.category_ar || activeVar.category) : activeVar.category;
      if (catDisplay) {
        feats.push([catDisplay, activeVar.dimensions && activeVar.dimensions !== "Standard" ? activeVar.dimensions : t("pd_feat_cat")]);
      }
      const matDisplay = activeVar.material && activeVar.material !== "Other"
        ? (isAr ? (activeVar.material_ar || activeVar.material) : activeVar.material)
        : "";
      const secMatDisplay = activeVar.secondary_material && activeVar.secondary_material !== "None"
        ? (isAr ? (activeVar.secondary_material_ar || activeVar.secondary_material) : activeVar.secondary_material)
        : t("pd_material");
      if (matDisplay) {
        feats.push([matDisplay, secMatDisplay]);
      }
      const varFinish = activeVar.finish_type && activeVar.finish_type !== "standard"
        ? (isAr ? (activeVar.finish_ar || activeVar.finish_type) : activeVar.finish_type)
        : t("pd_feat_var");
      if (varLabel) {
        feats.push([varLabel, varFinish]);
      }
      if (feats.length) {
        featEl.innerHTML = feats.slice(0, 3).map(([b, s]) => `<div><b>${escHtml(b)}</b><span>${escHtml(s)}</span></div>`).join("");
        featEl.hidden = false;
      } else {
        featEl.hidden = true;
      }
    }

    // Vertical Thumbnail Rail
    const stripEl = $("pd-thumb-strip");
    if (stripEl) {
      if (gallery.length <= 1) {
        stripEl.innerHTML = "";
      } else {
        stripEl.innerHTML = gallery.map((g, idx) => {
          const activeCls = idx === state.activeGalleryIdx ? "on" : "";
          const label = isAr && g.color_ar && g.color
            ? g.variant_label.replace(g.color, g.color_ar)
            : g.variant_label;
          return `
          <button type="button" class="pd-th ${activeCls}" data-gallery-idx="${idx}" aria-label="${escHtml(label)}" aria-pressed="${idx === state.activeGalleryIdx}" title="${escHtml(label)}">
            <img src="${escHtml(g.image_url)}" alt="${escHtml(label)}">
          </button>`;
        }).join("");
      }
    }

    const detEl = $("pd-details-content");
    if (detEl) {
      const specs = [
        [t("pd_id"), activeVar.product_id],
        [t("pd_series"), activeVar.product_range && activeVar.product_range !== "UNKNOWN" ? activeVar.product_range : ""],
        [t("pd_category"), isAr ? (activeVar.category_ar || activeVar.category) : activeVar.category],
        [t("pd_variant"), varLabel],
        [t("pd_material"), isAr ? (activeVar.material_ar || activeVar.material) : activeVar.material],
        [t("pd_sec_material"), activeVar.secondary_material && activeVar.secondary_material !== "None"
          ? (isAr ? (activeVar.secondary_material_ar || activeVar.secondary_material) : activeVar.secondary_material) : ""],
        [t("pd_upholstery"), activeVar.upholstery_material && activeVar.upholstery_material !== "none"
          ? (isAr ? (activeVar.upholstery_ar || activeVar.upholstery_material) : activeVar.upholstery_material) : ""],
        [t("pd_finish"), activeVar.finish_type && activeVar.finish_type !== "standard"
          ? (isAr ? (activeVar.finish_ar || activeVar.finish_type) : activeVar.finish_type) : ""],
        [t("pd_dims"), activeVar.dimensions],
        [t("pd_bed_size"), activeVar.bed_size && activeVar.bed_size !== "none"
          ? (isAr ? (activeVar.bed_size_ar || activeVar.bed_size) : activeVar.bed_size) : ""],
        [t("pd_firmness"), activeVar.mattress_firmness && activeVar.mattress_firmness !== "none"
          ? (isAr ? (activeVar.firmness_ar || activeVar.mattress_firmness) : activeVar.mattress_firmness) : ""],
        [t("pd_config"), activeVar.configuration && activeVar.configuration !== "standard"
          ? (isAr ? (activeVar.configuration_ar || activeVar.configuration) : activeVar.configuration) : ""],
        [t("pd_seats"), activeVar.n_seats > 0 ? String(activeVar.n_seats) : ""],
        [t("pd_doors"), activeVar.n_doors > 0 ? String(activeVar.n_doors) : ""],
        [t("pd_drawers"), activeVar.n_drawers > 0 ? String(activeVar.n_drawers) : ""],
        [t("pd_shelves"), activeVar.n_shelves > 0 ? String(activeVar.n_shelves) : ""],
        [t("pd_pieces"), activeVar.n_pieces > 1 ? String(activeVar.n_pieces) : ""],
      ].filter(([, val]) => val !== null && val !== undefined && String(val).trim() !== "");

      const descHtml = activeVar.description ? `
        <div class="pd-detail-block">
          <h2>${escHtml(t("pd_desc"))}</h2>
          <p class="pd-desc">${escHtml(activeVar.description)}</p>
        </div>` : "";

      const specsHtml = `
        <div class="pd-detail-block">
          <h2>${escHtml(t("pd_spec_title"))}</h2>
          <dl class="pd-dl">
            ${specs.map(([k, v]) => `<div><dt>${escHtml(k)}</dt><dd>${escHtml(v)}</dd></div>`).join("")}
          </dl>
        </div>`;

      const accordions = [];
      if (activeVar.materials_text && activeVar.materials_text !== "Unknown") {
        accordions.push(`<details><summary>${escHtml(t("pd_materials"))}</summary><p>${escHtml(activeVar.materials_text)}</p></details>`);
      }
      if (activeVar.care_instructions) {
        accordions.push(`<details><summary>${escHtml(t("pd_care"))}</summary><p>${escHtml(activeVar.care_instructions)}</p></details>`);
      }
      if (activeVar.good_to_know) {
        accordions.push(`<details><summary>${escHtml(t("pd_good_to_know"))}</summary><p>${escHtml(activeVar.good_to_know)}</p></details>`);
      }
      const accHtml = accordions.length ? `<div class="pd-accordions">${accordions.join("")}</div>` : "";

      detEl.innerHTML = descHtml + specsHtml + accHtml;
    }
  }

  async function openProductDetails(productId, pushHistory = true) {
    if (!productId) return;
    if (typeof window.showSection === "function") {
      window.showSection("product-details");
    }
    if (pushHistory) {
      const targetHash = `#product/${encodeURIComponent(productId)}`;
      if (window.location.hash !== targetHash) {
        window.history.pushState({ section: "product-details", productId }, "", targetHash);
      }
    }
    if ($("pd-loading")) $("pd-loading").hidden = false;
    if ($("pd-error")) $("pd-error").hidden = true;
    if ($("pd-content")) $("pd-content").hidden = true;

    try {
      const res = await fetch(`/furniture/products/${encodeURIComponent(productId)}`);
      const data = await res.json();
      if (!res.ok) throw new Error(data.error || t("pd_err"));
      state.productDetail = data;
      const gallery = data.images || [];
      const initIdx = gallery.findIndex((g) => g.variant_product_id === data.selected_product_id);
      state.activeGalleryIdx = initIdx >= 0 ? initIdx : 0;
      if ($("pd-loading")) $("pd-loading").hidden = true;
      if ($("pd-content")) $("pd-content").hidden = false;
      renderProductDetailsPage();
      loadSimilarProducts(getActiveProductVariant() || data.selected_variant, data.product_group_id);
    } catch (err) {
      if ($("pd-loading")) $("pd-loading").hidden = true;
      if ($("pd-error")) {
        $("pd-error").textContent = err.message || t("pd_err");
        $("pd-error").hidden = false;
      }
    }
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
    const showFtype = rel.has("furniture_type") && ftypeOpts && ftypeOpts.length > 0;
    toggleWrap("fe-ftype-wrap", rel.has("furniture_type"), $("fe-ftype"), ftypeOpts, t("ph_ftype"), "furniture_types");
    const subLabel = $("fe-sub") ? $("fe-sub").closest("label") : null;
    const ftypeWrap = $("fe-ftype-wrap");
    if (subLabel) {
      subLabel.classList.toggle("fe-pair-desktop", showFtype);
      subLabel.classList.toggle("all", !showFtype);
    }
    if (ftypeWrap) ftypeWrap.classList.toggle("fe-pair-desktop", showFtype);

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
    const statusText = $("fe-cats-status-text");
    const retryBtn = $("fe-cats-retry");
    const grid = $("fe-cats");
    if (!grid || !status) return;
    if (statusText) statusText.textContent = t("loading_cats");
    if (retryBtn) retryBtn.hidden = true;
    status.hidden = false;
    try {
      const res = await fetch("/furniture/categories");
      if (!res.ok) throw new Error("Failed to fetch categories");
      const data = await res.json();
      state.categories = data.categories || [];
      status.hidden = true;
      renderCategories();
      if (!state.category && state.categories.length > 0) {
        const first = state.categories[0];
        const firstBtn = grid.querySelector(`.fe-cat[data-id="${first.id}"]`);
        if (firstBtn) await selectCategory(first.id, first.name, firstBtn);
      }
      requestAnimationFrame(fitViewport);
    } catch (err) {
      if (statusText) statusText.textContent = t("err_cats");
      if (retryBtn) retryBtn.hidden = false;
    }
  }

  function setSpecCollapsed(collapsed) {
    state.specCollapsed = !!collapsed;
    const mainEl = $("fe-main");
    const reopenBtn = $("fe-spec-reopen");
    if (mainEl) mainEl.classList.toggle("noside", state.specCollapsed);
    if (reopenBtn) reopenBtn.hidden = !state.specCollapsed;
  }

  async function selectCategory(catId, catName, btnEl) {
    state.category = catId;
    state.categoryName = catName;
    state.searchQuery = "";
    if ($("fe-search")) $("fe-search").value = "";
    $("fe-cats").querySelectorAll(".fe-cat").forEach((b) => {
      b.classList.remove("on");
      b.setAttribute("aria-pressed", "false");
    });
    btnEl.classList.add("on");
    btnEl.setAttribute("aria-pressed", "true");
    $("fe-spec-title").textContent = `${catLabel(catId, catName)} — ${t("specs_suffix")}`;
    updateSelectedCategoryBar();
    clearEstimateResults();
    $("fe-sub").value = "";
    $("fe-ftype").value = "";
    await loadFilters(catId, "", "");
  }

  async function loadFilters(catId, subcategory, furnitureType) {
    $("fe-est").disabled = true;
    if ($("fe-filters-loading")) $("fe-filters-loading").hidden = false;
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
    } finally {
      if ($("fe-filters-loading")) $("fe-filters-loading").hidden = true;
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

    for (const dimId of ["fe-w", "fe-d", "fe-h"]) {
      const rawVal = $(dimId) ? $(dimId).value.trim() : "";
      if (rawVal) {
        const num = Number(rawVal);
        if (!Number.isFinite(num) || num <= 0 || num > 1000) {
          showError(t("err_dims_range"));
          return;
        }
      }
    }

    const btn = $("fe-est");
    const loadingEl = $("fe-est-loading");
    const resBlock = $("fe-res");
    const estBanner = $("fe-est-banner");
    btn.disabled = true;
    btn.textContent = t("btn_estimating");
    if (resBlock) resBlock.hidden = true;
    if (loadingEl) loadingEl.hidden = false;

    try {
      const payload = buildPayload();
      const predRes = await fetch("/furniture/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      const predData = await predRes.json();
      if (!predRes.ok) throw new Error(predData.error || t("err_predict"));

      const recRes = await fetch("/furniture/recommend", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          ...payload,
          predicted_price_egp: predData.predicted_price_egp,
          limit: REC_PAGE_SIZE,
          offset: 0,
          sort_by: "match",
        }),
      });
      const recData = await recRes.json();
      if (!recRes.ok) throw new Error(recData.error || t("err_recommend"));

      state.lastEstimate = {
        kind: "estimated",
        categoryId: state.category,
        categoryName: state.categoryName,
        subRaw: payload.furniture_type || payload.subcategory || "",
        matRaw: payload.material || "",
        colRaw: payload.color || "",
        unitPrice: predData.predicted_price_egp,
        rate: predData.exchange_rate_usd_to_egp,
        priceNote: predData.price_note || "",
        imageUrl: `assets/ROEYA_Furniture_Categories/${state.category}.png`,
      };
      state.lastRecommendations = (recData.recommendations || []).slice(0, REC_PAGE_SIZE);
      state.totalMatches = recData.total_matches ?? state.lastRecommendations.length;
      state.hasMore = !!recData.has_more;
      state.lastFallbackUsed = !!recData.fallback_used;

      $("fe-pr").textContent = fmtEGP(predData.predicted_price_egp);
      $("fe-rng").textContent = formatLocalizedPriceNote(predData.exchange_rate_usd_to_egp, predData.price_note);
      const catBannerImg = $("fe-est-cat-img");
      if (catBannerImg) {
        catBannerImg.src = `assets/ROEYA_Furniture_Categories/${state.category}.png`;
        catBannerImg.alt = catLabel(state.category, state.categoryName);
      }
      renderRecommendations();

      if (resBlock) resBlock.hidden = false;
      if (estBanner) {
        estBanner.scrollIntoView({ behavior: "smooth", block: "start" });
      }
    } catch (err) {
      showError(err.message || t("err_predict"));
    } finally {
      if (loadingEl) loadingEl.hidden = true;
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
          limit: REC_PAGE_SIZE,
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

  window.feFitViewport = fitViewport;
  window.applyFeLanguage = applyFeLanguage;

  document.addEventListener("DOMContentLoaded", () => {
    if (!$("fe-cats")) return;
    loadCategories();
    applyFeLanguage();
    setSpecCollapsed(false);

    window.addEventListener("resize", fitViewport);
    window.addEventListener("load", fitViewport);
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(fitViewport);
    }

    const toggleBtn = $("fe-sidebar-toggle");
    const closeBtn = $("fe-sidebar-close");
    const dropdown = $("fe-list");
    const plannerWrap = $("nav-planner-wrap");

    const setPlannerOpen = (open) => {
      if (!dropdown) return;
      dropdown.hidden = !open;
      if (plannerWrap) plannerWrap.classList.toggle("is-open", open);
      if (toggleBtn) toggleBtn.setAttribute("aria-expanded", String(open));
    };

    const togglePlanner = (e) => {
      if (e) e.stopPropagation();
      if (!dropdown) return;
      setPlannerOpen(dropdown.hidden);
    };

    if (toggleBtn) toggleBtn.addEventListener("click", togglePlanner);
    if (closeBtn) closeBtn.addEventListener("click", () => setPlannerOpen(false));

    if ($("fe-tab-specs")) {
      $("fe-tab-specs").addEventListener("click", () => switchTab("specs"));
    }
    if ($("fe-tab-vs")) {
      $("fe-tab-vs").addEventListener("click", () => switchTab("visual"));
    }
    if ($("fe-spec-close")) {
      $("fe-spec-close").addEventListener("click", () => setSpecCollapsed(true));
    }
    if ($("fe-spec-reopen")) {
      $("fe-spec-reopen").addEventListener("click", () => setSpecCollapsed(false));
    }
    if ($("fe-cats-retry")) {
      $("fe-cats-retry").addEventListener("click", loadCategories);
    }

    if (dropdown) {
      dropdown.addEventListener("click", (e) => e.stopPropagation());
    }
    document.addEventListener("click", (e) => {
      if (plannerWrap && !plannerWrap.contains(e.target)) {
        setPlannerOpen(false);
      }
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "Escape") setPlannerOpen(false);
    });

    if ($("fe-search")) {
      $("fe-search").addEventListener("input", (e) => {
        state.searchQuery = e.target.value || "";
        if (state.lastFilters) applyFiltersToDom(state.lastFilters, $("fe-sub").value);
      });
    }

    const specContainer = $("fe-sel");
    if (specContainer) {
      specContainer.addEventListener("change", (e) => {
        if (e.target && e.target.id !== "fe-search") {
          clearEstimateResults();
        }
      });
      specContainer.addEventListener("input", (e) => {
        if (e.target && (e.target.id === "fe-w" || e.target.id === "fe-d" || e.target.id === "fe-h")) {
          clearEstimateResults();
        }
      });
    }

    $("fe-sub").addEventListener("change", () => {
      clearEstimateResults();
      if (state.category) loadFilters(state.category, $("fe-sub").value, "");
    });
    $("fe-ftype").addEventListener("change", () => {
      clearEstimateResults();
      if (state.category) loadFilters(state.category, $("fe-sub").value, $("fe-ftype").value);
    });
    $("fe-est").addEventListener("click", estimateAndRecommend);
    if ($("fe-load-more")) $("fe-load-more").addEventListener("click", loadMoreRecommendations);

    const bindProductGridEvents = (containerEl, sourceListGetter) => {
      if (!containerEl) return;
      containerEl.addEventListener("click", (e) => {
        const addBtn = e.target.closest("button[data-add-rec]");
        if (addBtn) {
          e.stopPropagation();
          addProductToPlanner(sourceListGetter()[parseInt(addBtn.dataset.addRec, 10)]);
          return;
        }
        const viewBtn = e.target.closest("button[data-view-product]");
        if (viewBtn) {
          e.stopPropagation();
          openProductDetails(viewBtn.dataset.viewProduct);
          return;
        }
        const card = e.target.closest(".fe-prod-clickable[data-product-id]");
        if (card) {
          openProductDetails(card.dataset.productId);
        }
      });
      containerEl.addEventListener("keydown", (e) => {
        if (e.key !== "Enter" && e.key !== " ") return;
        if (e.target.closest("button[data-add-rec]")) return;
        const card = e.target.closest(".fe-prod-clickable[data-product-id]");
        if (card) {
          e.preventDefault();
          openProductDetails(card.dataset.productId);
        }
      });
    };

    bindProductGridEvents($("fe-prods"), () => state.lastRecommendations);
    bindProductGridEvents($("fe-vs-prods"), () => state.vsResults);

    if ($("fe-vs-file")) {
      $("fe-vs-file").addEventListener("change", (e) => {
        const file = e.target.files && e.target.files[0];
        if (file) handleVisualFileSelected(file);
      });
    }
    if ($("fe-vs-dropzone")) {
      const dz = $("fe-vs-dropzone");
      dz.addEventListener("click", () => {
        if ($("fe-vs-file")) $("fe-vs-file").click();
      });
      dz.addEventListener("dragover", (e) => {
        e.preventDefault();
        dz.classList.add("is-dragover");
      });
      dz.addEventListener("dragleave", () => dz.classList.remove("is-dragover"));
      dz.addEventListener("drop", (e) => {
        e.preventDefault();
        dz.classList.remove("is-dragover");
        const file = e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files[0];
        if (file) handleVisualFileSelected(file);
      });
    }
    if ($("fe-vs-run")) $("fe-vs-run").addEventListener("click", () => runVisualSearch(false));
    if ($("fe-vs-clear")) $("fe-vs-clear").addEventListener("click", clearVisualSearch);
    if ($("fe-vs-load-more")) $("fe-vs-load-more").addEventListener("click", () => runVisualSearch(true));
    if ($("fe-vs-top-chips")) {
      $("fe-vs-top-chips").addEventListener("click", (e) => {
        const chip = e.target.closest("button[data-vs-class]");
        if (!chip) return;
        state.vsSelectedClass = chip.dataset.vsClass;
        runVisualSearch(false);
      });
    }

    const returnToEstimator = () => {
      if (window.location.hash.startsWith("#product/")) {
        window.history.replaceState(null, "", "#furniture-estimator");
      }
      if (typeof window.showSection === "function") {
        window.showSection("furniture-estimator");
      }
    };
    if ($("pd-back-btn")) {
      $("pd-back-btn").addEventListener("click", returnToEstimator);
    }
    if ($("pd-breadcrumb")) {
      $("pd-breadcrumb").addEventListener("click", (e) => {
        if (e.target.closest("[data-crumb-back]")) returnToEstimator();
      });
    }

    if ($("pd-thumb-strip")) {
      $("pd-thumb-strip").addEventListener("click", (e) => {
        const thumb = e.target.closest("button[data-gallery-idx]");
        if (!thumb) return;
        state.activeGalleryIdx = parseInt(thumb.dataset.galleryIdx, 10) || 0;
        renderProductDetailsPage();
      });
    }
    if ($("pd-img-prev")) {
      $("pd-img-prev").addEventListener("click", () => {
        const len = (state.productDetail && state.productDetail.images && state.productDetail.images.length) || 0;
        if (len <= 1) return;
        state.activeGalleryIdx = (state.activeGalleryIdx - 1 + len) % len;
        renderProductDetailsPage();
      });
    }
    if ($("pd-img-next")) {
      $("pd-img-next").addEventListener("click", () => {
        const len = (state.productDetail && state.productDetail.images && state.productDetail.images.length) || 0;
        if (len <= 1) return;
        state.activeGalleryIdx = (state.activeGalleryIdx + 1) % len;
        renderProductDetailsPage();
      });
    }
    if ($("pd-stage")) {
      $("pd-stage").addEventListener("keydown", (e) => {
        const len = (state.productDetail && state.productDetail.images && state.productDetail.images.length) || 0;
        if (len <= 1) return;
        if (e.key === "ArrowLeft") {
          state.activeGalleryIdx = (state.activeGalleryIdx - 1 + len) % len;
          renderProductDetailsPage();
        } else if (e.key === "ArrowRight") {
          state.activeGalleryIdx = (state.activeGalleryIdx + 1) % len;
          renderProductDetailsPage();
        }
      });
    }
    if ($("pd-add-planner")) {
      $("pd-add-planner").addEventListener("click", () => {
        const v = getActiveProductVariant();
        if (!v) return;
        addProductToPlanner(v);
        const btn = $("pd-add-planner");
        btn.disabled = true;
        btn.textContent = t("pd_added");
        showFeToast(t("pd_added_toast"));
        setTimeout(() => {
          btn.disabled = false;
          btn.textContent = t("add_prod");
        }, 1600);
      });
    }
    if ($("pd-jump-similar")) {
      $("pd-jump-similar").addEventListener("click", (e) => {
        e.preventDefault();
        if ($("pd-similar")) {
          $("pd-similar").scrollIntoView({ behavior: "smooth", block: "start" });
        }
      });
    }
    if ($("pd-sim-more")) {
      $("pd-sim-more").addEventListener("click", () => {
        state.pdSimilarShown = (state.pdSimilarShown || 5) + 5;
        renderSimilarProducts();
      });
    }
    if ($("pd-sim-grid")) {
      $("pd-sim-grid").addEventListener("click", (e) => {
        const addBtn = e.target.closest("button[data-sim-add]");
        if (addBtn) {
          e.stopPropagation();
          const idx = parseInt(addBtn.dataset.simAdd, 10);
          const item = (state.pdSimilar || [])[idx];
          if (item) {
            addProductToPlanner(item);
            addBtn.disabled = true;
            addBtn.textContent = t("pd_added");
            showFeToast(t("pd_added_toast"));
          }
          return;
        }
        const viewBtn = e.target.closest("button[data-sim-view]");
        if (viewBtn) {
          e.stopPropagation();
          openProductDetails(viewBtn.dataset.simView);
          return;
        }
        const card = e.target.closest(".pd-sim-card[data-product-id]");
        if (card) {
          openProductDetails(card.dataset.productId);
        }
      });
    }
    window.addEventListener("popstate", () => {
      const m = window.location.hash.match(/^#product\/(.+)$/);
      if (m) {
        openProductDetails(decodeURIComponent(m[1]), false);
      } else if ($("product-details") && $("product-details").classList.contains("active")) {
        if (typeof window.showSection === "function") {
          window.showSection("furniture-estimator");
        }
      }
    });
    const initProductMatch = window.location.hash.match(/^#product\/(.+)$/);
    if (initProductMatch) {
      openProductDetails(decodeURIComponent(initProductMatch[1]), false);
    } else if (window.location.hash === "#furniture-estimator") {
      if (typeof window.showSection === "function") {
        window.showSection("furniture-estimator");
      }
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

    if ($("fe-reset")) {
      $("fe-reset").addEventListener("click", () => {
        state.items = [];
        state.searchQuery = "";
        if ($("fe-search")) $("fe-search").value = "";
        if ($("fe-qty")) $("fe-qty").value = "1";
        if ($("fe-w")) $("fe-w").value = "";
        if ($("fe-d")) $("fe-d").value = "";
        if ($("fe-h")) $("fe-h").value = "";
        clearEstimateResults();
        if (state.categories.length > 0) {
          const first = state.categories[0];
          const firstBtn = $("fe-cats").querySelector(`.fe-cat[data-id="${first.id}"]`);
          if (firstBtn) selectCategory(first.id, first.name, firstBtn);
        }
        renderItemsList();
      });
    }

    renderItemsList();
    requestAnimationFrame(fitViewport);
  });
})();
