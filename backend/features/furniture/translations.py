"""Centralized Arabic translation mapping for Roeya Furniture Price Prediction & Catalog."""

from __future__ import annotations

import re
from typing import Any

# ---------------------------------------------------------------------------
# 1. Main UI Categories (12)
# ---------------------------------------------------------------------------
CATEGORY_AR: dict[str, str] = {
    "sofas_armchairs": "الكنب والكراسي",
    "beds_mattresses": "الأسرّة والمراتب",
    "tables_chairs": "الطاولات والكراسي",
    "storage_organization": "وحدات التخزين والتنظيم",
    "office_furniture": "أثاث المكاتب",
    "kitchen_furniture": "أثاث المطابخ",
    "bathroom_furniture": "أثاث الحمامات",
    "outdoor_furniture": "الأثاث الخارجي",
    "kids_furniture": "أثاث الأطفال",
    "lighting": "الإضاءة",
    "rugs_textiles": "السجاد والمفروشات",
    "home_decor": "ديكور المنزل",
}

# ---------------------------------------------------------------------------
# 2. Subcategories (all 93 dataset values, lowercase keys)
# ---------------------------------------------------------------------------
SUBCATEGORY_AR: dict[str, str] = {
    "accent tables": "طاولات قهوة وجانبية",
    "armchairs & accent chairs": "كراسي فوتيه وكراسي مميزة",
    "armoires & wardrobes": "خزائن ودواليب ملابس",
    "baby": "مستلزمات الرضّع",
    "bags": "حقائب وتنظيم السفر",
    "bar furniture": "أثاث بار",
    "bathroom carts": "عربات حمام",
    "bathroom countertops": "أسطح حمام",
    "bathroom lighting": "إضاءة حمام",
    "bathroom mirrors": "مرايا حمام",
    "bathroom shelves": "رفوف حمام",
    "bathroom shelving units": "وحدات رفوف حمام",
    "bathroom sinks": "أحواض حمام",
    "bathroom stools & benches": "مقاعد حمام",
    "bathroom systems": "أنظمة حمامات متكاملة",
    "bathroom textiles": "مفروشات ومناشف حمام",
    "bathroom vanities": "وحدات حوض حمام",
    "bathroom wall cabinets": "خزائن حمام حائطية",
    "bedding & bedding sets": "مفارش وأطقم أسرّة",
    "bedroom furniture sets": "أطقم غرف نوم",
    "beds": "أسرّة",
    "beds with mattresses included": "أسرّة شاملة المرتبة",
    "benches": "مقاعد طويلة (بنش)",
    "blankets & throws": "بطانيات وأغطية",
    "candle holders & candles": "شموع وحوامل شموع",
    "chair pads & seat cushions": "وسائد كراسي ومقاعد",
    "chairs": "كراسي",
    "chaise lounges": "شيزلونج",
    "clocks": "ساعات",
    "clothes organizers": "منظمات ملابس",
    "conference chairs": "كراسي اجتماعات",
    "conference table & chair sets": "أطقم طاولات وكراسي اجتماعات",
    "conference tables": "طاولات اجتماعات",
    "decorative lighting": "إضاءة ديكورية",
    "decorative pillows & couch cushion covers": "وسائد ديكورية وأغطية كنب",
    "desk & chair sets": "أطقم مكتب وكرسي",
    "desk accessories": "إكسسوارات مكتب",
    "desk chairs": "كراسي مكتب",
    "desks & computer desks": "مكاتب ومكاتب كمبيوتر",
    "dining furniture": "أثاث طعام وسفرة",
    "display & storage cabinets": "خزائن عرض وتخزين",
    "door mats": "دواسات أبواب",
    "dressers & storage drawers": "وحدات أدراج وكومود",
    "filing cabinets & storage cabinets": "خزائن ملفات ومكاتب",
    "gaming furniture": "أثاث ألعاب (Gaming)",
    "headboards": "لوحات رأس سرير",
    "holiday decor": "ديكور موسمي",
    "integrated lighting": "إضاءة مدمجة",
    "kids": "أثاث ومستلزمات الأطفال",
    "kitchen countertops": "أسطح مطابخ (كاونتر)",
    "kitchen islands & carts": "جزر مطبخ وعربات",
    "kitchen linens & textiles": "مفروشات ومناشف مطبخ",
    "kitchen organization & wall storage": "تنظيم المطبخ وتخزين حائطي",
    "kitchen systems": "أنظمة مطابخ متكاملة",
    "lamps & light fixtures": "مصابيح ووحدات إضاءة",
    "living room & entryway tables": "طاولات مدخل وغرفة معيشة",
    "lumbar support pillows": "وسائد دعم أسفل الظهر",
    "mattress foundations & bases": "قواعد وأساسات مراتب",
    "mattresses": "مراتب",
    "mirrors": "مرايا",
    "modular kitchens": "مطابخ وحدات جاهزة",
    "other": "أخرى",
    "ottomans, footstools & pouffes": "بوف ومساند قدم",
    "outdoor kitchen & accessories": "مطابخ خارجية وإكسسواراتها",
    "outdoor lighting": "إضاءة خارجية",
    "outdoor patio furniture": "أثاث جلسات خارجية",
    "outdoor rugs": "سجاد خارجي",
    "outdoor storage: shelves, cabinets & boxes": "تخزين خارجي: رفوف وخزائن وصناديق",
    "outdoor umbrellas, canopies, gazebos & more": "مظلات وبرجولات خارجية",
    "pantry shelving": "رفوف مخزن الطعام",
    "paper & media organizers": "منظمات أوراق ووسائط",
    "plant accessories": "مستلزمات نباتات",
    "plant pots & stands": "أصص وحوامل نباتات",
    "plants and flowers": "نباتات وزهور",
    "room dividers": "فواصل غرف",
    "rugs": "سجاد",
    "sektion cabinet solutions for sink": "خزائن مطبخ للحوض (SEKTION)",
    "shelving furniture": "وحدات رفوف ومكتبات",
    "sleeper sofas & sofa beds": "كنب يتحول لسرير",
    "sofas & sectionals": "كنب وركنات",
    "step stools & step ladders": "سلالم ومقاعد صعود صغيرة",
    "stools": "كراسي بار ومقاعد بدون ظهر",
    "storage boxes & organization bins": "صناديق وسلال تخزين",
    "storage solution systems": "أنظمة تخزين متكاملة",
    "table decor & decorative accessories": "ديكور الطاولات وإكسسوارات",
    "table linens": "مفارش طاولات",
    "tables": "طاولات",
    "tv & media furniture": "وحدات تلفزيون ووسائط",
    "vases & decorating bowls": "فازات وأطباق ديكورية",
    "wall décor": "ديكور حائط وبراويز",
    "wall shelves & hooks": "رفوف وخطافات حائطية",
    "watering cans & plant misters": "أباريق وبخاخات ري النباتات",
    "window treatments & coverings": "ستائر ومعالجات نوافذ",
}

# ---------------------------------------------------------------------------
# 3. Materials, Upholstery, Finishes, Bed Sizes, Firmness, Configurations
# ---------------------------------------------------------------------------
MATERIAL_AR: dict[str, str] = {
    "aluminum": "ألومنيوم",
    "bamboo": "بامبو (خيزران)",
    "cotton": "قطن",
    "fiberboard": "ألواح ألياف (MDF)",
    "glass": "زجاج",
    "other": "أخرى",
    "particleboard": "خشب حبيبي",
    "plastic": "بلاستيك",
    "polyester": "بوليستر",
    "polypropylene": "بولي بروبيلين",
    "rattan": "راتان طبيعي",
    "solid acacia": "خشب أكاسيا مصمت",
    "solid birch": "خشب بتولا مصمت",
    "solid oak": "خشب بلوط مصمت",
    "solid pine": "خشب صنوبر مصمت",
    "solid wood": "خشب مصمت",
    "steel": "فولاذ / معدن",
    "stoneware": "خزف حجري",
    "wood veneer": "قشرة خشب",
    "wool": "صوف",
}

