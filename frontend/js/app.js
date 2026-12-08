/* ===================================================
   ROEYA | رؤيــة — script.js
   =================================================== */

/* ============================================================
   TRANSLATION DATA
   ============================================================ */
const translations = {
  en: {
    nav_home: "Home",
    nav_how: "How It Works",
    nav_start: "Start Design",
    nav_results: "Results",
    nav_estimator: "Price Estimator",
    cta_btn: "Start New Design",
    demo_btn: "View Demo Result",
    hero_badge: "✦ AI-Powered Design",
    hero_headline: "AI Interior Design Assistant for Creative Designers",
    hero_sub:
      "Transform client preferences, space details, colors, materials, furniture choices, and visual inspirations into a complete interior design concept with a suggested AI-generated image.",
    badge1: "AI-Powered Design",
    badge2: "Intelligent Style Recognition",
    badge3: "Multimodal Analysis",
    badge4: "Photorealistic Rendering",
    hero_img_placeholder: "Interior Design Preview",
    overlay_label: "Suggested Design Preview",
    style_label: "Style",
    mood_label: "Mood",
    hero_mood: "Warm & Creative",
    palette_label: "Palette",

    how_eyebrow: "From Inspiration to Reality",
    how_title: "How ROEYA Works",
    step1_title: "Define Your Vision",
    step1_desc:
      "Select your project type and upload space photos and visual references to establish your design direction.",
    step2_title: "Intelligent Visual Analysis",
    step2_desc:
      "AI analyzes your images to identify interior styles, materials, lighting, and spatial characteristics.",
    step3_title: "Personalize Your Design",
    step3_desc:
      "Define dimensions, budget, colors, and furniture preferences to combine your requirements with intelligent visual insights.",
    step4_title: "Bring Your Vision to Life",
    step4_desc:
      "Receive a complete design concept, personalized recommendations, a curated color palette, and a photorealistic interior render.",

    types_eyebrow: "Step 1",
    types_title: "Choose Your Project Type",
    types_sub:
      "Select the type of space you want to design so ROEYA can ask the right questions.",
    type_res: "Residential",
    type_res_desc:
      "Homes, apartments, villas, bedrooms, living rooms, kitchens, and family spaces.",
    type_com: "Commercial",
    type_com_desc:
      "Cafés, restaurants, stores, clinics, salons, showrooms, and customer-facing spaces.",
    type_adm: "Administrative",
    type_adm_desc:
      "Offices, meeting rooms, reception areas, workspaces, manager rooms, and training rooms.",
    type_hos: "Hospitality / Tourism",
    type_hos_desc:
      "Hotel rooms, resort lobbies, guest houses, lounges, chalets, and tourism spaces.",
    choose_btn: "Choose this type",

    back_btn: "Back to Project Types",
    generate_btn: "✦ Generate Design Concept",

    basics_title: "Project Basics",
    proj_name: "Project Name",
    space_type: "Space Type",
    select_placeholder: "— Select —",
    sp_bedroom: "Bedroom",
    sp_living: "Living Room",
    sp_kitchen: "Kitchen",
    sp_bathroom: "Bathroom",
    sp_dining: "Dining Room",
    sp_kids: "Kids Room",
    sp_balcony: "Balcony",
    sp_apartment: "Full Apartment",
    sp_villa: "Villa",
    sp_office: "Office Room",
    sp_meeting: "Meeting Room",
    sp_reception: "Reception Area",
    sp_openwork: "Open Workspace",
    sp_manager: "Manager Room",
    sp_training: "Training Room",
    sp_hotel: "Hotel Room",
    sp_lobby: "Resort Lobby",
    sp_guesthouse: "Guest House",
    sp_lounge: "Lounge",
    sp_chalet: "Chalet",
    sp_restaurant_area: "Restaurant Area",

    area_label: "Area (m²)",
    dimensions_label: "Dimensions",
    ceiling_label: "Ceiling Height (m)",
    users_label: "Number of Users",
    condition_label: "Current Condition",
    cond_empty: "Empty Space",
    cond_reno: "Renovation",
    cond_furnished: "Already Furnished",
    cond_construction: "Under Construction",

    style_pref_title: "Style Preferences",
    int_style: "Interior Style",
    style_suggest: "Not sure, suggest one",
    style_bold: "Bold & Creative",
    style_brand: "Brand-focused",
    style_resort: "Resort Style",
    style_modern_luxury: "Modern Luxury",
    style_arabic_luxury: "Arabic Luxury",
    style_tropical: "Tropical",
    style_mediterranean: "Mediterranean",
    style_rustic: "Rustic",
    style_boutique: "Boutique",
    style_other: "Other / Custom Style",
    style_other_sub: "Write your own preferred interior design style",
    rc_color_desc_ph: "Describe your own colors...",
    style_page_title: "Choose a design style",
    style_page_sub: "Pick the look that fits your vision, or describe your own.",
    back_btn: "Back",
    back_to_types: "Back to Project Types",
    upload_step_tag: "Step 2",
    upload_page_title: "Upload Your Images",
    upload_page_desc: "Help ROEYA understand your space and style. Both images are optional — upload one, both, or skip to continue.",
    upload_space_label: "Space Photo",
    upload_space_desc: "Upload a photo of the space you want to redesign. This helps analyse the room layout and existing condition.",
    upload_hint_10mb: "JPG · PNG · WEBP · Max 10 MB",
    btn_choose_photo: "Choose Photo",
    upload_style_label: "Style Reference",
    upload_style_desc: "Upload an image showing a design style you like. ROEYA will use it to match your visual preference.",
    btn_choose_image: "Choose Image",
    upload_logo_label: "Brand / Company Logo",
    upload_optional: "(Optional)",
    upload_logo_slot_desc: "Upload your brand or company logo to inform the design identity and colour palette.",
    upload_hint_svg: "JPG · PNG · WEBP · SVG · Max 10 MB",
    btn_choose_logo: "Choose Logo",
    upload_logo_preview: "Brand Logo",
    btn_replace: "Replace",
    btn_remove: "Remove",
    btn_skip_step: "Skip this step →",
    btn_continue: "Continue →",
    skip_style: "Skip style",
    prog_images: "IMAGES",
    prog_style: "STYLE",
    prog_details: "DETAILS",
    custom_style: "Custom Style Description",
    mood_family: "Family-friendly",
    mood_calm: "Calm",
    mood_cozy: "Cozy",
    mood_serene: "Serene",
    mood_luxury: "Luxury",
    mood_romantic: "Romantic",
    mood_energetic: "Energetic",
    mood_sophisticated: "Sophisticated",
    hos_mood_romantic: "Romantic",
    hos_mood_energetic: "Energetic",
    hos_mood_serene: "Serene",
    hos_mood_sophisticated: "Sophisticated",
    hos_mood_rustic_warm: "Rustic & Warm",
    hos_mood_playful: "Playful",

    colors_title: "Colors",
    pref_colors: "Preferred Colors",
    avoid_colors: "Colors to Avoid",

    materials_title: "Materials",
    mat_wood: "Wood",
    mat_marble: "Marble",
    mat_glass: "Glass",
    mat_metal: "Metal",
    mat_concrete: "Concrete",
    mat_fabric: "Fabric",
    mat_leather: "Leather",
    mat_velvet: "Velvet",
    mat_ceramic: "Ceramic",
    mat_stone: "Natural Stone",
    mat_rattan: "Rattan",
    mat_mirror: "Mirror",

    furniture_title: "Furniture",
    furniture_req: "Furniture Requirements",
    furniture_placeholder:
      "Example: one bed only, small desk near the window, large wardrobe, no TV unit.",

    lighting_title: "Lighting",
    light_purpose: "Main Lighting Purpose",
    light_purpose_ph: "— Select purpose —",
    light_functional: "Functional Lighting",
    light_mood: "Mood Lighting",
    light_decorative: "Decorative Lighting",
    light_display: "Display Lighting",
    light_relaxing: "Relaxing Lighting",
    light_work: "Work-focused Lighting",
    light_natural: "Natural Light",
    light_natural_ph: "— Select natural light —",
    light_strong: "Strong Natural Light",
    light_medium: "Medium Natural Light",
    light_weak: "Weak Natural Light",
    light_none: "No Natural Light",
    light_temp: "Preferred Lighting Temperature",
    light_temp_ph: "— Select temperature —",
    light_warm: "Warm Lighting",
    light_neutral: "Neutral Lighting",
    light_cool: "Cool White Lighting",
    light_fixtures: "Lighting Fixtures",
    light_fixture_note: "Choose only the fixtures suitable for the space.",
    light_led: "Hidden LED Lighting",
    light_spot: "Spotlights",
    light_pendant: "Pendant Lights",
    light_chandelier: "Chandeliers",
    light_sconce: "Wall Sconces",
    light_floor: "Floor Lamps",
    light_table: "Table Lamps",
    light_track: "Track Lighting",
    light_hint:
      "ROEYA will recommend the most suitable lighting combination based on the space type and mood.",

    inspiration_title: "Personal Inspiration",
    inspiration_label: "Describe Inspiration",
    uploads_title: "Reference Images",
    upload_room: "Room Image",
    upload_room_desc: "Upload current state of the space",
    upload_inspo: "Inspiration Image",
    upload_inspo_desc: "Share visual references or style examples",
    upload_mood: "Moodboard",
    upload_mood_desc: "Upload a compiled moodboard if available",
    upload_logo: "Brand Logo",
    upload_logo_desc: "Upload your brand logo or visual identity",
    upload_ref: "Reference Design",
    upload_ref_desc: "Upload reference spaces you admire",
    upload_logo_co: "Company Logo",
    upload_logo_co_desc: "Upload your company logo or brand guide",
    choose_image: "Choose Image",
    upload_note: "Image analysis will be connected later.",

    res_style_banner_title: "Design Style",
    res_style_banner_set: "Selected style:",
    res_style_banner_detected: "Detected from your image:",
    res_style_banner_none: "No style selected yet.",
    res_style_banner_change: "Change style",
    res_style_banner_pick: "Pick a style",
    res_style_dropdown_label: "Choose a style",
    res_additional_style_notes: "Additional Style Notes",
    res_additional_style_notes_ph: "Describe any specific details, references, or personal touches to refine the style...",
    res_num_residents: "Number of Residents / Occupants",
    res_wet_areas_label: "Included Spaces",
    res_wet_areas_hint: "Select the additional spaces included in this project.",
    res_includes_kitchen: "Kitchen",
    res_includes_bathroom: "Bathroom(s)",

    business_type: "Business Type",
    brand_name: "Brand Name",
    brand_colors: "Brand Colors",
    target_customers: "Target Customers",
    com_capacity_label: "Expected Capacity / Daily Footfall",
    com_capacity_ph: "e.g. 40 seats, 200 visitors/day",
    com_brand_colors_title: "Brand & Colors",
    com_brand_colors_hint: "Brand colors anchor the design palette. Add preferred and avoided colors below to refine the direction.",
    com_avoid_colors_ph: "e.g. Neon, Heavy black",
    com_pref_colors_ph: "e.g. Dark green, cream, gold",
    style_rustic_warm: "Rustic / Warm",
    zones_title: "Required Zones",
    zone_reception: "Reception",
    zone_waiting: "Waiting Area",
    zone_display: "Display Area",
    zone_seating: "Seating Area",
    zone_cashier: "Cashier",
    zone_storage: "Storage",
    zone_photo: "Photo Spot",
    zone_photo_note: "Useful for social media content",
    zone_desks: "Desks",
    zone_meeting: "Meeting Table",
    zone_waiting_seats: "Waiting Seats",
    zone_presentation: "Presentation / AV Area",
    zone_coffee: "Coffee Corner",

    company_label: "Company / Organization",
    employees_label: "Number of Employees / Users",
    adm_style_mood_title: "Office Style & Mood",
    adm_office_style_label: "Office Style",
    adm_office_mood_label: "Office Mood",
    adm_colors_hint: "Align with your company's brand colors where possible. If you uploaded a company logo, ROEYA will use it to inform the color palette.",
    mat_acoustic: "Acoustic Panels",
    work_style_title: "Work Style",
    work_style_label: "Office Style",

    guest_type: "Target Guest Type",
    guest_business: "Business Travelers",
    guest_luxury: "Luxury Guests",

    notes_title: "Additional Notes",

    res_form_title: "Residential Design Details",
    res_form_sub: "Tell ROEYA about the home space you want to design.",
    com_form_title: "Commercial Design Details",
    com_form_sub: "Tell ROEYA about your commercial space requirements.",
    adm_form_title: "Administrative Design Details",
    adm_form_sub: "Tell ROEYA about your workspace requirements.",
    hos_form_title: "Hospitality / Tourism Design Details",
    hos_form_sub: "Tell ROEYA about your hospitality space requirements.",

    results_eyebrow: "Design Concept Ready",
    results_title: "Generated Design Concept",
    result_img_label: "Suggested AI Design Image",
    result_img_note: "Image generation will appear here after API integration.",
    design_summary: "Design Summary",
    sum_type: "Project Type",
    sum_style: "Style Direction",
    sum_mood: "Mood",
    sum_mood_val: "Calm, warm, functional",
    sum_palette: "Color Palette",
    sum_materials: "Materials",
    sum_materials_val: "Natural wood · Linen · Matte ceramic",
    sum_lighting: "Lighting",
    sum_lighting_val: "Warm hidden LED + Pendant lights",
    sum_furniture: "Furniture",
    sum_furniture_val: "One bed · Compact desk · Large wardrobe",
    res_brief_title: "Design Brief",
    res_brief_body:
      "The space will be designed with a calm modern direction, focusing on functionality, visual harmony, warm lighting, and materials that match the client's lifestyle and preferences.",
    res_palette_title: "Color Palette",
    res_materials_title: "Materials",
    res_materials_list: null,
    res_furniture_title: "Furniture Suggestions",
    res_furniture_list: null,
    res_lighting_title: "Lighting Suggestions",
    res_lighting_list: null,
    res_prompt_title: "Image Generation Prompt",
    res_prompt_body:
      "Create a realistic interior design render of a calm Japandi-style bedroom. Natural oak wood flooring, linen curtains, warm hidden LED ceiling coves, a low platform bed, compact floating desk near the window, integrated wardrobe with brushed brass handles. Color palette: beige, off-white, warm wood tones, olive green accents. Soft warm 2700K lighting. Photorealistic, professional interior photography style.",
    copy_btn: "Copy Prompt",
    edit_btn: "Edit Requirements",
    new_design_btn: "+ Start New Design",
    regenerate_btn: "↻ Regenerate",
    download_img_btn: "↓ Download Image",
    pdf_btn: "Download Concept PDF",
    footer_tagline:
      "AI-powered interior design assistant for creative professionals.",
    footer_copy:
      "© 2025 ROEYA. Built for interior designers, decor engineers & architects.",

    // ── Redesigned residential form keys ──
    rc_space_title: "Space Details",
    rc_area_range: "Approximate Area",
    rc_not_sure: "Not sure",
    rc_more_space_details: "More space details (optional)",
    rc_colors_mood_title: "Colors & Mood",
    rc_colors_mood_sub: "Choose a color palette, then specify the mood you want in the space.",
    rc_preview_badge_hint: "Select a palette to show preview",
    rc_no_palette_yet: "No palette selected yet",
    rc_preview_desc: "Approximate preview — the designer determines the final colors.",
    rc_or: "or",
    rc_color_palette_label: "Color Palette",
    rc_suggest_colors: "✦ Suggest for me",
    rc_use_ref_colors: "Use reference image colors",
    rc_avoid_colors_toggle: "Colors to avoid (optional)",
    color_red: "Red",
    color_black: "Black",
    color_neon: "Neon",
    color_pink: "Pink",
    color_orange: "Orange",
    color_purple: "Purple",
    color_yellow: "Yellow",
    rc_furniture_materials_title: "Furniture & Materials",
    rc_must_have_items: "Must-have items",
    rc_furniture_hint: "Select items you need. Unselected items won't be excluded, just not prioritized.",
    rc_suggest_furniture: "✦ Suggest for me",
    rc_suggest_materials: "✦ Suggest for me",
    rc_other: "+ Other",
    rc_furniture_other_ph: "e.g. reading nook, shoe rack",
    rc_furniture_fixtures_label: "Which furniture and fixtures would you like?",
    rc_furniture_fixtures_ph: "Select items…",
    rc_materials_title: "Materials",
    rc_light_tone: "Lighting Tone",
    rc_advanced_lighting: "Fixture preferences (optional)",
    rc_additional_prefs_title: "Additional Preferences",
    rc_pref_storage: "Extra storage",
    rc_pref_keep_furniture: "Keep existing furniture",
    rc_pref_child: "Child-friendly",
    rc_pref_pet: "Pet-friendly",
    rc_pref_smart: "Smart home ready",
    rc_pref_light: "Maximize natural light",
    rc_pref_open: "Open layout",
    rc_pref_tv: "TV / Entertainment area",
    rc_other_requests: "Anything else? (optional)",
    rc_other_requests_ph: "e.g. hotel-style bedroom, Turkish series interiors",

    // ── Commercial compact form keys ──
    com_sp_cafe: "Café",
    com_sp_restaurant: "Restaurant",
    com_sp_retail: "Retail / Clothing Store",
    com_sp_salon: "Beauty Salon",
    com_sp_clinic: "Clinic",
    com_sp_showroom: "Showroom",
    com_sp_pharmacy: "Pharmacy",
    com_sp_bookstore: "Bookstore",
    com_sp_gym: "Gym / Fitness",
    com_sp_other: "Other",
    com_equipment_label: "Key furniture & equipment needed",
    com_equipment_ph: "Select items…",
    com_equipment_other_ph: "e.g. reception counter, kiosk",
    com_use_logo_colors: "Use brand logo colors",
    com_brand_colors_label: "Brand Colors",
    com_brand_colors_ph: "e.g. Dark green, cream, gold",
    com_mood_premium: "Premium",
    com_mood_friendly: "Friendly",
    com_mood_youthful: "Youthful",
    com_mood_professional: "Professional",
    com_light_neon_sign: "Neon / LED Sign",
    com_pref_outdoor: "Outdoor / Terrace area",
    com_pref_drive: "Drive-through window",
    com_pref_open_kitchen: "Open kitchen / visible prep",
    com_pref_vip: "Private VIP section",
    com_pref_kids: "Kids corner",
    com_pref_photo: "Photo / social media spot",
    com_pref_access: "Accessibility friendly",
    com_other_requests_ph: "e.g. Tokyo café vibes, industrial chic, traditional Arabic touches",
    com_form_sub: "Tell ROEYA about your commercial space and brand requirements.",

    // ── Administrative compact form keys ──
    adm_space_type_label: "Office / Workspace Type",
    adm_sp_private: "Private Office",
    adm_sp_open: "Open Workspace",
    adm_sp_meeting: "Meeting Room",
    adm_sp_reception: "Reception Area",
    adm_sp_manager: "Manager / Executive Office",
    adm_sp_training: "Training Room",
    adm_sp_cowork: "Co-working Space",
    adm_sp_floor: "Full Office Floor",
    adm_sp_other: "Other",
    adm_equipment_label: "Furniture & Equipment Needed",
    adm_equipment_ph: "Select items…",
    adm_equipment_other_ph: "e.g. acoustic pod, standing desk",
    adm_zones_label: "Required Zones",
    adm_capacity_label: "Number of Users",
    adm_capacity_employees: "Employees",
    adm_capacity_seats: "Seats / Attendees",
    adm_company_ph: "e.g. TechCorp LLC",
    adm_colors_mood_sub: "Choose a palette that reflects your corporate identity, then set the workspace mood.",
    adm_use_logo_colors: "Use company logo colors",
    adm_color_desc_ph: "Describe corporate colors or preferences…",
    adm_mood_professional: "Professional",
    adm_mood_calm: "Calm & Focused",
    adm_mood_energetic: "Energetic",
    adm_mood_inspiring: "Inspiring",
    adm_mood_premium: "Premium",
    adm_mood_collaborative: "Collaborative",
    adm_light_presentation: "Presentation / AV",
    adm_light_linear: "Linear LED",
    mat_carpet: "Carpet",
    adm_pref_pods: "Private meeting pods",
    adm_pref_collab: "Open collaboration area",
    adm_pref_sound: "Sound-proofing",
    adm_pref_branding: "Branding / signage wall",
    adm_pref_prayer: "Prayer room",
    adm_pref_pantry: "Pantry / kitchenette",
    adm_pref_standing: "Standing desks",
    adm_other_requests_ph: "e.g. biophilic design, industrial chic, Saudi heritage touches",

    // ── Hospitality compact form keys ──
    hos_space_type_label: "Space Type",
    hos_sp_hotel_room: "Hotel Room",
    hos_sp_suite: "Hotel Suite",
    hos_sp_villa: "Resort Villa",
    hos_sp_chalet: "Chalet",
    hos_sp_lobby: "Hotel Lobby",
    hos_sp_lounge: "Guest Lounge",
    hos_sp_restaurant: "Restaurant / F&B Area",
    hos_sp_spa: "Spa / Wellness Area",
    hos_sp_pool: "Pool Area",
    hos_sp_other: "Other",
    hos_tier_label: "Property Tier",
    hos_tier_budget: "Budget / Economy",
    hos_tier_mid: "Mid-range",
    hos_tier_upscale: "Upscale (4-star)",
    hos_tier_luxury: "Luxury (5-star)",
    hos_tier_ultra: "Ultra Luxury / Boutique",
    hos_guest_families: "Families",
    hos_guest_couples: "Couples",
    hos_guest_tourists: "Tourists",
    hos_guest_groups: "Groups / Events",
    hos_capacity_guests: "Number of Guests",
    hos_capacity_seats: "Seats / Covers",
    hos_fixtures_label: "Furniture & Fixtures Needed",
    hos_fixtures_ph: "Select items…",
    hos_fixtures_other_ph: "e.g. private plunge pool, outdoor terrace",
    hos_amenities_label: "Key Amenities / Zones",
    hos_colors_mood_sub: "Select a palette that sets the right atmosphere for your guests, then pick the mood.",
    hos_use_logo_colors: "Use brand logo colors",
    hos_color_desc_ph: "Describe the atmosphere colors you envision…",
    hos_mood_luxurious: "Luxurious",
    hos_mood_tropical: "Tropical",
    hos_mat_brass: "Brass / Gold",
    hos_light_dining: "Dining / Ambient",
    hos_light_outdoor: "Outdoor / Pool",
    hos_pref_balcony: "Private balcony / terrace",
    hos_pref_jacuzzi: "Jacuzzi / hot tub",
    hos_pref_view: "Ocean / view window",
    hos_pref_prayer: "Prayer area",
    hos_pref_dining: "In-room dining setup",
    hos_pref_wellness: "Wellness / fitness area",
    hos_pref_family: "Family-friendly layout",
    hos_other_requests_ph: "e.g. overwater bungalow feel, Saudi heritage touches, boutique Moroccan riad",
  },

  ar: {    nav_home: "الرئيسية",
    nav_how: "كيف يعمل",
    nav_start: "ابدأ التصميم",
    nav_results: "النتائج",
    nav_estimator: "تقدير الأسعار",
    cta_btn: "ابدأ تصميم جديد",
    demo_btn: "عرض نتيجة تجريبية",
    hero_badge: "✦ مدعوم بالذكاء الاصطناعي",
    hero_headline: "مساعد ذكي لمهندسي الديكور والتصميم الداخلي",
    hero_sub:
      "حوّل تفاصيل المكان وذوق العميل والألوان والخامات والصور المرجعية إلى تصور تصميمي كامل وصورة مقترحة للتصميم.",
    badge1: "تصميم بالذكاء الاصطناعي",
    badge2: "التعرّف الذكي على الستايل",
    badge3: "تحليل متعدد الوسائط",
    badge4: "تصميمات واقعية",
    hero_img_placeholder: "معاينة التصميم الداخلي",
    overlay_label: "معاينة التصميم المقترح",
    style_label: "الأسلوب",
    mood_label: "الجو العام",
    hero_mood: "دافئ وإبداعي",
    palette_label: "لوحة الألوان",

    how_eyebrow: "من الإلهام إلى الواقع",
    how_title: "كيف تعمل رؤية؟",
    step1_title: "حدد رؤيتك",
    step1_desc:
      "اختر نوع المشروع وأضف صور المساحة والإلهام البصري لتحديد اتجاه التصميم.",
    step2_title: "التحليل البصري الذكي",
    step2_desc:
      "يحلل الذكاء الاصطناعي الصور ويتعرف على أنماط التصميم والخامات والإضاءة وخصائص المساحة.",
    step3_title: "خصص تفاصيل التصميم",
    step3_desc:
      "حدد الأبعاد والميزانية والألوان والأثاث، لدمج متطلباتك مع نتائج التحليل الذكي.",
    step4_title: "حوّل رؤيتك إلى واقع",
    step4_desc:
      "احصل على تصور تصميمي متكامل، وتوصيات مخصصة، ولوحة ألوان، وتصميم بصري واقعي.",

    types_eyebrow: "الخطوة الأولى",
    types_title: "اختر نوع مشروعك",
    types_sub:
      "حدد نوع المساحة التي تريد تصميمها حتى تطرح رؤيــة الأسئلة المناسبة.",
    type_res: "منزل",
    type_res_desc: "منازل وشقق وفلل وغرف نوم وغرف معيشة ومطابخ ومساحات عائلية.",
    type_com: "مكان تجاري",
    type_com_desc:
      "مقاهٍ ومطاعم ومحلات وعيادات وصالونات ومعارض ومساحات للعملاء.",
    type_adm: "مكان إداري",
    type_adm_desc:
      "مكاتب وغرف اجتماعات ومناطق استقبال ومساحات عمل وغرف مديرين وقاعات تدريب.",
    type_hos: "مكان سياحي / فندقي",
    type_hos_desc:
      "غرف فندقية وردهات منتجعات وبيوت ضيافة وصالات استرخاء وشاليهات ومساحات سياحية.",
    choose_btn: "اختر هذا النوع",

    back_btn: "العودة إلى أنواع المشاريع",
    generate_btn: "✦ ولّد مفهوم التصميم",

    basics_title: "أساسيات المشروع",
    proj_name: "اسم المشروع",
    space_type: "نوع المساحة",
    select_placeholder: "— اختر —",
    sp_bedroom: "غرفة نوم",
    sp_living: "غرفة معيشة",
    sp_kitchen: "مطبخ",
    sp_bathroom: "حمام",
    sp_dining: "غرفة طعام",
    sp_kids: "غرفة أطفال",
    sp_balcony: "شرفة",
    sp_apartment: "شقة كاملة",
    sp_villa: "فيلا",
    sp_office: "غرفة مكتب",
    sp_meeting: "غرفة اجتماعات",
    sp_reception: "منطقة الاستقبال",
    sp_openwork: "مساحة عمل مفتوحة",
    sp_manager: "غرفة المدير",
    sp_training: "قاعة تدريب",
    sp_hotel: "غرفة فندقية",
    sp_lobby: "ردهة منتجع",
    sp_guesthouse: "بيت ضيافة",
    sp_lounge: "صالة استرخاء",
    sp_chalet: "شاليه",
    sp_restaurant_area: "منطقة مطعم",

    area_label: "المساحة (م²)",
    dimensions_label: "الأبعاد",
    ceiling_label: "ارتفاع السقف (م)",
    users_label: "عدد المستخدمين",
    condition_label: "الحالة الحالية",
    cond_empty: "مساحة فارغة",
    cond_reno: "تجديد",
    cond_furnished: "مفروش بالفعل",
    cond_construction: "قيد الإنشاء",

    style_pref_title: "تفضيلات الأسلوب",
    int_style: "أسلوب التصميم الداخلي",
    style_suggest: "غير متأكد، اقترح لي",
    style_bold: "جريء وإبداعي",
    style_brand: "مرتكز على الهوية",
    style_resort: "أسلوب المنتجع",
    style_modern_luxury: "فاخر عصري",
    style_arabic_luxury: "فاخر عربي",
    style_tropical: "استوائي",
    style_mediterranean: "متوسطي",
    style_rustic: "ريفي",
    style_boutique: "بوتيك",
    style_other: "أخرى / مخصص",
    style_other_sub: "اكتب نمط التصميم الداخلي الذي تفضله",
    rc_color_desc_ph: "صف ألوانك الخاصة...",
    style_page_title: "اختر أسلوب التصميم",
    style_page_sub: "اختر الشكل الذي يناسب رؤيتك، أو صف أسلوبك بنفسك.",
    back_btn: "رجوع",
    back_to_types: "العودة إلى أنواع المشاريع",
    upload_step_tag: "الخطوة 2",
    upload_page_title: "ارفع صورك",
    upload_page_desc: "ساعد «رُؤية» في فهم مساحتك وأسلوبك المفضل. كلا الصورتين اختياريتان — يمكنك رفع واحدة، كلتيهما، أو التخطي للمتابعة.",
    upload_space_label: "صورة المكان",
    upload_space_desc: "ارفع صورة للمكان الذي ترغب في إعادة تصميمه. يساعد هذا في تحليل تخطيط الغرفة وحالتها الحالية.",
    upload_hint_10mb: "JPG · PNG · WEBP · الحد الأقصى 10 ميجابايت",
    btn_choose_photo: "اختر صورة",
    upload_style_label: "النمط المرجعي",
    upload_style_desc: "ارفع صورة توضح أسلوب التصميم الذي تفضله. ستستخدمها «رُؤية» لمطابقة ذوقك البصري.",
    btn_choose_image: "اختر صورة",
    upload_logo_label: "شعار العلامة التجارية / الشركة",
    upload_optional: "(اختياري)",
    upload_logo_slot_desc: "ارفع شعار علامتك التجارية أو شركتك لتوجيه الهوية التصميمية ولوحة الألوان.",
    upload_hint_svg: "JPG · PNG · WEBP · SVG · الحد الأقصى 10 ميجابايت",
    btn_choose_logo: "اختر الشعار",
    upload_logo_preview: "شعار العلامة التجارية",
    btn_replace: "استبدال",
    btn_remove: "حذف",
    btn_skip_step: "تخطي هذه الخطوة ←",
    btn_continue: "متابعة ←",
    skip_style: "تخطي النمط",
    prog_images: "الصور",
    prog_style: "الأسلوب",
    prog_details: "التفاصيل",
    custom_style: "وصف الأسلوب المخصص",
    mood_family: "مناسب للعائلة",
    mood_calm: "هادئ",
    mood_cozy: "مريح ودافئ",
    mood_serene: "رائق",
    mood_luxury: "فاخر",
    mood_romantic: "رومانسي",
    mood_energetic: "حيوي",
    mood_sophisticated: "راقٍ",
    hos_mood_romantic: "رومانسي",
    hos_mood_energetic: "حيوي ونشيط",
    hos_mood_serene: "هادئ ومسالم",
    hos_mood_sophisticated: "راقٍ ومتطور",
    hos_mood_rustic_warm: "ريفي ودافئ",
    hos_mood_playful: "مرح",

    colors_title: "الألوان",
    pref_colors: "الألوان المفضلة",
    avoid_colors: "ألوان يجب تجنبها",

    materials_title: "الخامات",
    mat_wood: "خشب",
    mat_marble: "رخام",
    mat_glass: "زجاج",
    mat_metal: "معدن",
    mat_concrete: "خرسانة",
    mat_fabric: "قماش",
    mat_leather: "جلد",
    mat_velvet: "مخمل",
    mat_ceramic: "سيراميك",
    mat_stone: "حجر طبيعي",
    mat_rattan: "روطان",
    mat_mirror: "مرايا",

    furniture_title: "الأثاث",
    furniture_req: "متطلبات الأثاث",
    furniture_placeholder:
      "مثال: سرير واحد فقط، مكتب صغير بالقرب من النافذة، خزانة كبيرة، بدون وحدة تلفزيون.",

    lighting_title: "الإضاءة",
    light_purpose: "الغرض الأساسي من الإضاءة",
    light_purpose_ph: "— اختر الغرض —",
    light_functional: "إضاءة وظيفية",
    light_mood: "إضاءة للأجواء",
    light_decorative: "إضاءة زخرفية",
    light_display: "إضاءة عرض",
    light_relaxing: "إضاءة للاسترخاء",
    light_work: "إضاءة للعمل",
    light_natural: "الضوء الطبيعي",
    light_natural_ph: "— اختر مستوى الضوء الطبيعي —",
    light_strong: "ضوء طبيعي قوي",
    light_medium: "ضوء طبيعي متوسط",
    light_weak: "ضوء طبيعي ضعيف",
    light_none: "لا يوجد ضوء طبيعي",
    light_temp: "درجة حرارة الإضاءة المفضلة",
    light_temp_ph: "— اختر درجة الحرارة —",
    light_warm: "إضاءة دافئة",
    light_neutral: "إضاءة محايدة",
    light_cool: "إضاءة بيضاء باردة",
    light_fixtures: "تجهيزات الإضاءة",
    light_fixture_note: "اختر فقط التجهيزات المناسبة للمساحة.",
    light_led: "إضاءة LED مخفية",
    light_spot: "سبوتات",
    light_pendant: "إضاءة معلقة",
    light_chandelier: "ثريات",
    light_sconce: "أباجورات جدارية",
    light_floor: "مصابيح أرضية",
    light_table: "مصابيح طاولة",
    light_track: "إضاءة مسارات",
    light_hint:
      "ستوصي رؤيــة بأنسب مجموعة إضاءة بناءً على نوع المساحة والأجواء المطلوبة.",

    inspiration_title: "الإلهام الشخصي",
    inspiration_label: "صف الإلهام",
    uploads_title: "الصور المرجعية",
    upload_room: "صورة الغرفة",
    upload_room_desc: "حمّل الحالة الحالية للمساحة",
    upload_inspo: "صورة الإلهام",
    upload_inspo_desc: "شارك مراجع بصرية أو أمثلة أسلوب",
    upload_mood: "لوحة المزاج",
    upload_mood_desc: "حمّل لوحة مزاجية جاهزة إن وجدت",
    upload_logo: "شعار العلامة التجارية",
    upload_logo_desc: "حمّل شعار علامتك أو هويتك البصرية",
    upload_ref: "تصميم مرجعي",
    upload_ref_desc: "حمّل مساحات مرجعية تعجبك",
    upload_logo_co: "شعار الشركة",
    upload_logo_co_desc: "حمّل شعار شركتك أو دليل الهوية",
    choose_image: "اختر صورة",
    upload_note: "سيتم ربط تحليل الصور لاحقاً.",

    res_style_banner_title: "أسلوب التصميم",
    res_style_banner_set: "الأسلوب المختار:",
    res_style_banner_detected: "مكتشف من صورتك:",
    res_style_banner_none: "لم يُحدد أسلوب بعد.",
    res_style_banner_change: "تغيير الأسلوب",
    res_style_banner_pick: "اختر أسلوباً",
    res_style_dropdown_label: "اختر أسلوباً",
    res_additional_style_notes: "ملاحظات إضافية على الأسلوب",
    res_additional_style_notes_ph: "أضف تفاصيل أو مراجع أو لمسات شخصية لتحسين الأسلوب...",
    res_num_residents: "عدد السكان / المستخدمين",
    res_wet_areas_label: "المساحات المشمولة",
    res_wet_areas_hint: "حدد المساحات الإضافية المدرجة في هذا المشروع.",
    res_includes_kitchen: "مطبخ",
    res_includes_bathroom: "حمام / حمامات",

    business_type: "نوع النشاط التجاري",
    brand_name: "اسم العلامة التجارية",
    brand_colors: "ألوان العلامة التجارية",
    target_customers: "الفئة المستهدفة",
    com_capacity_label: "الطاقة الاستيعابية / الزيارات اليومية المتوقعة",
    com_capacity_ph: "مثال: ٤٠ مقعداً، ٢٠٠ زيارة يومياً",
    com_brand_colors_title: "الهوية والألوان",
    com_brand_colors_hint: "تُشكّل ألوان العلامة التجارية أساس لوحة الألوان. أضف الألوان المفضلة والمراد تجنبها لضبط التوجه.",
    com_avoid_colors_ph: "مثال: ألوان نيون، أسود ثقيل",
    com_pref_colors_ph: "مثال: أخضر غامق، كريم، ذهبي",
    style_rustic_warm: "ريفي / دافئ",
    zones_title: "المناطق المطلوبة",
    zone_reception: "استقبال",
    zone_waiting: "منطقة انتظار",
    zone_display: "منطقة عرض",
    zone_seating: "منطقة جلوس",
    zone_cashier: "كاشير",
    zone_storage: "تخزين",
    zone_photo: "منطقة تصوير",
    zone_photo_note: "مفيدة لمحتوى وسائل التواصل الاجتماعي",
    zone_desks: "مكاتب",
    zone_meeting: "طاولة اجتماعات",
    zone_waiting_seats: "مقاعد انتظار",
    zone_presentation: "منطقة العرض / الوسائط",
    zone_coffee: "ركن القهوة",

    company_label: "الشركة / المؤسسة",
    employees_label: "عدد الموظفين / المستخدمين",
    adm_style_mood_title: "أسلوب المكتب والأجواء",
    adm_office_style_label: "أسلوب المكتب",
    adm_office_mood_label: "الجو العام للمكتب",
    adm_colors_hint: "يُنصح بمواءمة الألوان مع هوية الشركة. إذا قمت برفع شعار الشركة، ستستخدمه رؤيــة لاقتراح لوحة الألوان.",
    mat_acoustic: "ألواح صوتية",
    work_style_title: "أسلوب العمل",
    work_style_label: "أسلوب المكتب",

    guest_type: "نوع الضيوف المستهدفين",
    guest_business: "رجال أعمال",
    guest_luxury: "ضيوف فاخرون",

    notes_title: "ملاحظات إضافية",

    res_form_title: "تفاصيل التصميم السكني",
    res_form_sub: "أخبر رؤيــة عن المساحة السكنية التي تريد تصميمها.",
    com_form_title: "تفاصيل التصميم التجاري",
    com_form_sub: "أخبر رؤيــة عن متطلبات مساحتك التجارية.",
    adm_form_title: "تفاصيل التصميم الإداري",
    adm_form_sub: "أخبر رؤيــة عن متطلبات مساحة عملك.",
    hos_form_title: "تفاصيل التصميم الفندقي / السياحي",
    hos_form_sub: "أخبر رؤيــة عن متطلبات مساحتك الفندقية.",

    results_eyebrow: "مفهوم التصميم جاهز",
    results_title: "مفهوم التصميم المولّد",
    result_img_label: "الصورة المقترحة للتصميم",
    result_img_note: "ستظهر الصورة هنا بعد ربط الـ API.",
    design_summary: "ملخص التصميم",
    sum_type: "نوع المشروع",
    sum_style: "توجه الأسلوب",
    sum_mood: "الجو العام",
    sum_mood_val: "هادئ، دافئ، وظيفي",
    sum_palette: "لوحة الألوان",
    sum_materials: "الخامات",
    sum_materials_val: "خشب طبيعي · كتان · سيراميك غير لامع",
    sum_lighting: "الإضاءة",
    sum_lighting_val: "LED مخفية دافئة + إضاءة معلقة",
    sum_furniture: "الأثاث",
    sum_furniture_val: "سرير · مكتب صغير · خزانة كبيرة",
    res_brief_title: "ملخص التصميم",
    res_brief_body:
      "ستُصمَّم المساحة بتوجه عصري هادئ يركز على الوظيفية والتناسق البصري والإضاءة الدافئة والخامات التي تتناسب مع أسلوب حياة العميل وتفضيلاته.",
    res_palette_title: "لوحة الألوان",
    res_materials_title: "الخامات",
    res_materials_list: null,
    res_furniture_title: "مقترحات الأثاث",
    res_furniture_list: null,
    res_lighting_title: "مقترحات الإضاءة",
    res_lighting_list: null,
    res_prompt_title: "برومبت توليد الصورة",
    res_prompt_body:
      "أنشئ تصيير واقعي لغرفة نوم بأسلوب Japandi الهادئ. أرضية خشب بلوط طبيعي، ستائر كتان، أسقف LED مخفية دافئة، سرير منخفض، مكتب عائم صغير بالقرب من النافذة، خزانة مدمجة بمقابض نحاسية. لوحة ألوان: بيج، أبيض مائل، أخشاب دافئة، لمسات زيتي. إضاءة دافئة ناعمة 2700 كلفن. أسلوب تصوير داخلي فوتوريالستيك احترافي.",
    copy_btn: "نسخ البرومبت",
    edit_btn: "تعديل المتطلبات",
    new_design_btn: "+ ابدأ تصميم جديد",
    regenerate_btn: "↻ إعادة التوليد",
    download_img_btn: "↓ تحميل الصورة",
    pdf_btn: "تحميل ملف PDF",
    footer_tagline: "مساعد ذكي للتصميم الداخلي للمصممين المحترفين.",
    footer_copy: "© 2025 رؤيــة. مصمم لمهندسي الديكور والمعماريين.",

    // ── Redesigned residential form keys ──
    rc_space_title: "تفاصيل المساحة",
    rc_area_range: "المساحة التقريبية",
    rc_not_sure: "غير متأكد",
    rc_more_space_details: "تفاصيل إضافية للمساحة (اختياري)",
    rc_colors_mood_title: "الألوان والأجواء",
    rc_colors_mood_sub: "اختر لوحة ألوان، ثم حدّد الإحساس الذي تريده في المكان.",
    rc_preview_badge_hint: "اختر لوحة لتظهر المعاينة",
    rc_no_palette_yet: "لم تُختر لوحة بعد",
    rc_preview_desc: "معاينة تقريبية — يحدد المصمم الألوان النهائية.",
    rc_or: "أو",
    rc_color_palette_label: "لوحة الألوان",
    rc_suggest_colors: "✦ اقترح لي",
    rc_use_ref_colors: "استخدم ألوان الصورة المرجعية",
    rc_avoid_colors_toggle: "ألوان يجب تجنبها (اختياري)",
    color_red: "أحمر",
    color_black: "أسود",
    color_neon: "نيون",
    color_pink: "وردي",
    color_orange: "برتقالي",
    color_purple: "بنفسجي",
    color_yellow: "أصفر",
    rc_furniture_materials_title: "الأثاث والخامات",
    rc_must_have_items: "العناصر الأساسية",
    rc_furniture_hint: "اختر العناصر المطلوبة. العناصر غير المحددة لن تُستبعد، فقط لن تكون أولوية.",
    rc_suggest_furniture: "✦ اقترح لي",
    rc_suggest_materials: "✦ اقترح لي",
    rc_other: "+ أخرى",
    rc_furniture_other_ph: "مثال: ركن قراءة، رف أحذية",
    rc_furniture_fixtures_label: "ما هو الأثاث والتجهيزات المطلوبة؟",
    rc_furniture_fixtures_ph: "اختر العناصر…",
    rc_materials_title: "الخامات",
    rc_light_tone: "درجة الإضاءة",
    rc_advanced_lighting: "تفضيلات التجهيزات (اختياري)",
    rc_additional_prefs_title: "تفضيلات إضافية",
    rc_pref_storage: "تخزين إضافي",
    rc_pref_keep_furniture: "الاحتفاظ بالأثاث الحالي",
    rc_pref_child: "مناسب للأطفال",
    rc_pref_pet: "مناسب للحيوانات الأليفة",
    rc_pref_smart: "منزل ذكي",
    rc_pref_light: "إضاءة طبيعية قصوى",
    rc_pref_open: "تصميم مفتوح",
    rc_pref_tv: "منطقة ترفيه / تلفزيون",
    rc_other_requests: "أي شيء آخر؟ (اختياري)",
    rc_other_requests_ph: "مثال: غرفة نوم فندقية، ديكور مسلسلات تركية",

    // ── Commercial compact form keys (Arabic) ──
    com_sp_cafe: "مقهى",
    com_sp_restaurant: "مطعم",
    com_sp_retail: "متجر ملابس / تجزئة",
    com_sp_salon: "صالون تجميل",
    com_sp_clinic: "عيادة",
    com_sp_showroom: "معرض",
    com_sp_pharmacy: "صيدلية",
    com_sp_bookstore: "مكتبة",
    com_sp_gym: "صالة رياضية",
    com_sp_other: "أخرى",
    com_equipment_label: "الأثاث والمعدات الأساسية المطلوبة",
    com_equipment_ph: "اختر العناصر…",
    com_equipment_other_ph: "مثال: كاونتر استقبال، كيوسك",
    com_use_logo_colors: "استخدم ألوان الشعار",
    com_brand_colors_label: "ألوان العلامة التجارية",
    com_brand_colors_ph: "مثال: أخضر غامق، كريم، ذهبي",
    com_mood_premium: "فاخر",
    com_mood_friendly: "ودود",
    com_mood_youthful: "شبابي",
    com_mood_professional: "احترافي",
    com_light_neon_sign: "لافتة نيون / LED",
    com_pref_outdoor: "منطقة خارجية / تراس",
    com_pref_drive: "نافذة درايف ثرو",
    com_pref_open_kitchen: "مطبخ مفتوح / مرئي",
    com_pref_vip: "قسم VIP خاص",
    com_pref_kids: "ركن أطفال",
    com_pref_photo: "منطقة تصوير / سوشيال ميديا",
    com_pref_access: "مناسب لذوي الاحتياجات",
    com_other_requests_ph: "مثال: أجواء مقهى طوكيو، صناعي شيك، لمسات عربية تقليدية",
    com_form_sub: "أخبر رؤيــة عن متطلبات مساحتك التجارية وهويتك البصرية.",

    // ── Administrative compact form keys (Arabic) ──
    adm_space_type_label: "نوع المكتب / مساحة العمل",
    adm_sp_private: "مكتب خاص",
    adm_sp_open: "مساحة عمل مفتوحة",
    adm_sp_meeting: "غرفة اجتماعات",
    adm_sp_reception: "منطقة استقبال",
    adm_sp_manager: "مكتب مدير / تنفيذي",
    adm_sp_training: "غرفة تدريب",
    adm_sp_cowork: "مساحة عمل مشتركة",
    adm_sp_floor: "طابق مكتبي كامل",
    adm_sp_other: "أخرى",
    adm_equipment_label: "الأثاث والمعدات المطلوبة",
    adm_equipment_ph: "اختر العناصر…",
    adm_equipment_other_ph: "مثال: بود صوتي، مكتب قائم",
    adm_zones_label: "المناطق المطلوبة",
    adm_capacity_label: "عدد المستخدمين",
    adm_capacity_employees: "موظفون",
    adm_capacity_seats: "مقاعد / حضور",
    adm_company_ph: "مثال: شركة تك كورب",
    adm_colors_mood_sub: "اختر لوحة ألوان تعكس هوية شركتك، ثم حدّد أجواء مساحة العمل.",
    adm_use_logo_colors: "استخدم ألوان شعار الشركة",
    adm_color_desc_ph: "اوصف ألوان الشركة أو تفضيلاتك…",
    adm_mood_professional: "احترافي",
    adm_mood_calm: "هادئ ومركّز",
    adm_mood_energetic: "نشيط وحيوي",
    adm_mood_inspiring: "ملهم وإبداعي",
    adm_mood_premium: "فاخر",
    adm_mood_collaborative: "تعاوني",
    adm_light_presentation: "عرض / وسائط",
    adm_light_linear: "LED خطي",
    mat_carpet: "سجادة",
    adm_pref_pods: "وحدات اجتماع خاصة",
    adm_pref_collab: "منطقة تعاون مفتوحة",
    adm_pref_sound: "عزل صوتي",
    adm_pref_branding: "جدار الهوية / اللافتات",
    adm_pref_prayer: "غرفة صلاة",
    adm_pref_pantry: "بانتري / مطبخ صغير",
    adm_pref_standing: "مكاتب قائمة",
    adm_other_requests_ph: "مثال: تصميم بيوفيليك، صناعي شيك، لمسات تراثية سعودية",

    // ── Hospitality compact form keys (Arabic) ──
    hos_space_type_label: "نوع المساحة",
    hos_sp_hotel_room: "غرفة فندقية",
    hos_sp_suite: "جناح فندقي",
    hos_sp_villa: "فيلا منتجع",
    hos_sp_chalet: "شاليه",
    hos_sp_lobby: "لوبي فندقي",
    hos_sp_lounge: "صالة ضيوف",
    hos_sp_restaurant: "مطعم / منطقة F&B",
    hos_sp_spa: "سبا / منطقة عافية",
    hos_sp_pool: "منطقة المسبح",
    hos_sp_other: "أخرى",
    hos_tier_label: "فئة المنشأة",
    hos_tier_budget: "اقتصادية",
    hos_tier_mid: "متوسطة",
    hos_tier_upscale: "راقية (4 نجوم)",
    hos_tier_luxury: "فاخرة (5 نجوم)",
    hos_tier_ultra: "فاخرة جداً / بوتيك",
    hos_guest_families: "عائلات",
    hos_guest_couples: "أزواج",
    hos_guest_tourists: "سياح",
    hos_guest_groups: "مجموعات / فعاليات",
    hos_capacity_guests: "عدد الضيوف",
    hos_capacity_seats: "مقاعد / أغطية",
    hos_fixtures_label: "الأثاث والتجهيزات المطلوبة",
    hos_fixtures_ph: "اختر العناصر…",
    hos_fixtures_other_ph: "مثال: مسبح خاص، تراس خارجي",
    hos_amenities_label: "المرافق والمناطق الرئيسية",
    hos_colors_mood_sub: "اختر لوحة ألوان تُهيئ الأجواء المناسبة لضيوفك، ثم حدّد المزاج العام.",
    hos_use_logo_colors: "استخدم ألوان الشعار",
    hos_color_desc_ph: "اوصف ألوان الأجواء التي تتخيلها…",
    hos_mood_luxurious: "فاخر",
    hos_mood_tropical: "استوائي",
    hos_mat_brass: "نحاس / ذهبي",
    hos_light_dining: "إضاءة طعام / أجواء",
    hos_light_outdoor: "خارجي / حمام سباحة",
    hos_pref_balcony: "شرفة / تراس خاص",
    hos_pref_jacuzzi: "جاكوزي / حوض ساخن",
    hos_pref_view: "نافذة بإطلالة",
    hos_pref_prayer: "مصلى",
    hos_pref_dining: "إعداد طعام داخل الغرفة",
    hos_pref_wellness: "منطقة عافية / لياقة",
    hos_pref_family: "تصميم مناسب للعائلات",
    hos_other_requests_ph: "مثال: أجواء كوخ فوق الماء، لمسات تراثية سعودية، رياض مغربي",
  },
};

