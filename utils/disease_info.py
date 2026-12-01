"""
Disease Information Knowledge Base for AI-Powered Crop Disease Advisor.
Provides scientific, agricultural-extension, and ICAR-aligned details for all 15 classes:
- Pepper Bell (2 classes: Bacterial Spot, Healthy)
- Potato (3 classes: Early Blight, Late Blight, Healthy)
- Tomato (10 classes: 9 diseases + Healthy)

Provides:
- Common and scientific crop/pathogen names
- Characteristic field symptoms
- Underlying environmental/pathogenic causes
- Eco-friendly organic management & bio-controls
- Responsible chemical guidance (cautioning local label compliance)
- Long-term prevention & cultural practices
"""

from typing import Dict, Any, List

DISEASE_DATABASE: Dict[str, Dict[str, Any]] = {
    "Pepper__bell___Bacterial_spot": {
        "crop": "Bell Pepper (Capsicum annuum)",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "pathogen": "Xanthomonas campestris pv. vesicatoria (Bacterium)",
        "symptoms": [
            "Small, circular, water-soaked, yellowish-green spots on leaves.",
            "Lesions enlarge to 3-5 mm, turning dark brown to black with greasy appearance.",
            "Severe infection leads to widespread leaf yellowing, blistering, and severe premature defoliation.",
            "Stems and fruit develop raised, rough, wart-like brown scabs."
        ],
        "causes": [
            "Warm temperatures (24°C to 30°C) combined with high relative humidity (>85%).",
            "Water splashing from overhead irrigation or rain that carries bacteria onto leaves.",
            "Infected seed lots or volunteer nightshade weeds serving as host reservoirs."
        ],
        "organic_management": [
            "Spray certified organic copper hydroxide or copper octanoate formulations at early onset.",
            "Apply bio-fungicides containing Bacillus subtilis or Pseudomonas fluorescens as foliar sprays.",
            "Use cold-pressed neem seed oil (0.5% concentration) as a preventative surface deterrent."
        ],
        "chemical_management": [
            "Apply fixed copper bactericides tank-mixed with Mancozeb (per agricultural department recommendations).",
            "Spray Streptomycin sulphate + Tetracycline combinations where approved by local agricultural extension.",
            "Strictly follow local pesticide label directions, safety wear, and observe mandatory Pre-Harvest Intervals (PHI)."
        ],
        "prevention": [
            "Use certified disease-free, hot-water treated seeds (50°C for 25 minutes).",
            "Avoid overhead sprinkler irrigation; transition to ground drip irrigation.",
            "Maintain a 2 to 3-year crop rotation schedule away from Solanaceous crops (tomato, potato, eggplant).",
            "Sanitize pruning shears and remove crop debris immediately after harvest."
        ],
        "references": "ICAR - Indian Institute of Horticultural Research (IIHR); TNAU Agritech Portal; FAO Plant Protection Guidelines."
    },

    "Pepper__bell___healthy": {
        "crop": "Bell Pepper (Capsicum annuum)",
        "condition": "Healthy Leaf",
        "is_healthy": True,
        "pathogen": "None (Plant is in optimal physiological health)",
        "symptoms": [
            "Vibrant, uniform green foliage with smooth blade texture.",
            "No necrotic spots, lesions, chlorosis, curling, or mite webbing.",
            "Turgid leaf structure with robust petiole attachment."
        ],
        "causes": [
            "Optimal soil fertility, balanced N-P-K nutrition, proper watering, and good sunlight."
        ],
        "organic_management": [
            "Maintain soil organic matter by incorporating well-decomposed farmyard manure (FYM) or vermicompost.",
            "Apply diluted Panchagavya or Jeevamrutha every 15-20 days to strengthen immunity.",
            "Ensure regular prophylactic sprays of neem cake extract to repel early insect vectors."
        ],
        "chemical_management": [
            "No chemical pesticides or bactericides needed.",
            "Provide balanced water-soluble micronutrient foliar spray (Zinc, Boron) during flowering stage if needed."
        ],
        "prevention": [
            "Continue regular monitoring for aphids, thrips, and mites.",
            "Maintain mulch cover to regulate soil temperature and conserve moisture.",
            "Provide adequate row spacing (60 cm x 45 cm) for proper air circulation."
        ],
        "references": "ICAR Extension Bulletins; National Institute of Plant Health Management (NIPHM)."
    },

    "Potato___Early_blight": {
        "crop": "Potato (Solanum tuberosum)",
        "condition": "Early Blight",
        "is_healthy": False,
        "pathogen": "Alternaria solani (Fungus)",
        "symptoms": [
            "Dark brown to black necrotic spots with characteristic concentric rings ('target-board' or 'bullseye' appearance).",
            "Lesions typically start on older, lower leaves and progress upwards.",
            "Yellow chlorotic halos surround spots as fungal toxins diffuse into tissue.",
            "Leaves turn brittle, curl, dry out, and drop prematurely."
        ],
        "causes": [
            "Alternating periods of heavy dew or rain followed by warm, dry weather (24°C - 29°C).",
            "Nutrient-stressed plants (especially nitrogen deficiency) are much more susceptible.",
            "Overwintered fungal spores persisting in infected plant debris or soil."
        ],
        "organic_management": [
            "Foliar spray of Trichoderma harzianum or Trichoderma viride bio-agent formulation.",
            "Bordeaux mixture (1%) spray at the very first sight of concentric spots.",
            "Neem-based formulations (Azadirachtin 1500 ppm) at 3-5 ml/L of water."
        ],
        "chemical_management": [
            "Protective contact fungicides: Mancozeb 75% WP (2-2.5 g/L) or Chlorothalonil 75% WP.",
            "Systemic curative options: Azoxystrobin, Difenoconazole, or Pyraclostrobin.",
            "Alternate chemical groups to prevent fungal fungicide resistance. Always consult local Krishi Vigyan Kendra (KVK)."
        ],
        "prevention": [
            "Plant certified disease-free seed tubers.",
            "Practice minimum 3-year crop rotation with non-solanaceous crops (cereals, legumes).",
            "Ensure adequate, balanced potassium and nitrogen soil fertilization to avoid crop stress.",
            "Destroy and bury all post-harvest crop vines and residues."
        ],
        "references": "ICAR - Central Potato Research Institute (CPRI), Shimla; TNAU Agritech Portal."
    },

    "Potato___Late_blight": {
        "crop": "Potato (Solanum tuberosum)",
        "condition": "Late Blight",
        "is_healthy": False,
        "pathogen": "Phytophthora infestans (Oomycete)",
        "symptoms": [
            "Water-soaked, pale to dark green irregular lesions appearing near leaf tips and margins.",
            "Lesions rapidly expand, turning dark purplish-brown or black in cool, moist conditions.",
            "Delicate white cottony mildew growth visible on the undersides of infected leaves during humid mornings.",
            "Entire foliage collapses rapidly ('field looks frosted or scorched'), emitting a distinct decaying odor."
        ],
        "causes": [
            "High relative humidity (>90%) accompanied by cool to moderate temperatures (12°C - 20°C).",
            "Continuous fog, drizzle, or prolonged leaf wetness.",
            "Wind-blown sporangia from neighboring infected potato or tomato fields."
        ],
        "organic_management": [
            "Prophylactic spray of Bordeaux mixture (1%) before the onset of monsoon/cloudy weather.",
            "Copper oxychloride 50% WP (2.5 g/L) approved under organic IPM standards.",
            "Bio-control foliar sprays with Pseudomonas fluorescens."
        ],
        "chemical_management": [
            "Prophylactic: Mancozeb 75% WP (2.5 g/L) or Propineb 70% WP.",
            "Curative/Systemic: Metalaxyl 8% + Mancozeb 64% WP (2.5 g/L), Cymoxanil + Mancozeb, or Dimethomorph.",
            "Apply promptly upon blight forecasting warnings. Respect harvest withholding periods."
        ],
        "prevention": [
            "Use certified late-blight resistant potato cultivars (e.g., Kufri Girdhari, Kufri Himalini).",
            "High ridging / earthing-up to prevent zoospores from washing down into tubers.",
            "Destroy volunteer potato plants and cull piles before the planting season.",
            "Avoid excessive overhead irrigation."
        ],
        "references": "ICAR - Central Potato Research Institute (CPRI); CIP (International Potato Center)."
    },

    "Potato___healthy": {
        "crop": "Potato (Solanum tuberosum)",
        "condition": "Healthy Leaf",
        "is_healthy": True,
        "pathogen": "None (Plant foliage is healthy and active)",
        "symptoms": [
            "Lush, dark green compound leaves with upright and vigorous growth.",
            "No necrotic lesions, water-soaking, bullseye spots, or mildew.",
            "Uniform canopy structure indicating healthy photosynthesis and tuber filling."
        ],
        "causes": [
            "Well-drained loose sandy-loam soil, balanced nutrient availability, and optimal moisture."
        ],
        "organic_management": [
            "Top-dress with well-rotted compost and bio-fertilizers (Azotobacter, Phosphobacteria).",
            "Maintain regular soil moisture without waterlogging to support healthy tuber bulking.",
            "Spray liquid seaweed extract or humic acid for balanced vegetative growth."
        ],
        "chemical_management": [
            "No curative chemicals required.",
            "Apply prophylactic micronutrient foliar spray (Zinc Sulphate 0.5% + Boric Acid 0.1%) if deficiency history exists."
        ],
        "prevention": [
            "Regular scouting of lower leaf surfaces for aphid colonies and early blight spots.",
            "Earthing-up at 30-35 days after planting to protect expanding tubers from greening and pests.",
            "Maintain strict field hygiene and sanitation."
        ],
        "references": "ICAR - CPRI Potato Package of Practices; Directorate of Plant Protection, Quarantine & Storage (DPPQ&S)."
    },

    "Tomato_Bacterial_spot": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Bacterial Spot",
        "is_healthy": False,
        "pathogen": "Xanthomonas perforans / Xanthomonas vesicatoria (Bacteria)",
        "symptoms": [
            "Small (less than 3 mm), dark, greasy, water-soaked spots on leaves.",
            "Spots become angular, dark brown with a distinct yellow halo around borders.",
            "Centers of older spots frequently tear or drop out, creating a 'shot-hole' appearance.",
            "Severe defoliation exposes developing tomatoes to sunscald."
        ],
        "causes": [
            "High humidity, splashing rain, overhead irrigation, and temperatures between 25°C - 32°C.",
            "Contaminated seeds or infected transplant seedlings."
        ],
        "organic_management": [
            "Foliar spray with Copper Hydroxide or Copper Sulfate pentahydrate formulations.",
            "Apply biological control agent Bacillus amyloliquefaciens or Pseudomonas fluorescens.",
            "Spray 5% neem seed kernel extract (NSKE) to boost surface protection."
        ],
        "chemical_management": [
            "Tank-mix copper bactericide with Mancozeb to enhance control over copper-tolerant bacterial strains.",
            "Streptocycline (100 ppm, approx 1 g in 10 L water) spray where permitted by local state advisories.",
            "Avoid foliar sprays during intense heat to prevent phytotoxicity."
        ],
        "prevention": [
            "Always purchase certified disease-free seeds or hot-water treat seeds (50°C for 25 min).",
            "Use drip irrigation rather than overhead sprinklers.",
            "Disinfect stakes, trellis wires, and transplant trays with 10% sodium hypochlorite solution.",
            "Rotate crops for at least 2 years away from tomatoes, peppers, and eggplants."
        ],
        "references": "ICAR - Indian Institute of Horticultural Research (IIHR); University of Florida IFAS Extension."
    },

    "Tomato_Early_blight": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Early Blight",
        "is_healthy": False,
        "pathogen": "Alternaria linariae / Alternaria solani (Fungus)",
        "symptoms": [
            "Circular to angular brown spots on older lower leaves displaying clear concentric rings.",
            "Surrounding tissue turns bright chlorotic yellow, leading to premature leaf drop.",
            "Dark brown, sunken, leathery cankers develop on stems at the soil line (collar rot in seedlings).",
            "Sunken dark lesions at the stem-end of green and ripe tomato fruits."
        ],
        "causes": [
            "Warm, humid weather (24°C - 30°C) with heavy morning dews or frequent rainfall.",
            "Stressed, heavily bearing, or nitrogen-deficient tomato vines."
        ],
        "organic_management": [
            "Foliar application of Trichoderma viride (10 g/L) or Bacillus subtilis.",
            "Spray Bordeaux mixture (1%) or Copper Oxychloride 50 WP (2.5 g/L).",
            "Apply bio-dynamically prepared cow urine spray (10% diluted) with neem leaf extract."
        ],
        "chemical_management": [
            "Protective sprays: Chlorothalonil 75 WP or Mancozeb 75 WP (2 g/L).",
            "Curative systemic fungicides: Difenoconazole 25 EC (1 ml/L), Tebuconazole, or Pyraclostrobin.",
            "Observe label PHI intervals (typically 3 to 7 days before harvest)."
        ],
        "prevention": [
            "Prune lower leaves (bottom 30 cm) once plants are established to prevent soil splash.",
            "Stake and trellis tomato plants to elevate canopy and maximize air movement.",
            "Apply clean straw or plastic mulch around plant bases to suppress soil-borne fungal spores.",
            "Strict 3-year crop rotation."
        ],
        "references": "ICAR - IIHR Bengaluru; TNAU Agritech Portal; Cornell University Vegetable MD Online."
    },

    "Tomato_Late_blight": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Late Blight",
        "is_healthy": False,
        "pathogen": "Phytophthora infestans (Oomycete)",
        "symptoms": [
            "Large, irregular, water-soaked, greasy-looking greenish-black lesions on leaves and stems.",
            "Under high humidity, a delicate white frosty sporulation appears on the undersides of leaves.",
            "Whole foliage rapidly collapses and wilts within 3 to 5 days under favorable cool, wet conditions.",
            "Fruits develop large, firm, greasy brown lesions that make them unmarketable."
        ],
        "causes": [
            "Cool, cloudy, and wet weather (temperatures 15°C - 22°C with humidity > 90%).",
            "Prolonged periods of leaf wetness and proximity to infected potato/tomato fields."
        ],
        "organic_management": [
            "Immediate protective application of Bordeaux mixture (1%) or Copper Hydroxide.",
            "Prune severely affected branches and dispose in deep burial pits (do not compost).",
            "Foliar sprays with bio-formulations of Trichoderma."
        ],
        "chemical_management": [
            "Contact fungicides: Mancozeb 75 WP (2.5 g/L) or Chlorothalonil.",
            "Systemic curative oomyceticides: Cymoxanil + Mancozeb, Metalaxyl-M + Mancozeb, or Dimethomorph.",
            "Apply immediately when regional disease forecasting alerts are issued."
        ],
        "prevention": [
            "Plant late blight-resistant varieties (e.g., Arka Rakshak, Arka Samrat).",
            "Provide ample plant spacing and eliminate surrounding wild Solanum weeds.",
            "Always use drip irrigation to prevent leaves from staying wet overnight.",
            "Destroy infected crop residue immediately."
        ],
        "references": "ICAR - IIHR Package of Practices; Penn State Extension Plant Disease Management."
    },

    "Tomato_Leaf_Mold": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Leaf Mold",
        "is_healthy": False,
        "pathogen": "Passalora fulva / Fulvia fulva (Fungus)",
        "symptoms": [
            "Pale green to distinct yellowish spots with indefinite margins on the upper leaf surface.",
            "Olive-green to velvety brown mold growth on the corresponding lower leaf surface.",
            "Leaves curl upwards, turn brown, wither, and drop prematurely.",
            "Predominantly affects foliage in high-humidity greenhouse or polyhouse environments."
        ],
        "causes": [
            "Extremely high relative humidity (>85%) with temperatures between 20°C - 26°C.",
            "Poor ventilation, dense vegetative canopies, and shade."
        ],
        "organic_management": [
            "Potassium bicarbonate or baking soda spray (5 g/L) with horticultural oil to raise surface pH.",
            "Copper octanoate (copper soap) or sulfur-based sprays.",
            "Bacillus amyloliquefaciens microbial bio-fungicide sprays."
        ],
        "chemical_management": [
            "Foliar fungicides: Chlorothalonil, Mancozeb, or Difenoconazole.",
            "Azoxystrobin or Boscalid if disease persists under greenhouse conditions.",
            "Follow pesticide rotation to avoid resistance development."
        ],
        "prevention": [
            "Maximize greenhouse or polyhouse ventilation with exhaust fans and louvers.",
            "Increase plant spacing and prune suckers to improve internal canopy airflow.",
            "Keep humidity below 80% if growing in polyhouses or protected structures.",
            "Clean and sanitize polyhouse plastic and metal frames between cropping cycles."
        ],
        "references": "University of Minnesota Extension; ICAR - Directorate of Onion and Garlic / Protected Cultivation Bulletins."
    },

    "Tomato_Septoria_leaf_spot": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Septoria Leaf Spot",
        "is_healthy": False,
        "pathogen": "Septoria lycopersici (Fungus)",
        "symptoms": [
            "Numerous small, circular spots (1.5 - 3 mm diameter) with dark brown margins and grayish-white centers.",
            "Tiny black specks (pycnidia - fungal fruiting bodies) visibly embedded within the pale center of spots.",
            "Starts on the oldest lower leaves right after fruit set and advances rapidly upwards.",
            "Heavily infected leaves turn completely yellow, wither, and drop, causing severe plant defoliation."
        ],
        "causes": [
            "Moderate temperatures (20°C - 25°C) combined with extended periods of rain, fog, or dew.",
            "Spores splashed from infested soil debris onto lower leaves by raindrops."
        ],
        "organic_management": [
            "Foliar sprays of Copper Oxychloride (2.5 g/L) or Copper Hydroxide.",
            "Bio-fungicide spray of Bacillus subtilis or Trichoderma viride.",
            "Prune infected bottom leaves as soon as first spots appear."
        ],
        "chemical_management": [
            "Standard protective sprays: Mancozeb 75 WP (2 g/L) or Chlorothalonil 75 WP (2 g/L).",
            "Systemic sprays: Azoxystrobin, Difenoconazole, or Tebuconazole.",
            "Apply at 7 to 10-day intervals during wet weather periods."
        ],
        "prevention": [
            "Maintain deep mulch (organic straw or agricultural plastic) under tomato plants to block splash.",
            "Never work among or prune tomato vines when leaves are wet.",
            "Practice 3-year crop rotation without solanaceous crops.",
            "Thoroughly clean field debris and deep-plow soil after harvesting."
        ],
        "references": "ICAR - Indian Agricultural Research Institute (IARI); Missouri Botanical Garden Plant Diagnostics."
    },

    "Tomato_Spider_mites_Two_spotted_spider_mite": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Two-Spotted Spider Mites",
        "is_healthy": False,
        "pathogen": "Tetranychus urticae (Arachnid / Plant Pest)",
        "symptoms": [
            "Fine white to yellow stippling (tiny flecks) across the upper leaf blade.",
            "Leaves take on a bronze, dusty, or bleached pale yellow appearance.",
            "Fine, silky webbing spun across leaf undersides, petiole junctions, and growing tips.",
            "Leaves dry out, turn brown, and drop; plants become severely stunted."
        ],
        "causes": [
            "Hot, dry, and dusty weather (temperatures > 30°C and low relative humidity).",
            "Over-application of broad-spectrum synthetic pyrethroid insecticides that kill natural predatory mites."
        ],
        "organic_management": [
            "Release predatory mites (Phytoseiulus persimilis or Neoseiulus californicus).",
            "Spray Cold-Pressed Neem Oil (3-5 ml/L) mixed with a mild organic soap emulsifier.",
            "Spray Horticultural soap or Wettable Sulfur (2 g/L; do not spray sulfur within 30 days of oil sprays)."
        ],
        "chemical_management": [
            "Specific acaricides/miticides: Spiromesifen 22.9 SC (1 ml/L) or Abamectin 1.9 EC (0.5 ml/L).",
            "Hexythiazox or Fenpyroximate per local label recommendations.",
            "Thorough coverage of leaf undersides is mandatory for effective control."
        ],
        "prevention": [
            "Spray water jets onto leaf undersides to knock down mite colonies and raise micro-humidity.",
            "Keep field borders and access lanes free of dust and weeds.",
            "Avoid excessive nitrogen fertilizers, which produce lush vegetative tissue favored by mites."
        ],
        "references": "ICAR - National Bureau of Agricultural Insect Resources (NBAIR); UC IPM Pest Management Guidelines."
    },

    "Tomato__Target_Spot": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Target Spot",
        "is_healthy": False,
        "pathogen": "Corynespora cassiicola (Fungus)",
        "symptoms": [
            "Small, pinpoint, water-soaked brown lesions on upper leaf surfaces.",
            "Lesions enlarge into circular spots with pale brown centers and dark concentric rings.",
            "Unlike early blight, target spot lesions are scattered throughout the canopy, not just lower leaves.",
            "Leaves turn chlorotic and drop; lesions on green fruit appear dark, pitted, and deeply sunken."
        ],
        "causes": [
            "Warm temperatures (20°C - 28°C) paired with high humidity and prolonged moisture.",
            "Dense canopy hindering sun penetration and airflow."
        ],
        "organic_management": [
            "Foliar sprays of copper-based formulations (Copper Hydroxide or Copper Sulfate).",
            "Biological foliar treatments with Trichoderma harzianum or Bacillus subtilis.",
            "Systematic removal of infected canopy leaves to enhance internal sunlight."
        ],
        "chemical_management": [
            "Protectant sprays: Mancozeb 75 WP or Chlorothalonil 75 WP.",
            "Systemic fungicides: Azoxystrobin + Difenoconazole, Boscalid, or Fluxapyroxad.",
            "Rotate fungicides with different FRAC (Fungicide Resistance Action Committee) codes."
        ],
        "prevention": [
            "Ensure proper vine trellising and sucker pruning.",
            "Maintain wider spacing between rows to accelerate leaf drying.",
            "Avoid overhead irrigation, especially late in the afternoon.",
            "Eliminate solanaceous weeds and volunteer crops."
        ],
        "references": "ICAR - IIHR Tomato Advisory; University of Florida IFAS Extension."
    },

    "Tomato__Tomato_YellowLeaf__Curl_Virus": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Tomato Yellow Leaf Curl Virus (TYLCV)",
        "is_healthy": False,
        "pathogen": "Tomato Yellow Leaf Curl Begomovirus (Vectored by Whitefly - Bemisia tabaci)",
        "symptoms": [
            "Severe upward curling and cupping of leaf margins.",
            "Interveinal and marginal chlorosis (leaves turn bright pale yellow).",
            "Marked reduction in leaf size, giving a stunted 'bushy' or 'bonsai-like' plant stature.",
            "Flower bud drop occurs; almost no fruit is produced if infection happens prior to flowering."
        ],
        "causes": [
            "Persistent transmission by the Silverleaf Whitefly (Bemisia tabaci).",
            "Hot, dry seasons that lead to exploding whitefly populations in surrounding crops."
        ],
        "organic_management": [
            "Install bright yellow sticky traps (30-40 traps/acre) above crop canopy to catch whiteflies.",
            "Spray cold-pressed Neem oil (5 ml/L) or 5% NSKE at weekly intervals to deter whitefly feeding.",
            "Release predatory bio-agents like Chrysoperla carnea (green lacewing) larvae.",
            "Rouge out and incinerate heavily infected virus-symptomatic plants immediately."
        ],
        "chemical_management": [
            "Note: Chemical sprays do NOT cure the virus itself; management focuses on suppressing the whitefly vector.",
            "Whitefly insecticides: Diafenthiuron 50 WP, Spiromesifen 22.9 SC, or Thiamethoxam 25 WG.",
            "Spray in early morning when whiteflies are sluggish on leaf undersides."
        ],
        "prevention": [
            "Grow TYLCV-resistant hybrids (e.g., US-618, Abhinav, Arka Rakshak).",
            "Cover nursery seedlings with 40-50 mesh insect-proof netting for the first 30 days.",
            "Establish 2-3 border rows of tall barrier crops like maize, sorghum, or pearl millet.",
            "Control alternative weed hosts (Ageratum, Parthenium, Solanum nigrum) around fields."
        ],
        "references": "ICAR - Indian Institute of Horticultural Research; World Vegetable Center (AVRDC)."
    },

    "Tomato__Tomato_mosaic_virus": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Tomato Mosaic Virus (ToMV)",
        "is_healthy": False,
        "pathogen": "Tomato Mosaic Tobamovirus (Mechanically transmitted virus)",
        "symptoms": [
            "Mottling of leaves with alternating light green, dark green, and yellow mosaic patches.",
            "Leaves may become distorted, blistered, crinkled, or narrowed into 'shoestrings' ('fern-leaf' appearance).",
            "Plant growth is stunted, and flowers fail to set fruit properly.",
            "Fruit may display uneven ripening and internal brown necrotic browning of the fruit wall."
        ],
        "causes": [
            "Extremely stable virus transmitted mechanically via hands, clothing, pruners, and stakes.",
            "Contact with tobacco products (smokers handling plants), infected seeds, and root contact."
        ],
        "organic_management": [
            "Spray skimmed milk solution (10% diluted in water) on seedlings before transplanting; milk proteins inhibit viral transmission.",
            "Immediately rogue (uproot) and burn or bury symptomatic plants to prevent manual spread.",
            "Wash hands and pruners thoroughly with 20% non-fat dry milk or trisodium phosphate (TSP) solution."
        ],
        "chemical_management": [
            "No chemical viricides exist to cure plant viral infections.",
            "Do not spray standard insecticides or fungicides expecting viral cure.",
            "Ensure strict sanitation and seedling hygiene."
        ],
        "prevention": [
            "Plant certified ToMV-resistant tomato varieties (designated with 'Tm-2' resistance gene).",
            "Strictly forbid tobacco smoking or chewing near tomato fields or nursery sheds.",
            "Disinfect all tools, trays, and stakes in 10% household bleach before reuse.",
            "Deep-plow or rotate fields to allow root debris to completely decompose."
        ],
        "references": "ICAR - Indian Agricultural Research Institute (IARI); Extension Plant Pathology, UC Davis."
    },

    "Tomato_healthy": {
        "crop": "Tomato (Solanum lycopersicum)",
        "condition": "Healthy Leaf",
        "is_healthy": True,
        "pathogen": "None (Plant foliage is physiologically sound)",
        "symptoms": [
            "Uniformly green, turgid leaflets without spots, lesions, chlorosis, or curl.",
            "Healthy pubescence (leaf hairs) visible on stems and leaf undersides.",
            "Normal leaflet expansion and vigorous vegetative branching."
        ],
        "causes": [
            "Balanced soil fertility, appropriate soil moisture, adequate sunlight (6-8 hours daily), and absence of pathogen vectors."
        ],
        "organic_management": [
            "Continue applying well-rotted vermicompost or compost tea every 3-4 weeks.",
            "Apply prophylactic bi-weekly sprays of Panchagavya (3%) to enhance systemic plant resistance.",
            "Maintain neem-based preventative sprays to prevent vector colonization."
        ],
        "chemical_management": [
            "No chemical pesticides or fungicides are needed.",
            "Foliar spray of water-soluble calcium nitrate (0.5%) and Boron during fruit set to prevent blossom-end rot."
        ],
        "prevention": [
            "Maintain consistent drip irrigation schedule to avoid plant moisture stress.",
            "Prune bottom suckers and train vines to maintain excellent aeration.",
            "Routinely inspect leaf undersides for early signs of mites, whiteflies, or blight spots."
        ],
        "references": "ICAR - National Research Centre for Integrated Pest Management (NCIPM); TNAU Agritech Portal."
    }
}