UPHOLSTERY_AR: dict[str, str] = {
    "cotton": "قطن",
    "leather": "جلد",
    "linen": "كتان",
    "none": "بدون تنجيد",
    "polyester": "بوليستر",
    "rattan": "راتان",
    "velvet": "مخمل (قطيفة)",
}

FINISH_TYPE_AR: dict[str, str] = {
    "birch effect": "مظهر خشب البتولا",
    "galvanized": "معدن مجلفن",
    "high-gloss": "لامع (High-Gloss)",
    "matte": "مطفي (غير لامع)",
    "oak effect": "مظهر خشب البلوط",
    "stained": "مصبوغ (Stained)",
    "stainless steel": "ستانلس ستيل",
    "standard": "قياسي",
    "veneer": "قشرة خشب",
    "walnut effect": "مظهر خشب الجوز",
}

BED_SIZE_AR: dict[str, str] = {
    "crib": "سرير رضيع (Crib)",
    "full": "مزدوج وسط (Full)",
    "king": "كبير جدًا (King)",
    "none": "غير محدد / قياسي",
    "queen": "كبير (Queen)",
    "twin": "فردي (Twin)",
}

FIRMNESS_AR: dict[str, str] = {
    "extra firm": "شديد الصلابة",
    "firm": "صلب",
    "medium firm": "صلابة متوسطة",
    "none": "غير محدد / قياسي",
    "plush": "مريح ناعم",
    "soft": "ناعم",
}

CONFIGURATION_PART_AR: dict[str, str] = {
    "chaise": "شيزلونج",
    "corner": "زاوية / ركنة",
    "extendable": "قابل للتمديد",
    "glass door": "باب زجاجي",
    "headrest": "مسند رأس",
    "modular": "وحدات قابلة للتعديل",
    "sectional": "ركنة متصلة",
    "sleeper": "يتحول لسرير",
    "standard": "قياسي",
    "wall-mounted": "معلق على الحائط",
    "with mattress": "شامل المرتبة",
    "with mirror": "مع مرآة",
    "with sink": "مع حوض",
    "with storage": "مع مساحة تخزين",
}