/* ============================================================
   STATE
   ============================================================ */
let currentLang = "en";
let currentSection = "home";
let selectedType = null;
let previousFormId = null;
const API_BASE =
  window.location.hostname === "127.0.0.1" ||
  window.location.hostname === "localhost"
    ? "http://127.0.0.1:5000"
    : "";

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
  window._roeyaStyleRefB64      = null;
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
    if (slot === 'style') window._roeyaStyleRefB64    = dataUrl;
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
  if (slot === 'style') window._roeyaStyleRefB64   = null;
  if (slot === 'logo')  window._roeyaBrandLogoB64  = null;

  const previewEl = document.getElementById(`preview-${slot}`);
  const emptyEl   = document.getElementById(`empty-${slot}`);
  const inputId   = slot === 'space' ? 'input-space-photo'
                  : slot === 'style' ? 'input-style-ref'
                  : 'input-logo';
  const input     = document.getElementById(inputId);
  if (previewEl) previewEl.style.display = 'none';
  if (emptyEl)   emptyEl.style.display   = 'flex';
  if (input)     input.value = '';
}

/**
 * Called by both "Continue →" and "Skip →" buttons on the upload page.
 * Routing:
 *   - Style Reference uploaded → go straight to the detail form
 *   - No style reference → show style-selection step
 */