def get_disease_info(class_name: str) -> Dict[str, Any]:
    """
    Retrieves complete advisory information for a given class name.
    Falls back gracefully if an unknown class is passed.

    Args:
        class_name: Folder/class name string (e.g. 'Potato___Early_blight')

    Returns:
        Dict[str, Any]: Detailed information dictionary.
    """
    if class_name in DISEASE_DATABASE:
        return DISEASE_DATABASE[class_name]

    # Fallback for unrecognized class names
    clean_title = class_name.replace("___", " - ").replace("__", " - ").replace("_", " ")
    return {
        "crop": "Unknown Agricultural Crop",
        "condition": clean_title,
        "is_healthy": "healthy" in class_name.lower(),
        "pathogen": "Not specified in knowledge base",
        "symptoms": [
            f"Observed leaf abnormalities consistent with {clean_title}.",
            "Inspect foliage carefully for discoloration, spotting, or leaf wilt."
        ],
        "causes": ["Environmental stress, pathogens, or insect vector activity."],
        "organic_management": [
            "Apply neem-based organic repellents.",
            "Isolate affected plants and maintain strict field sanitation."
        ],
        "chemical_management": [
            "Consult local agricultural extension officer (Krishi Vigyan Kendra) for exact chemical recommendations."
        ],
        "prevention": [
            "Practice regular crop rotation, balanced irrigation, and certified seed selection."
        ],
        "references": "Agricultural Extension Diagnostic Portal."
    }


def get_all_classes() -> List[str]:
    """Returns a list of all 15 supported class keys."""
    return list(DISEASE_DATABASE.keys())