# ---------------------------------------------------------------------------
# 4. Furniture Types (all 364 unique type suffixes after brand-prefix split)
# ---------------------------------------------------------------------------
FURNITURE_TYPE_PART_AR: dict[str, str] = {
    "accent & throw pillows": "وسائد ديكورية",
    "accessories & fittings": "إكسسوارات ومستلزمات تثبيت",
    "alarm clocks": "ساعات منبّه",
    "anti-fatigue mat": "بساط مريح للوقوف",
    "anti-slip pads & underlays": "بطانات ومانعات انزلاق",
    "aprons": "مرايل مطبخ",
    "armrest": "مسند ذراع",
    "art cards": "بطاقات فنية",
    "art posters and prints": "ملصقات ولوحات مطبوعة",
    "artificial plants & flowers": "نباتات وزهور صناعية",
    "artist's figure": "مجسم فني",
    "baby textiles": "مفروشات للرضّع",
    "baby toys": "ألعاب للرضّع",
    "bar stools & chairs": "كراسي بار",
    "bar tables": "طاولات بار",
    "bar tables sets": "أطقم طاولات وكراسي بار",
    "baskets": "سلال تخزين",
    "bath mats & rugs": "دواسات وسجاد حمام",
    "bathrobes, slippers & spa accessories": "أرواب ومستلزمات استحمام",
    "bathroom ceiling lights & wall lamps": "إضاءة سقف وحائط للحمام",
    "bathroom vanity lights": "إضاءة مرآة الحمام",
    "bathroom wall lights": "إضاءة حائط للحمام",
    "bed frame with mattress": "إطار سرير مع مرتبة",
    "bed frame with storage and mattress": "إطار سرير مع تخزين ومرتبة",
    "bed frames": "إطارات أسرّة",
    "bed frames with storage": "إطارات أسرّة مع تخزين",
    "bed linens & bed linen sets": "مفارش وأطقم أسرّة",
    "bed pillows": "وسائد نوم",
    "bedroom furniture, set of 2": "طقم غرفة نوم من قطعتين",
    "bedroom furniture, set of 3": "طقم غرفة نوم من 3 قطع",
    "bedroom furniture, set of 4": "طقم غرفة نوم من 4 قطع",
    "bedspreads": "مفارش أسرّة علوية",
    "bench": "مقعد طويل (بنش)",
    "blanket": "بطانية",
    "bookcase & cabinet lighting": "إضاءة مكتبات وخزائن",
    "bookshelves & bookcases": "مكتبات ورفوف كتب",
    "bracket for 2 monitors": "حامل لشاشتين",
    "bracket for monitor": "حامل شاشة",
    "buffet tables, sideboards & buffet cabinets": "بوفيهات وطاولات تقديم",
    "bulletin boards, peg boards, pin boards & more": "لوحات تعليق وتنظيم حائطية",
    "cabinet hinges & dampers": "مفصلات ومخمدات أبواب خزائن",
    "cabinet with doors": "خزانة بأبواب",
    "cabinet, indoor/outdoor": "خزانة داخلية / خارجية",
    "cabinets, hutches & cupboards": "خزائن ودواليب تخزين",
    "candle accessories": "إكسسوارات شموع",
    "candle holders": "حوامل شموع",
    "cart": "عربة متنقلة",
    "ceiling fans": "مراوح سقف",
    "ceiling lights": "إضاءة سقف",
    "chair beds": "كراسي تتحول لسرير",
    "chair cover": "غطاء كرسي",
    "chair pad": "وسادة كرسي",
    "chair with towel rack": "كرسي مع حامل مناشف",
    "chaise": "شيزلونج",
    "changing, bathing & potty": "مستلزمات تغيير واستحمام الأطفال",
    "christmas & holiday ornaments": "زينة ومعلقات موسمية",
    "closet lighting": "إضاءة خزائن الملابس",
    "clothes boxes": "صناديق تخزين ملابس",
    "clothes racks & stands": "علاقات وحوامل ملابس",
    "coffee tables": "طاولات قهوة",
    "collage picture & gallery wall frames": "براويز صور مجمّعة للحائط",
    "comforters & comforter sets": "ألحفة وأطقم ألحفة",
    "conference chair": "كرسي اجتماعات",
    "conference chair with armrests": "كرسي اجتماعات بمساند ذراع",
    "conference chair with casters": "كرسي اجتماعات بعجلات",
    "conference table": "طاولة اجتماعات",
    "conference table and chairs": "طاولة وكراسي اجتماعات",
    "console, sofa & entryway tables": "طاولات كونسول ومدخل",
    "cooler bags": "حقائب تبريد",
    "corner shelf unit": "وحدة رفوف زاوية",
    "corner wardrobes": "دواليب ملابس زاوية",
    "countertop": "سطح عمل (كاونتر)",
    "countertop accessories": "إكسسوارات أسطح العمل",
    "countertop sink": "حوض أعلى السطح",
    "countertop sink w water trap": "حوض أعلى السطح مع مصيدة مياه",
    "cribs & crib mattresses": "أسرّة ومراتب رضّع",
    "cube storage": "وحدات تخزين مكعبة",
    "curtain rods & rails": "قضبان ومجاري ستائر",
    "curtains & drapes": "ستائر",
    "cushion": "وسادة",
    "daybeds": "أسرّة نهارية (داي بد)",
    "decoration": "قطعة ديكور",
    "decoration pumpkin, set of 2": "ديكور يقطين (طقم من قطعتين)",
    "decoration pumpkin, set of 5": "ديكور يقطين (طقم من 5 قطع)",
    "decoration, hand": "مجسم ديكوري على شكل يد",
    "decoration, moose": "مجسم ديكوري على شكل غزال",
    "decoration, set of 3": "طقم ديكور من 3 قطع",
    "decorative bowl with lid": "طبق ديكوري بغطاء",
    "decorative bowls & plates": "أطباق وصحون ديكورية",
    "decorative figure, set of 3": "مجسمات ديكورية (طقم من 3 قطع)",
    "decorative hourglass": "ساعة رملية ديكورية",
    "decorative house, set of 3": "بيوت ديكورية (طقم من 3 قطع)",
    "decorative mirrors": "مرايا ديكورية",
    "decorative pendant lamps": "مصابيح معلقة ديكورية",
    "deep sink with water trap": "حوض عميق مع مصيدة مياه",
    "desk and chair": "مكتب وكرسي",
    "desk and storage combination": "مجموعة مكتب ووحدة تخزين",
    "desk chairs for home": "كراسي مكتب منزلية",
    "desk lamps": "مصابيح مكتب",
    "desk organizer": "منظم مكتب",
    "desk organizer set, 2 pieces": "طقم منظم مكتب من قطعتين",
    "desk pad": "مفرش مكتب",
    "desks for home": "مكاتب منزلية",
    "desks for office": "مكاتب عمل",
    "desktop shelf": "رف علوي للمكتب",
    "dining benches": "مقاعد سفرة طويلة",
    "dining chairs": "كراسي طعام",
    "dining sets": "أطقم سفرة كاملة",
    "dining tables": "طاولات طعام",
    "display cabinets": "خزائن عرض",
    "display shelves & picture ledges": "رفوف عرض ولوحات",
    "door mat": "دواسة باب",
    "door mat, indoor": "دواسة باب داخلية",
    "double hook": "خطاف تعليق مزدوج",
    "double sink with water trap": "حوض مزدوج مع مصيدة مياه",
    "drawer insert": "منظم داخلي للأدراج",
    "drawer units for home": "وحدات أدراج منزلية",
    "dressers & chests of drawers": "وحدات أدراج وكومود",
    "dried florals, flowers and plants": "زهور ونباتات مجففة",
    "duvets & duvet inserts": "حشوات وأغطية ألحفة",
    "end of bed benches": "مقاعد أمام السرير",
    "end tables & side tables": "طاولات جانبية",
    "extendable bed w stor/2 mattresses": "سرير قابل للتمديد مع تخزين ومرتبتين",
    "extendable tables": "طاولات قابلة للتمديد",
    "fabric armchairs": "كراسي فوتيه قماش",
    "fabric ottomans": "بوفات قماش",
    "fitted wardrobes": "دواليب ملابس مدمجة",
    "flameless candles": "شموع إلكترونية بدون لهب",
    "floor lamps": "مصابيح أرضية (أباجورة)",
    "floor protector": "واقي أرضيات",
    "flower vases": "فازات زهور",
    "foam mattresses": "مراتب إسفنجية (فوم)",
    "folding chairs": "كراسي قابلة للطي",
    "folding stool": "مقعد صغير قابل للطي",
    "footrest": "مسند قدم",
    "footstool & ottoman covers": "أغطية بوف ومساند قدم",
    "foundation": "قاعدة مرتبة",
    "full length standing mirrors": "مرايا طولية قائمة",
    "futons": "كنب سرير (فوتون)",
    "gaming desks": "مكاتب ألعاب (Gaming)",
    "gaming accessories": "إكسسوارات ألعاب",
    "gaming chairs": "كراسي ألعاب (Gaming)",
    "gaming desk & chair sets": "أطقم مكتب وكرسي ألعاب",
    "garland": "إكليل زينة معلق",
    "glass dome with base": "قبة عرض زجاجية مع قاعدة",
    "glass shelf": "رف زجاجي",
    "glass-door cabinet with 2 doors": "خزانة ببابين زجاجيين",
    "hallway benches": "مقاعد مدخل",
    "handmade rugs": "سجاد يدوي",
    "hanger for door": "علاقة للباب",
    "hanging clothes organizers": "منظمات ملابس معلقة",
    "hanging decoration": "زينة معلقة",
    "hanging ornaments, set of 6": "معلقات زينة (طقم من 6 قطع)",
    "hanging planters": "أصص نباتات معلقة",
    "headboard": "لوحة رأس سرير",
    "headboard with storage compartment": "لوحة رأس سرير مع مساحة تخزين",
    "hinged wardrobes": "دواليب ملابس بأبواب مفصلية",
    "hook": "خطاف تعليق",
    "hook for door": "خطاف تعليق للباب",
    "hook with suction cup": "خطاف تثبيت بالشفط",
    "hook, self-adhesive": "خطاف ذاتي اللصق",
    "hooks & hangers": "خطافات وعلاقات",
    "indoor plant pots": "أصص نباتات داخلية",
    "inner drawers": "أدراج داخلية",
    "kids beds": "أسرّة أطفال",
    "kids furniture": "أثاث أطفال",
    "kids mattresses": "مراتب أطفال",
    "kids night lights & lamps": "مصابيح ليلية للأطفال",
    "kids play: toys for kids": "ألعاب أطفال",
    "kids storage & organization": "تخزين وتنظيم غرف الأطفال",
    "kids study furniture & accessories": "مكاتب ومستلزمات دراسة للأطفال",
    "kids tableware & dinnerware": "أدوات مائدة للأطفال",
    "kids' loft beds & bunk beds": "أسرّة أطفال علوية وبطابقين",
    "kitchen cart": "عربة مطبخ",
    "kitchen drawers & shelves": "أدراج ورفوف مطبخ",
    "kitchen island": "جزيرة مطبخ",
    "kitchen island with rack": "جزيرة مطبخ مع رف تعليق",
    "kitchen shelves": "رفوف مطبخ",
    "kitchen towels": "مناشف مطبخ",
    "kitchen wall organizers": "منظمات حائط للمطبخ",
    "lamp parts & heads": "أجزاء ورؤوس مصابيح",
    "lanterns": "فوانيس إضاءة",
    "laptop holder with arm": "حامل لابتوب بذراع متحرك",
    "laptop tables": "طاولات لابتوب",
    "large mirrors": "مرايا كبيرة",
    "leather armchairs": "كراسي فوتيه جلد",
    "leather ottomans": "بوفات جلد",
    "letter tray": "حامل أوراق ومستندات",
    "lid": "غطاء",
    "living plants for home": "نباتات منزلية طبيعية",
    "lounge chairs": "كراسي استرخاء",
    "loveseat sleepers": "كنبة ثنائية تتحول لسرير",
    "loveseats": "كنب ثنائي (مقعدين)",
    "magazine files": "حافظات مجلات وملفات",
    "magnifying & makeup mirrors": "مرايا مكبرة ومرايا مكياج",
    "makeup vanities & dressing tables": "تسريحات وطاولات تجميل",
    "mattress protectors": "واقيات مراتب",
    "mattress toppers": "لبادات مراتب (Topper)",
    "medicine cabinets with mirror": "خزائن حمام بمرآة",
    "medium, large and extra-large rugs": "سجاد متوسط وكبير الحجم",
    "messenger backpacks, tote bag backpacks & more": "حقائب ظهر وحقائب كتف",
    "mini chest of drawers": "وحدة أدراج صغيرة",
    "mini storage chest": "صندوق تخزين صغير",
    "mirror cabinet w/2 doors & light": "خزانة مرآة ببابين وإضاءة",
    "mobile drop-leaf table w storage": "طاولة متحركة بأجنحة قابلة للطي وتخزين",
    "modular sofas": "كنب وحدات قابلة للتشكيل",
    "monitor stand with drawer": "حامل شاشة مع درج",
    "monitor stand-stationary height": "حامل شاشة بارتفاع ثابت",
    "multifunctional tables": "طاولات متعددة الاستخدامات",
    "narrow wardrobes": "دواليب ملابس ضيقة",
    "neck/lumbar pillow": "وسادة دعم الرقبة وأسفل الظهر",
    "nesting tables": "طاولات متداخلة",
    "nightstands": "طاولات بجانب السرير (كومودينو)",
    "nursery furniture": "أثاث غرف الرضّع",
    "nursing, feeding & eating": "مستلزمات الرضاعة وتغذية الطفل",
    "office chairs": "كراسي مكتب",
    "office storage cabinets & units": "خزائن ووحدات تخزين مكتبية",
    "open cabinet": "خزانة مفتوحة",
    "open wardrobes": "دواليب ملابس مفتوحة",
    "organizer for desk/wall": "منظم للمكتب أو الحائط",
    "outdoor bbq grills": "شوايات خارجية",
    "outdoor chaise lounges": "شيزلونج خارجي",
    "outdoor dining furniture": "أثاث طعام خارجي",
    "outdoor floor lamps": "مصابيح أرضية خارجية",
    "outdoor gazebos & backyard canopies": "برجولات ومظلات حدائق",
    "outdoor kitchen & grilling accessories": "إكسسوارات مطبخ وشواء خارجي",
    "outdoor kitchen kits": "أطقم مطابخ خارجية",
    "outdoor kitchen modules & parts": "وحدات وأجزاء مطابخ خارجية",
    "outdoor light chains": "سلاسل إضاءة خارجية",
    "outdoor pendant lamps": "مصابيح معلقة خارجية",
    "outdoor planters & plant pots": "أحواض وأصص نباتات خارجية",
    "outdoor privacy screens & shades": "فواصل ومظلات خصوصية خارجية",
    "outdoor seating": "جلسات خارجية",
    "outdoor table lamps": "مصابيح طاولة خارجية",
    "outdoor umbrellas & bases": "مظلات شمسية وقواعدها",
    "outdoor wall lamps": "مصابيح حائط خارجية",
    "over-the-toilet shelf": "رف تخزين فوق المرحاض",
    "pair of armrests": "زوج مساند ذراع",
    "paper & media storage boxes": "صناديق حفظ أوراق ووسائط",
    "pencil cup": "حامل أقلام",
    "picnic blanket": "بطانية نزهات",
    "picture & photo frames": "إطارات وبراويز صور",
    "pillow inserts": "حشوات وسائد",
    "pillow protectors": "واقيات وسائد",
    "placemats, tablemats & coasters": "مفارش تقديم وقواعد أكواب",
    "plant stands": "حوامل نباتات",
    "plant supplies & accessories": "مستلزمات العناية بالنباتات",
    "plastic storage boxes": "صناديق تخزين بلاستيكية",
    "pop-up sink stopper": "سدادة حوض بضغطة",
    "pot holders & oven mitts": "مساكات قدور وقفازات فرن",
    "pre-cut countertops": "أسطح مطبخ مقصوصة مسبقًا",
    "rack for kitchen island": "رف تعليق لجزيرة المطبخ",
    "rattan armchairs": "كراسي فوتيه راتان",
    "rattan ottomans": "بوفات راتان",
    "rechargeable lamps": "مصابيح قابلة لإعادة الشحن",
    "reclining chairs": "كراسي استرخاء قابلة للإمالة (ريكلاينر)",
    "room divider": "فاصل غرف",
    "round mirrors": "مرايا دائرية",
    "round rugs": "سجاد دائري",
    "round tables": "طاولات دائرية",
    "rug flatwoven, in/outdoor": "سجادة منسوجة مسطحة (داخلي/خارجي)",
    "runners & small rugs": "مشايات وسجاد صغير",
    "sunnersta kitchenette": "مطبخ صغير متكامل (SUNNERSTA)",
    "scented candles": "شموع معطرة",
    "sectional sleeper sofas": "كنب ركنة يتحول لسرير",
    "sectionals": "كنب ركنة",
    "self watering plant pots": "أصص نباتات ذاتية الري",
    "semi-recessed sink with water trap": "حوض نصف غاطس مع مصيدة مياه",
    "sheepskin, cowhide & faux fur rugs": "سجاد فرو وجلد طبيعي وصناعي",
    "shelf unit": "وحدة رفوف",
    "shelf unit, indoor/outdoor": "وحدة رفوف (داخلي/خارجي)",
    "shelving unit with 2 cabinets": "وحدة رفوف مع خزانتين",
    "shelving unit with cabinet": "وحدة رفوف مع خزانة",
    "shelving unit, outdoor": "وحدة رفوف خارجية",
    "shoe boxes & organizers": "صناديق ومنظمات أحذية",
    "shoe cabinets": "خزائن أحذية",
    "shoe racks & stands": "رفوف وحوامل أحذية",
    "shopping bags & reusable tote bags": "حقائب تسوق قابلة لإعادة الاستخدام",
    "shower chair": "كرسي استحمام",
    "shower curtains": "ستائر استحمام",
    "sink base cabinets": "خزائن سفلية للحوض",
    "sink shelf/corner shelf": "رف حوض / رف زاوية",
    "sink w water trap/faucet": "حوض مع مصيدة مياه وخلاط",
    "sink with water trap": "حوض مع مصيدة مياه",
    "slatted mattress base with legs": "قاعدة مرتبة خشبية شرائحية بأرجل",
    "sleeper sofa beds": "كنب يتحول لسرير",
    "sofa beds with chaise": "كنب سرير مع شيزلونج",
    "sofas with chaise": "كنب مع شيزلونج",
    "spotlights": "كشافات إضاءة موجهة (سبوت لايت)",
    "spring & hybrid mattresses": "مراتب سوست وهجينة",
    "standing desks": "مكاتب قابلة لتعديل الارتفاع (وقوف/جلوس)",
    "step stool": "مقعد صعود صغير",
    "step stool with handrail": "مقعد صعود مع مقبض يد",
    "step stool with handrail, 2-steps": "سلم صغير بدرجتين ومقبض يد",
    "stool": "مقعد بدون ظهر (ستول)",
    "stool with storage": "مقعد ستول مع مساحة تخزين",
    "stool, set of 2": "مقعد ستول (طقم من قطعتين)",
    "storage bench w/towel rail+4 hooks": "بنش تخزين مع حامل مناشف و4 خطافات",
    "storage benches": "مقاعد تخزين (بنش)",
    "storage box": "صندوق تخزين",
    "storage box and privacy screen": "صندوق تخزين مع فاصل خصوصية",
    "storage box, outdoor": "صندوق تخزين خارجي",
    "storage pocket for bed": "جيب تخزين جانبي للسرير",
    "storage shelves & racks": "رفوف وحوامل تخزين",
    "storage shelves & shelving units": "وحدات رفوف وتخزين",
    "storage stool": "مقعد تخزين",
    "string lights": "سلاسل إضاءة ديكورية",
    "tv & media storage": "وحدات تلفزيون وتخزين وسائط",
    "table & desk systems": "أنظمة طاولات ومكاتب",
    "table and sit/stand support": "طاولة مع داعم جلوس ووقوف",
    "table lamps": "مصابيح طاولة (أباجورة)",
    "table lights": "إضاءة طاولة",
    "tablecloths & runners": "مفارش ومشايات طاولات",
    "textiles for kids": "مفروشات للأطفال",
    "three-seat sofas": "كنب 3 مقاعد",
    "throw": "غطاء خفيف (شال أريكة)",
    "throw pillow covers": "أغطية وسائد ديكورية",
    "toiletry bags, accessory bags & more travel bag organizers": "حقائب مستلزمات السفر والإكسسوارات",
    "towel holder": "حامل مناشف",
    "towel rack with suction cup": "حامل مناشف بالشفط",
    "towel rail": "قضيب تعليق مناشف",
    "towel rail, self-adhesive": "قضيب مناشف ذاتي اللصق",
    "towel stand": "حامل مناشف قائم",
    "towels": "مناشف",
    "travel accessories": "إكسسوارات سفر",
    "trolley with lid": "عربة تخزين بغطاء",
    "twin beds & single beds": "أسرّة فردية",
    "unscented candles": "شموع غير معطرة",
    "upholstered bed frame with mattress": "إطار سرير منجّد مع مرتبة",
    "upholstered beds": "أسرّة منجّدة",
    "utility cart": "عربة استخدامات متعددة",
    "vanity cabinets with sink": "وحدات حوض حمام مع خزانة",
    "vanity mirrors": "مرايا تسريحة وحمام",
    "vanity mirrors with lights": "مرايا تسريحة بإضاءة",
    "wall storage": "تخزين حائطي",
    "wall accents": "لمسات ديكورية للحائط",
    "wall art": "لوحات فنية للحائط",
    "wall cabinet w shelves/glass door": "خزانة حائطية برفوف وباب زجاجي",
    "wall clocks": "ساعات حائط",
    "wall decoration": "ديكور حائط",
    "wall decoration, set of 2": "ديكور حائط (طقم من قطعتين)",
    "wall lights": "إضاءة حائط (أبليك)",
    "wall mirrors": "مرايا حائط",
    "wall open cabinet": "خزانة حائطية مفتوحة",
    "wall shelf with 5 hooks": "رف حائطي مع 5 خطافات",
    "wall shelf with towel rail": "رف حائطي مع حامل مناشف",
    "wall shelves": "رفوف حائطية",
    "wall-mounted tables": "طاولات مثبتة على الحائط",
    "water trap, 1 bowl": "مصيدة مياه لحوض واحد",
    "water trap, 2 bowls": "مصيدة مياه لحوضين",
    "watering can": "إبريق ري النباتات",
    "window blinds and shades": "ستائر شرائح ورول للنوافذ",
    "work bench": "طاولة عمل (بنش)",
    "bathroom": "وحدات حمام",
    "kitchen": "وحدات مطبخ",
    "kitchenette": "مطبخ صغير متكامل",
    "lighting": "نظام إضاءة",
    "modular kitchen": "مطبخ وحدات جاهزة",
    "section shelving unit": "وحدة رفوف متعددة الأقسام",
    "sliding door system": "نظام أبواب منزلقة",
    "stands & benches": "حوامل ومقاعد",
    "storage system": "نظام تخزين متكامل",
    "system": "نظام وحدات متكامل",
    "äspinge kitchenette": "مطبخ صغير متكامل (ÄSPINGE)",
}