function proceedFromUpload() {
  const hasStyleRef = !!uploadedFiles.style;

  if (hasStyleRef) {
    // Style captured visually — go straight to the detail form
    _prevStepBeforeForm = 'upload';
    goToDetailForm();
  } else {
    // No style reference → show style-selection step
    _prevStepBeforeForm = 'style';
    showSection('select-style');
  }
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
 *   2. window._roeyaStyleRefB64    — style reference image was uploaded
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
  const hasImageRef   = !!window._roeyaStyleRefB64;

  if (selectedStyle) {
    // A style was explicitly chosen on the style page
    styleText.textContent  = selectedStyle;
    sourceText.textContent = t.res_style_banner_set;
    banner.style.display     = '';
    pickerWrap.style.display = 'none';
  } else if (hasImageRef) {
    // User uploaded a style reference image — style will be detected by AI
    styleText.textContent  = currentLang === 'ar'
      ? 'سيتم اكتشافه من صورة المرجع البصري'
      : 'Will be detected from your style reference image';
    sourceText.textContent = t.res_style_banner_detected;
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
  if (window._roeyaSpacePhotoB64 || window._roeyaStyleRefB64 || window._roeyaBrandLogoB64) {
    data.uploads = { imagesProvided: true };
    if (window._roeyaSpacePhotoB64) data.uploads.spacePhoto     = window._roeyaSpacePhotoB64;
    if (window._roeyaStyleRefB64)   data.uploads.styleReference = window._roeyaStyleRefB64;
    if (window._roeyaBrandLogoB64)  data.uploads.brandLogo      = window._roeyaBrandLogoB64;
  }

  // Merge style chosen on the style-selection page (only if not already set by the form)
  if (!data.interiorStyle && window._roeyaSelectedStyle) {
    data.interiorStyle = window._roeyaSelectedStyle;
  }
  if (!data.customStyle && window._roeyaCustomStyle) {
    data.customStyle = window._roeyaCustomStyle;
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
    note.textContent =
      (result && result.image_generation_error) ||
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
  try {
    const res = await fetch(`${API_BASE}/api/generate-design`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(window._lastDesignPayload),
    });
    const result = await res.json().catch(() => ({}));
    if (res.ok && (result.design_brief || result.concept_summary)) {
      renderDesignResult(result);
    } else {
      renderSuggestedImage({
        image_generation_status: "failed",
        image_generation_error:
          result.error ||
          (currentLang === "ar"
            ? "تعذر إعادة توليد الصورة."
            : "Could not regenerate image."),
      });
    }
    showToast(
      result.image_generation_status === "success"
        ? currentLang === "ar"
          ? "✦ تم إعادة توليد الصورة بنجاح!"
          : "✦ Image regenerated!"
        : result.image_generation_error ||
            (currentLang === "ar"
              ? "تعذر إعادة توليد الصورة."
              : "Could not regenerate image."),
    );
  } catch (err) {
    showToast(
      currentLang === "ar"
        ? "تعذر الاتصال بالخادم."
        : "Network error while regenerating.",
    );
  } finally {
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
  window._lastDesignPayload = payload;
  if (window._roeyaGenerating) return;
  window._roeyaGenerating = true;
  const requiredSpace =
    payload.spaceType ||
    payload.businessType ||
    payload.space_type ||
    payload.business_type;
  if (!requiredSpace) {
    showToast("Please choose the space or business type.");
    return;
  }

  // ── Abort any stale in-flight request ────────────────────────────────────
  if (_activeController) {
    _activeController.abort();
  }
  _activeController = new AbortController();
  const signal = _activeController.signal;

  // ── 2-minute hard timeout ─────────────────────────────────────────────────
  const REQUEST_TIMEOUT_MS = 120_000;
  const timeoutId = setTimeout(() => {
    if (_activeController) _activeController.abort();
  }, REQUEST_TIMEOUT_MS);

  const hasImages = !!(
    payload.uploads &&
    (payload.uploads.spacePhoto || payload.uploads.styleReference || payload.uploads.brandLogo)
  );

  setSubmitLoading(
    submitButton,
    true,
    hasImages
      ? (currentLang === 'ar' ? '① تحليل الصور…' : '① Analysing images…')
      : (currentLang === 'ar' ? '① توليد مفهوم التصميم…' : '① Generating design concept…')
  );

  console.log("ROEYA payload sent to backend:", payload);
  console.time("ROEYA total request");

  try {
    // ── Stage indicator updates ─────────────────────────────────────────────
    // After ~15 s assume image analysis is done; show concept stage.
    const stage2Timer = hasImages ? setTimeout(() => {
      setSubmitLoading(
        submitButton,
        true,
        currentLang === 'ar' ? '② توليد مفهوم التصميم…' : '② Generating design concept…'
      );
    }, 15_000) : null;

    // After ~30 s show image generation stage.
    const stage3Timer = setTimeout(() => {
      setSubmitLoading(
        submitButton,
        true,
        currentLang === 'ar' ? '③ توليد الصورة…' : '③ Generating image…'
      );
    }, hasImages ? 30_000 : 15_000);

    const response = await fetch(`${API_BASE}/api/generate-design`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
      signal,
    });

    clearTimeout(stage2Timer);
    clearTimeout(stage3Timer);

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
   LANGUAGE TOGGLE
   ============================================================ */
function toggleLanguage() {
  currentLang = currentLang === "en" ? "ar" : "en";
  applyLanguage();
}

function applyLanguage() {
  const t = translations[currentLang];
  const body = document.body;
  const langBtn = document.getElementById("lang-btn");

  // Direction
  if (currentLang === "ar") {
    body.classList.add("rtl");
    document.documentElement.setAttribute("lang", "ar");
    document.documentElement.setAttribute("dir", "rtl");
    if (langBtn) langBtn.textContent = "English";
  } else {
    body.classList.remove("rtl");
    document.documentElement.setAttribute("lang", "en");
    document.documentElement.setAttribute("dir", "ltr");
    if (langBtn) langBtn.textContent = "العربية";
  }

  // Translate all data-i18n elements
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (t[key] !== undefined && t[key] !== null) {
      el.textContent = t[key];
    }
  });

  // Translate placeholders
  document.querySelectorAll("[data-i18n-placeholder]").forEach((el) => {
    const key = el.getAttribute("data-i18n-placeholder");
    if (t[key]) el.setAttribute("placeholder", t[key]);
  });

  // Rebuild lighting sections with new language
  injectLightingContent();
  if (typeof applyResultsChromeLanguage === "function") {
    applyResultsChromeLanguage();
  }
  if (typeof resInitPalettes === "function") {
    resInitPalettes();
  }
  if (typeof comInitPalettes === "function") {
    comInitPalettes();
    // Re-render equipment & zone labels with new language
    const comTypeSelect = document.querySelector('#com-form [name="businessType"]');
    if (comTypeSelect && comTypeSelect.value) {
      comPopulateEquipment(comTypeSelect.value);
      comPopulateZones(comTypeSelect.value);
      comRenderEquipmentChips();
    }
  }
  if (typeof admInitPalettes === "function") {
    admInitPalettes();
    const admTypeSelect = document.querySelector('#adm-form [name="spaceType"]');
    if (admTypeSelect && admTypeSelect.value) {
      admPopulateEquipment(admTypeSelect.value);
      admPopulateZones(admTypeSelect.value);
      admRenderEquipmentChips();
      admUpdateCapacityLabel(admTypeSelect.value);
    }
  }
  if (typeof hosInitPalettes === "function") {
    hosInitPalettes();
    const hosTypeSelect = document.querySelector('#hos-form [name="spaceType"]');
    if (hosTypeSelect && hosTypeSelect.value) {
      hosPopulateFixtures(hosTypeSelect.value);
      hosPopulateAmenities(hosTypeSelect.value);
      hosRenderFixtureChips();
      hosUpdateCapacityLabel(hosTypeSelect.value);
    }
  }

  // Translate style card names (data-name-ar attribute)
  const isAr = currentLang === "ar";
  document.querySelectorAll(".style-card-name[data-en]").forEach((el) => {
    if (isAr) {
      const card = el.closest(".style-card");
      const arName = card ? card.getAttribute("data-name-ar") : null;
      if (arName) el.textContent = arName;
    } else {
      el.textContent = el.getAttribute("data-en");
    }
  });

  // Update custom style input placeholder if visible
  const customStyleInput = document.getElementById("custom-style-input");
  if (customStyleInput) {
    customStyleInput.placeholder = isAr
      ? "مثال: مصري دافئ بتفاصيل نحاسية..."
      : "e.g. warm Egyptian modern with brass details";
  }

  // Update style page continue button if active
  if (typeof updateContinueButtonStyle === "function") {
    updateContinueButtonStyle(window._roeyaSelectedStyle);
  }
  if (typeof window.applyFeLanguage === "function") {
    window.applyFeLanguage();
  }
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
    refBtn.style.display = window._roeyaStyleRefB64 ? '' : 'none';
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
    if (imgEl && window._roeyaStyleRefB64) {
      imgEl.src = window._roeyaStyleRefB64;
      imgEl.style.display = 'block';
      if (badgeEl) badgeEl.style.display = 'none';
      if (placeholderBg) placeholderBg.style.display = 'none';
    } else if (imgEl) {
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
    } else if (id === 'reference') {
      hidden.value = 'Use reference image colors';
    } else {
      const palette = RES_PALETTES.find(p => p.id === id);
      hidden.value = palette ? palette.name : '';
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
  const hasImageRef   = !!window._roeyaStyleRefB64;

  if (selectedStyle) {
    styleText.textContent  = selectedStyle;
    sourceText.textContent = t.res_style_banner_set;
    banner.style.display   = '';
  } else if (hasImageRef) {
    styleText.textContent  = currentLang === 'ar'
      ? 'سيتم اكتشافه من صورة المرجع البصري'
      : 'Will be detected from your style reference image';
    sourceText.textContent = t.res_style_banner_detected;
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
  if (refBtn)  refBtn.style.display  = window._roeyaStyleRefB64  ? '' : 'none';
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
    const src = id === 'logo' ? window._roeyaBrandLogoB64 : window._roeyaStyleRefB64;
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
    if (id === 'suggest') hidden.value = 'Suggest for me';
    else if (id === 'reference') hidden.value = 'Use reference image colors';
    else if (id === 'logo') hidden.value = 'Use brand logo colors';
    else {
      const palette = RES_PALETTES.find(p => p.id === id);
      hidden.value = palette ? palette.name : '';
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
  const hasImageRef   = !!window._roeyaStyleRefB64;

  if (selectedStyle) {
    styleText.textContent  = selectedStyle;
    sourceText.textContent = t.res_style_banner_set;
    banner.style.display   = '';
  } else if (hasImageRef) {
    styleText.textContent  = currentLang === 'ar'
      ? 'سيتم اكتشافه من صورة المرجع البصري'
      : 'Will be detected from your style reference image';
    sourceText.textContent = t.res_style_banner_detected;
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
  if (refBtn)  refBtn.style.display  = window._roeyaStyleRefB64  ? '' : 'none';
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
    const src = id === 'logo' ? window._roeyaBrandLogoB64 : window._roeyaStyleRefB64;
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
    if (id === 'reference') hidden.value = 'Use reference image colors';
    else if (id === 'logo') hidden.value = 'Use company logo colors';
    else {
      const palette = RES_PALETTES.find(p => p.id === id);
      hidden.value = palette ? palette.name : '';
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
  const hasImageRef   = !!window._roeyaStyleRefB64;

  if (selectedStyle) {
    styleText.textContent  = selectedStyle;
    sourceText.textContent = t.res_style_banner_set;
    banner.style.display   = '';
  } else if (hasImageRef) {
    styleText.textContent  = currentLang === 'ar'
      ? 'سيتم اكتشافه من صورة المرجع البصري'
      : 'Will be detected from your style reference image';
    sourceText.textContent = t.res_style_banner_detected;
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
  if (refBtn)  refBtn.style.display  = window._roeyaStyleRefB64  ? '' : 'none';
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
    const src = id === 'logo' ? window._roeyaBrandLogoB64 : window._roeyaStyleRefB64;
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
    if (id === 'reference') hidden.value = 'Use reference image colors';
    else if (id === 'logo') hidden.value = 'Use brand logo colors';
    else {
      const palette = RES_PALETTES.find(p => p.id === id);
      hidden.value = palette ? palette.name : '';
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

/* ============================================================
   INIT
   ============================================================ */
document.addEventListener("DOMContentLoaded", () => {
  injectLightingContent();
  resInitCompactForm();
  comInitCompactForm();
  admInitCompactForm();
  hosInitCompactForm();
  applyLanguage(); // Ensure initial state is correct

  const resRoomImg = document.getElementById("res-room-img");
  if (resRoomImg) {
    resRoomImg.addEventListener("click", openResultZoom);
    resRoomImg.addEventListener("keydown", (e) => {
      if (e.key === "Enter") openResultZoom();
    });
  }
  const resZoomDlg = document.getElementById("res-zoom");
  if (resZoomDlg) {
    resZoomDlg.addEventListener("click", (e) => {
      if (e.target === resZoomDlg) resZoomDlg.close();
    });
  }

  // Show home section
  showSection("home");
});