# ---------------------------------------------------------------------------
# 5. Color / Spec Token & Phrase Mapping
# ---------------------------------------------------------------------------
COLOR_PHRASES_AR: list[tuple[str, str]] = [
    ("white stained oak effect", "بلوط مصبوغ أبيض"),
    ("stained oak effect", "بلوط مصبوغ"),
    ("stained ash veneer", "قشرة رماد مصبوغة"),
    ("dark gray-brown", "رمادي بني داكن"),
    ("dark grey-brown", "رمادي بني داكن"),
    ("light gray-green", "رمادي مخضر فاتح"),
    ("dark yellow-green", "أصفر مخضر داكن"),
    ("gray-turquoise", "رمادي فيروزي"),
    ("yellow-beige", "أصفر بيج"),
    ("yellow-brown", "أصفر بني"),
    ("yellow-green", "أصفر مخضر"),
    ("green-gray", "أخضر رمادي"),
    ("gray-green", "رمادي مخضر"),
    ("gray-brown", "رمادي بني"),
    ("gray-beige", "رمادي بيج"),
    ("gray-blue", "رمادي مزرق"),
    ("red-orange", "أحمر برتقالي"),
    ("brown-pink", "بني وردي"),
    ("golden brown", "بني ذهبي"),
    ("black-brown", "بني داكن مائل للأسود"),
    ("light bamboo", "بامبو فاتح"),
    ("light beige", "بيج فاتح"),
    ("light brown", "بني فاتح"),
    ("light gray", "رمادي فاتح"),
    ("light green", "أخضر فاتح"),
    ("light blue", "أزرق فاتح"),
    ("light orange", "برتقالي فاتح"),
    ("dark beige", "بيج داكن"),
    ("dark gray", "رمادي داكن"),
    ("dark blue", "أزرق داكن"),
    ("dark green", "أخضر داكن"),
    ("medium gray", "رمادي متوسط"),
    ("bright lilac", "ليلكي زاهي"),
    ("high gloss", "لامع"),
    ("high-gloss", "لامع"),
    ("black marble effect", "مظهر رخام أسود"),
    ("white marble effect", "مظهر رخام أبيض"),
    ("marble effect", "مظهر رخام"),
    ("stone effect", "مظهر حجر"),
    ("wood effect", "مظهر خشب"),
    ("oak effect", "مظهر بلوط"),
    ("walnut effect", "مظهر جوز"),
    ("birch effect", "مظهر بتولا"),
    ("oak veneer", "قشرة بلوط"),
    ("birch veneer", "قشرة بتولا"),
    ("clear glass", "زجاج شفاف"),
    ("mirror glass", "زجاج مرآة"),
    ("stainless steel", "ستانلس ستيل"),
    ("copper color", "لون نحاسي"),
    ("brass color", "لون نحاسي أصفر"),
    ("zinc plated", "مطلي بالزنك"),
    ("battery operated", "يعمل بالبطارية"),
    ("top-down bottom-up", "فتح علوي وسفلي"),
    ("anchor/unlock function", "خاصية تثبيت وفتح الأمان"),
    ("with built-in damper", "مع مخمد إغلاق مدمج"),
    ("with pocket spring mattress", "مع مرتبة سوست جيبية"),
    ("with foam mattress", "مع مرتبة فوم"),
    ("with sliding doors", "مع أبواب منزلقة"),
    ("with doors", "مع أبواب"),
    ("with headboard", "مع لوحة رأس سرير"),
    ("with headrest", "مع مسند رأس"),
    ("with open end", "مع طرف مفتوح"),
    ("with storage", "مع مساحة تخزين"),
    ("with chaise", "مع شيزلونج"),
    ("with armrest", "مع مسند ذراع"),
    ("with frame", "مع إطار"),
    ("with fringes", "مع شراشيب"),
    ("white frame", "إطار أبيض"),
    ("white dotted", "منقط بالأبيض"),
    ("indoor/outdoor", "داخلي / خارجي"),
    ("in/outdoor", "داخلي / خارجي"),
    ("medium firm", "صلابة متوسطة"),
    ("extra firm", "شديد الصلابة"),
    ("fresh grass", "عشب أخضر منعش"),
    ("crisp mint", "نعناع منعش"),
    ("half-round", "نصف دائري"),
    ("mother-in-law's tongue", "نبات جلد النمر (سانسيفيريا)"),
    ("assorted species plants", "نباتات متنوعة الأنواع"),
    ("assorted colors", "ألوان متنوعة"),
    ("antique stain", "صبغة خشب عتيق"),
    ("swivel chair", "كرسي دوار"),
    ("add-on unit", "وحدة إضافية"),
    ("aluminum color", "لون ألومنيوم"),
    ("scandinavian woods", "أخشاب إسكندنافية"),
    ("sweet pea", "بازلاء الزهور العطرية"),
    ("banana leaves", "أوراق الموز"),
    ("candle-shaped", "على شكل شمعة"),
    ("donut-shaped", "على شكل دونات"),
    ("self-adhesive", "ذاتي اللصق"),
    ("wall-mounted", "مثبت على الحائط"),
    ("high-pile", "وبر عالٍ"),
    ("low-pile", "وبر منخفض"),
    ("pale pink", "وردي باهت"),
    ("smoky gray", "رمادي دخاني"),
    ("smoked oak", "بلوط مدخن"),
    ("cast iron", "حديد زهر"),
    ("nickel-plated", "مطلي بالنيكل"),
    ("chrome-plated", "مطلي بالكروم"),
    ("self watering", "ذاتي الري"),
    ("2-stem", "بساقين"),
    ("mother-of-pearl color", "لون عرق اللؤلؤ"),
    ("mother-of-pearl", "عرق اللؤلؤ"),
]

COLOR_WORDS_AR: dict[str, str] = {
    "white": "أبيض",
    "black": "أسود",
    "gray": "رمادي",
    "grey": "رمادي",
    "beige": "بيج",
    "brown": "بني",
    "blue": "أزرق",
    "green": "أخضر",
    "red": "أحمر",
    "yellow": "أصفر",
    "pink": "وردي",
    "orange": "برتقالي",
    "purple": "بنفسجي",
    "lilac": "ليلكي",
    "turquoise": "تركواز",
    "anthracite": "أنثراسيت",
    "natural": "طبيعي",
    "cream": "كريمي",
    "ivory": "عاجي",
    "gold": "ذهبي",
    "silver": "فضي",
    "bronze": "برونزي",
    "brass": "نحاسي",
    "copper": "نحاسي",
    "rust": "صدئ (تيراكوتا)",
    "chestnut": "كستنائي",
    "multicolor": "متعدد الألوان",
    "patterned": "منقوش",
    "clear": "شفاف",
    "glass": "زجاج",
    "mirror": "مرآة",
    "wood": "خشب",
    "softwood": "خشب لين",
    "oak": "بلوط",
    "walnut": "جوز",
    "birch": "بتولا",
    "pine": "صنوبر",
    "bamboo": "بامبو",
    "rattan": "راتان",
    "laminate": "لامينيت",
    "veneer": "قشرة خشب",
    "felt": "لباد",
    "textile": "نسيج قماشي",
    "metal": "معدن",
    "steel": "فولاذ",
    "matte": "مطفي",
    "gloss": "لامع",
    "effect": "مظهر",
    "light": "فاتح",
    "dark": "داكن",
    "medium": "متوسط",
    "dimmable": "قابل للتعتيم",
    "outdoor": "خارجي",
    "indoor": "داخلي",
    "firm": "صلب",
    "plush": "مريح ناعم",
    "soft": "ناعم",
    "full": "مزدوج وسط",
    "berries": "توت",
    "yellowhammer": "أصفر ذهبي",
    "guinea": "بني كستنائي",
    "corner": "زاوية",
    "chaise": "شيزلونج",
    "storage": "تخزين",
    "frame": "إطار",
    "door": "باب",
    "doors": "أبواب",
    "drawer": "درج",
    "drawers": "أدراج",
    "shelf": "رف",
    "shelves": "رفوف",
    "inserts": "وحدات داخلية",
    "hooks": "خطافات",
    "armchairs": "كراسي فوتيه",
    "bench": "بنش",
    "chairs": "كراسي",
    "pegboard": "لوحة تعليق",
    "screw": "برغي",
    "mount": "تثبيت",
    "clamp": "مشبك",
    "end": "نهاية",
    "protectors": "واقيات",
    "wave": "مموّج",
    "shaped": "مشكل",
    "box": "صندوق",
    "with": "مع",
    "and": "و",
    "gallon": "جالون",
    "oz": "أونصة",
    "piece": "قطعة",
    "pieces": "قطع",
    "pair": "زوج",
    "bowl": "حوض",
    "bowls": "أحواض",
    "seat": "مقاعد",
    "spots": "سبوتات",
    "steps": "درجات",
    "wicks": "فتائل",
    "trck": "مسارات",
    "acacia": "أكاسيا",
    "adhesive": "لاصق",
    "aluminum": "ألومنيوم",
    "analog": "عقارب (أنالوج)",
    "anchor": "تثبيت",
    "antique": "عتيق",
    "apple": "تفاح",
    "arched": "مقوس",
    "armrests": "مساند ذراع",
    "ash": "خشب الدردار (آش)",
    "aspen": "خشب الحور",
    "assorted": "متنوع",
    "back": "خلفي",
    "ball": "كرة",
    "banana": "موز",
    "beech": "خشب الزان",
    "bergamot": "برغموت",
    "board": "لوح",
    "bonsai": "بونساي",
    "bright": "زاهي",
    "candle": "شمعة",
    "candy": "حلوى",
    "cane": "خيزران (قصب)",
    "cast": "مصبوب",
    "cat": "قط",
    "cedarwood": "خشب الأرز",
    "ceiling": "سقف",
    "centerset": "تركيب مركزي",
    "chair": "كرسي",
    "charcoal": "فحمي",
    "check": "مربعات",
    "chrome": "كروم",
    "circle": "دائرة",
    "coir": "ألياف جوز الهند",
    "color": "لون",
    "colors": "ألوان",
    "concrete": "خرسانة",
    "cont": "حاوية",
    "container": "حاوية",
    "cork": "فلين",
    "cotton": "قطن",
    "counter": "كاونتر",
    "cypress": "سرو",
    "deep": "عميق",
    "diamond": "ماسي",
    "digital": "رقمي",
    "dish": "أطباق",
    "donut": "دونات",
    "dot": "منقط",
    "dotted": "منقط",
    "drainer": "مصفاة",
    "drill": "حفر",
    "drnr": "مصفاة",
    "eucalyptus": "كافور (أوكالبتوس)",
    "eye": "عين",
    "fabric": "قماش",
    "faucet": "خلاط مياه",
    "fittings": "مستلزمات تثبيت",
    "flatwoven": "منسوج مسطح",
    "flower": "زهرة",
    "foldable": "قابل للطي",
    "foliated": "مورق",
    "frog": "ضفدع",
    "frosted": "مصنفر",
    "function": "وظيفة",
    "galvanized": "مجلفن",
    "geranium": "إبرة الراعي",
    "ghost": "شبح",
    "globe": "كروي",
    "grass": "عشب",
    "hand": "يد",
    "handmade": "صناعة يدوية",
    "hanging": "معلق",
    "hardwire": "توصيل كهربائي مباشر",
    "hardwired": "توصيل كهربائي مباشر",
    "height": "ارتفاع",
    "high": "عالٍ",
    "hldr": "حامل",
    "hook": "خطاف",
    "house": "منزل",
    "hyacinth": "ياسنت مائي",
    "in": "في",
    "included": "مشمول",
    "installation": "تركيب",
    "iron": "حديد",
    "jar": "برطمان",
    "jasmine": "ياسمين",
    "jute": "خيش (جوت)",
    "king": "كينج (كبير جدًا)",
    "kit": "طقم",
    "kitch": "مطبخ",
    "laminated": "مصفح (لامينيت)",
    "lantern": "فانوس",
    "large": "كبير",
    "leaf": "ورقة شجر",
    "leaves": "أوراق شجر",
    "left": "يسار",
    "limestone": "حجر جيري",
    "linen": "كتان",
    "lively": "حيوي",
    "low": "منخفض",
    "mesh": "شبكي",
    "mixed": "مختلط",
    "monstera": "مونستيرا",
    "moose": "غزال",
    "mounted": "مثبت",
    "neoriental": "شرقي حديث",
    "nickel": "نيكل",
    "no": "بدون",
    "of": "من",
    "off": "إيقاف",
    "on": "تشغيل",
    "opal": "أبيض أوبال",
    "orchid": "أوركيد",
    "oval": "بيضاوي",
    "pale": "باهت",
    "pattern": "نقشة",
    "pea": "بازلاء",
    "pearl": "لؤلؤي",
    "pewter": "قصدير داكن",
    "pile": "وبر",
    "plant": "نبات",
    "plants": "نباتات",
    "plastic": "بلاستيك",
    "plated": "مطلي",
    "plywood": "خشب أبلكاش",
    "polished": "مصقول لامع",
    "poplar": "خشب الحور",
    "pumpkin": "يقطين",
    "queen": "كوين (كبير)",
    "rabbit": "أرنب",
    "right": "يمين",
    "roll": "رول",
    "rose": "وردي",
    "round": "دائري",
    "rubberwood": "خشب المطاط",
    "sand": "رملي",
    "seagrass": "أعشاب بحرية",
    "sedge": "قصب البردي",
    "self": "ذاتي",
    "set": "طقم",
    "shaped": "مشكل",
    "shlf": "رف",
    "side": "جانبي",
    "silicone": "سيليكون",
    "single": "فردي",
    "sleeper": "يتحول لسرير",
    "smart": "ذكي",
    "smoked": "مدخن",
    "smoky": "دخاني",
    "species": "أنواع",
    "spider": "عنكبوت",
    "spotted": "منقط",
    "stain": "صبغة",
    "stained": "مصبوغ",
    "stem": "ساق",
    "stripe": "مخطط",
    "style": "نمط",
    "succulent": "نبات عصاري",
    "sweet": "حلو",
    "swivel": "دوار",
    "table": "طاولة",
    "terracotta": "تيراكوتا (فخار)",
    "terrazzo": "تيرازو",
    "tilting": "قابل للإمالة",
    "track": "مسار",
    "transparent": "شفاف",
    "tube": "أنبوب",
    "twin": "فردي (Twin)",
    "unit": "وحدة",
    "unlock": "فتح",
    "vanilla": "فانيليا",
    "velvet": "مخمل",
    "vetiver": "نجيل الهند",
    "wall": "حائط",
    "warm": "دافئ",
    "water": "ماء",
    "wax": "شمع",
    "widespread": "تركيب متباعد",
    "woods": "أخشاب",
    "worm": "دودة",
}

# Proper IKEA textile / finish series names kept readable in Latin script
IKEA_SERIES_NAMES: set[str] = {
    "axstad", "blekinge", "bodbyn", "bomstad", "diseröd", "djuparp",
    "enköping", "fridtuna", "fällsvik", "glassvik", "glose", "grann",
    "gransel", "gräsnäs", "gunnared", "hakebo", "hanviken", "havstorp",
    "hedeviken", "hillared", "jonsbyn", "kabbarp", "karlshov", "katorp",
    "kelinge", "kilanda", "knisa", "knäbäck", "kulsta", "lappviken",
    "laxviken", "lerhyttan", "letafors", "luröy", "lyngör", "lönset",
    "mörtviken", "naggen", "nickebo", "nisseholm", "nolhaga", "nordberget",
    "nordvalla", "näsfjället", "orrsta", "ostvik", "ryrane", "saljen",
    "samsala", "selsviken", "sinarp", "sindvik", "skartofta", "skiftebo",
    "smeviken", "stubbarp", "sutterviken", "tallmyra", "tibbleby", "tistorp",
    "tonerud", "tresund", "upplöv", "valevåg", "vallstena", "vannareid",
    "veddinge", "vedhamn", "vesteröy", "viarp", "vissle", "voxtorp",
    "vågstranda", "ågotnes", "åsvang",
}

_RX_GLUED_BRAND = re.compile(r"^([A-ZÅÄÖÜØÆ0-9][A-ZÅÄÖÜØÆ0-9/\s\-&]+?)([A-Z][a-z].*)$")
_RX_SPACE_BRAND = re.compile(r"^([A-ZÅÄÖÜØÆ0-9]{2,}(?:\s*/\s*[A-ZÅÄÖÜØÆ0-9]{2,})*)\s+([a-z].*)$")


def split_furniture_type_brand(value: str) -> tuple[str, str]:
    """Split glued IKEA series prefix from furniture_type (e.g. 'BEKVÄMKitchen cart')."""
    s = str(value or "").strip()
    m = _RX_GLUED_BRAND.match(s)
    if m and not m.group(1).endswith(" "):
        return m.group(1).strip(), m.group(2).strip()
    m2 = _RX_SPACE_BRAND.match(s)
    if m2:
        return m2.group(1).strip(), m2.group(2).strip()
    return "", s


def translate_category(category_id: str, fallback: str = "") -> str:
    return CATEGORY_AR.get(str(category_id).strip(), fallback or str(category_id))


def translate_subcategory(value: str) -> str:
    s = str(value or "").strip()
    return SUBCATEGORY_AR.get(s.lower(), s)


def translate_material(value: str) -> str:
    s = str(value or "").strip()
    return MATERIAL_AR.get(s.lower(), s)


def translate_upholstery(value: str) -> str:
    s = str(value or "").strip()
    return UPHOLSTERY_AR.get(s.lower(), s)


def translate_finish_type(value: str) -> str:
    s = str(value or "").strip()
    return FINISH_TYPE_AR.get(s.lower(), s)


def translate_bed_size(value: str) -> str:
    s = str(value or "").strip()
    return BED_SIZE_AR.get(s.lower(), s)


def translate_firmness(value: str) -> str:
    s = str(value or "").strip()
    return FIRMNESS_AR.get(s.lower(), s)


def translate_configuration(value: str) -> str:
    s = str(value or "").strip()
    low = s.lower()
    if low in CONFIGURATION_PART_AR:
        return CONFIGURATION_PART_AR[low]
    if ", " in low:
        parts = [CONFIGURATION_PART_AR.get(p.strip(), p.strip()) for p in low.split(",")]
        return "، ".join(parts)
    return s


def translate_furniture_type(value: str) -> str:
    s = str(value or "").strip()
    if not s or s == "Same":
        return s
    brand, part = split_furniture_type_brand(s)
    part_ar = FURNITURE_TYPE_PART_AR.get(part.lower())
    if part_ar:
        return f"{brand} — {part_ar}" if brand else part_ar
    return s


def _translate_color_segment(seg: str) -> str:
    out = seg.strip()
    if not out:
        return out
    # Normalize shorthand like "w/storage" or "w chaise"
    out = re.sub(r"\bw/\s*", "with ", out, flags=re.IGNORECASE)
    out = re.sub(r"\bw\s+(?=[a-zA-Z])", "with ", out, flags=re.IGNORECASE)
    out = out.replace("+", " and ")

    for en, ar in COLOR_PHRASES_AR:
        rx = re.compile(rf"\b{re.escape(en)}\b", re.IGNORECASE)
        out = rx.sub(ar, out)

    def _replace_tok(match: re.Match[str]) -> str:
        tok = match.group(0)
        lw = tok.lower()
        if lw in IKEA_SERIES_NAMES:
            return tok
        if lw in COLOR_WORDS_AR:
            return COLOR_WORDS_AR[lw]
        if "-" in lw:
            parts = lw.split("-")
            if all(p in COLOR_WORDS_AR for p in parts):
                return " ".join(COLOR_WORDS_AR[p] for p in parts)
        return tok

    out = re.sub(r"\b[A-Za-zÅÄÖÜØÆåäöüøæ]+(?:-[A-Za-zÅÄÖÜØÆåäöüøæ]+)*\b", _replace_tok, out)
    out = re.sub(r"\s{2,}", " ", out).strip()
    return out


def translate_color_spec(value: str) -> str:
    s = str(value or "").strip()
    if not s:
        return s
    # Keep pure dimension strings (e.g. 12 ¼", 2'3"x6'7") intact
    if re.fullmatch(r"""[\d\s½¼¾⅛⅜⅝⅞⅓⅔xX'"°./\-]+""", s):
        return s
    # Expand shorthand "w/" before splitting on "/"
    s = re.sub(r"\bw/\s*", "with ", s, flags=re.IGNORECASE)
    if "/" in s:
        # Preserve "in/outdoor" / "indoor/outdoor" as a unit first
        protected = re.sub(r"indoor/outdoor|in/outdoor", "داخلي أو خارجي", s, flags=re.IGNORECASE)
        if "/" in protected:
            parts = [_translate_color_segment(p) for p in protected.split("/")]
            return " / ".join(p for p in parts if p)
        return _translate_color_segment(protected)
    return _translate_color_segment(s)


def build_labels_map(values: list[Any], translator) -> dict[str, str]:
    """Return {original_value: arabic_label} preserving original values untouched."""
    return {str(v): translator(str(v)) for v in (values or []) if str(v).strip()}


def translate_filters_payload(filters_data: dict[str, Any]) -> dict[str, Any]:
    """Attach a centralized `labels_ar` map to `/furniture/filters` without mutating values."""
    out = dict(filters_data)
    out["labels_ar"] = {
        "category": translate_category(filters_data.get("category", ""), filters_data.get("category_name", "")),
        "subcategories": build_labels_map(filters_data.get("subcategories", []), translate_subcategory),
        "furniture_types": build_labels_map(filters_data.get("furniture_types", []), translate_furniture_type),
        "materials": build_labels_map(filters_data.get("materials", []), translate_material),
        "upholstery_materials": build_labels_map(filters_data.get("upholstery_materials", []), translate_upholstery),
        "finish_types": build_labels_map(filters_data.get("finish_types", []), translate_finish_type),
        "colors": build_labels_map(filters_data.get("colors", []), translate_color_spec),
        "configurations": build_labels_map(filters_data.get("configurations", []), translate_configuration),
        "bed_sizes": build_labels_map(filters_data.get("bed_sizes", []), translate_bed_size),
        "mattress_firmnesses": build_labels_map(filters_data.get("mattress_firmnesses", []), translate_firmness),
    }
    return out


def _translate_specs_string(specs: str) -> str:
    s = str(specs or "").strip()
    if not s:
        return ""
    spec_parts = [p.strip() for p in s.split("·")]
    tr_parts = []
    for idx, p in enumerate(spec_parts):
        if idx == 0:
            tr_parts.append(translate_material(p))
        elif p.endswith("-seat"):
            num = p.replace("-seat", "").strip()
            tr_parts.append(f"{num} مقاعد")
        else:
            tr_parts.append(translate_color_spec(p))
    return " · ".join(tr_parts)


def _translate_variant_item(item: dict[str, Any]) -> dict[str, Any]:
    row = dict(item)
    row["category_ar"] = translate_subcategory(item.get("category", ""))
    row["furniture_type_ar"] = translate_furniture_type(item.get("furniture_type", ""))
    row["material_ar"] = translate_material(item.get("material", ""))
    row["secondary_material_ar"] = translate_material(item.get("secondary_material", "")) if item.get("secondary_material") not in (None, "", "None") else ""
    row["color_ar"] = translate_color_spec(item.get("color", "")) if item.get("color") else ""
    row["upholstery_ar"] = translate_upholstery(item.get("upholstery_material", "")) if item.get("upholstery_material") not in (None, "", "none") else ""
    row["finish_ar"] = translate_finish_type(item.get("finish_type", "")) if item.get("finish_type") not in (None, "", "standard") else ""
    row["bed_size_ar"] = translate_bed_size(item.get("bed_size", "")) if item.get("bed_size") not in (None, "", "none") else ""
    row["firmness_ar"] = translate_firmness(item.get("mattress_firmness", "")) if item.get("mattress_firmness") not in (None, "", "none") else ""
    row["configuration_ar"] = translate_configuration(item.get("configuration", "")) if item.get("configuration") not in (None, "", "standard") else ""
    row["ui_category_ar"] = CATEGORY_AR.get(item.get("ui_category_id", ""), item.get("ui_category_name", ""))
    row["specifications_ar"] = _translate_specs_string(item.get("specifications", ""))
    return row


def translate_recommendations_payload(rec_data: dict[str, Any]) -> dict[str, Any]:
    """Attach Arabic display fields (`category_ar`, `furniture_type_ar`, `material_ar`, `specifications_ar`)
    while preserving all original English fields."""
    out = dict(rec_data)
    out["recommendations"] = [_translate_variant_item(item) for item in rec_data.get("recommendations", [])]
    return out


def translate_product_details_payload(detail_data: dict[str, Any]) -> dict[str, Any]:
    """Attach Arabic display fields for product details, variants, and image gallery."""
    out = dict(detail_data)
    if detail_data.get("selected_variant"):
        out["selected_variant"] = _translate_variant_item(detail_data["selected_variant"])
    out["variants"] = [_translate_variant_item(v) for v in detail_data.get("variants", [])]
    gallery = []
    for img in detail_data.get("images", []):
        g = dict(img)
        g["color_ar"] = translate_color_spec(img.get("color", "")) if img.get("color") else ""
        gallery.append(g)
    out["images"] = gallery
    return out


def audit_translation_coverage(df) -> dict[str, Any]:
    """Audit 100% translation coverage against actual catalog DataFrame."""
    cats = sorted({str(v).strip() for v in df["ui_category_id"].dropna() if str(v).strip()})
    subs = sorted({str(v).strip() for v in df["sub_category"].dropna() if str(v).strip()})
    ftypes = sorted({str(v).strip() for v in df["furniture_type"].dropna() if str(v).strip() and str(v).strip() != "Same"})
    mats = sorted({str(v).strip() for v in df["primary_material"].dropna() if str(v).strip()})
    uphs = sorted({str(v).strip() for v in df["upholstery_material"].dropna() if str(v).strip()})
    fins = sorted({str(v).strip() for v in df["finish_type"].dropna() if str(v).strip()})
    cfgs = sorted({str(v).strip() for v in df["configuration"].dropna() if str(v).strip()})
    beds = sorted({str(v).strip() for v in df["bed_size"].dropna() if str(v).strip()})
    firms = sorted({str(v).strip() for v in df["mattress_firmness"].dropna() if str(v).strip()})

    untranslated: dict[str, list[str]] = {
        "categories": [c for c in cats if c not in CATEGORY_AR],
        "subcategories": [s for s in subs if s.lower() not in SUBCATEGORY_AR],
        "furniture_types": [ft for ft in ftypes if split_furniture_type_brand(ft)[1].lower() not in FURNITURE_TYPE_PART_AR],
        "materials": [m for m in mats if m.lower() not in MATERIAL_AR],
        "upholstery": [u for u in uphs if u.lower() not in UPHOLSTERY_AR],
        "finish_types": [f for f in fins if f.lower() not in FINISH_TYPE_AR],
        "configurations": [c for c in cfgs if translate_configuration(c) == c and c.lower() not in CONFIGURATION_PART_AR],
        "bed_sizes": [b for b in beds if b.lower() not in BED_SIZE_AR],
        "mattress_firmnesses": [m for m in firms if m.lower() not in FIRMNESS_AR],
    }

    total_items = len(cats) + len(subs) + len(ftypes) + len(mats) + len(uphs) + len(fins) + len(cfgs) + len(beds) + len(firms)
    missing_items = sum(len(v) for v in untranslated.values())
    translated_items = total_items - missing_items
    coverage_pct = round((translated_items / total_items) * 100.0, 2) if total_items else 100.0

    # Check unused keys in static dictionaries
    unused = {
        "subcategories": sorted(set(SUBCATEGORY_AR.keys()) - {s.lower() for s in subs}),
        "furniture_type_parts": sorted(set(FURNITURE_TYPE_PART_AR.keys()) - {split_furniture_type_brand(ft)[1].lower() for ft in ftypes}),
        "materials": sorted(set(MATERIAL_AR.keys()) - {m.lower() for m in mats}),
    }

    # Check duplicate Arabic labels within subcategories
    sub_rev: dict[str, list[str]] = {}
    for s in subs:
        ar = translate_subcategory(s)
        sub_rev.setdefault(ar, []).append(s)
    duplicate_sub_ar = {ar: orig for ar, orig in sub_rev.items() if len(orig) > 1}

    return {
        "total_items": total_items,
        "translated_items": translated_items,
        "missing_items": missing_items,
        "coverage_pct": coverage_pct,
        "untranslated": untranslated,
        "unused_keys": unused,
        "duplicate_subcategory_translations": duplicate_sub_ar,
    }
