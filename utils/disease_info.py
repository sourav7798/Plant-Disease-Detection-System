"""
Plant Disease Information Database
Contains detailed info about 38 plant disease classes from PlantVillage dataset
"""

DISEASE_CLASSES = [
    'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___Cedar_apple_rust', 'Apple___healthy',
    'Blueberry___healthy', 'Cherry_(including_sour)___Powdery_mildew', 'Cherry_(including_sour)___healthy',
    'Corn_(maize)___Cercospora_leaf_spot', 'Corn_(maize)___Common_rust', 'Corn_(maize)___Northern_Leaf_Blight',
    'Corn_(maize)___healthy', 'Grape___Black_rot', 'Grape___Esca_(Black_Measles)',
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
    'Orange___Haunglongbing_(Citrus_greening)', 'Peach___Bacterial_spot', 'Peach___healthy',
    'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
    'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
    'Raspberry___healthy', 'Soybean___healthy',
    'Squash___Powdery_mildew', 'Strawberry___Leaf_scorch', 'Strawberry___healthy',
    'Tomato___Bacterial_spot', 'Tomato___Early_blight', 'Tomato___Late_blight',
    'Tomato___Leaf_Mold', 'Tomato___Septoria_leaf_spot',
    'Tomato___Spider_mites_(Two-spotted_spider_mite)', 'Tomato___Target_Spot',
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
]

DISEASE_INFO = {
    'Apple___Apple_scab': {
        'name': 'Apple Scab',
        'plant': 'Apple',
        'scientific_name': 'Venturia inaequalis',
        'severity': 'Moderate',
        'symptoms': 'Olive-green to brown velvety spots on leaves. Dark, scabby lesions on fruit surface. Leaves may curl and drop prematurely.',
        'cause': 'Fungal infection caused by Venturia inaequalis. Spreads through wind-dispersed spores in spring.',
        'treatment': 'Apply fungicides (captan, myclobutanil) during spring. Remove fallen leaves in autumn. Plant resistant varieties like Liberty or Enterprise.',
        'prevention': 'Improve air circulation by pruning. Avoid overhead irrigation. Apply preventive fungicide sprays before rain.',
        'icon': '🍎'
    },
    'Apple___Black_rot': {
        'name': 'Apple Black Rot',
        'plant': 'Apple',
        'scientific_name': 'Botryosphaeria obtusa',
        'severity': 'High',
        'symptoms': 'Purple spots on leaves that enlarge with brown centers. Fruit develops brown-to-black expanding lesions. Cankers on branches.',
        'cause': 'Fungal pathogen Botryosphaeria obtusa that overwinters in mummified fruits and dead bark.',
        'treatment': 'Prune out cankers and dead wood. Remove mummified fruits. Apply captan or thiophanate-methyl fungicides.',
        'prevention': 'Maintain tree vigor through proper fertilization. Remove all dead wood and mummified fruit. Keep orchard clean.',
        'icon': '🍎'
    },
    'Apple___Cedar_apple_rust': {
        'name': 'Cedar Apple Rust',
        'plant': 'Apple',
        'scientific_name': 'Gymnosporangium juniperi-virginianae',
        'severity': 'Moderate',
        'symptoms': 'Bright orange-yellow spots on upper leaf surface. Tube-like structures on leaf undersides. Fruit may develop similar lesions.',
        'cause': 'Fungus requiring two hosts: apple and eastern red cedar (juniper). Spores travel by wind between hosts.',
        'treatment': 'Apply fungicides (myclobutanil, mancozeb) at pink bud stage. Remove nearby cedar trees if possible.',
        'prevention': 'Plant resistant apple varieties. Remove galls from cedar trees in early spring. Maintain distance from junipers.',
        'icon': '🍎'
    },
    'Apple___healthy': {
        'name': 'Healthy Apple',
        'plant': 'Apple',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms. Leaves are uniformly green with no spots or discoloration.',
        'cause': 'Plant is healthy with no pathogen infection detected.',
        'treatment': 'No treatment needed. Continue regular care and monitoring.',
        'prevention': 'Maintain proper watering, fertilization, and pruning schedule. Monitor regularly for early signs of disease.',
        'icon': '🍏'
    },
    'Corn_(maize)___Cercospora_leaf_spot': {
        'name': 'Cercospora Leaf Spot (Gray Leaf Spot)',
        'plant': 'Corn (Maize)',
        'scientific_name': 'Cercospora zeae-maydis',
        'severity': 'High',
        'symptoms': 'Rectangular gray-brown lesions bounded by leaf veins. Lesions may coalesce causing large necrotic areas. Lower leaves affected first.',
        'cause': 'Fungal infection favored by warm, humid conditions. Survives in crop residue.',
        'treatment': 'Apply foliar fungicides (strobilurin, triazole) at VT-R1 stage. Rotate crops away from corn.',
        'prevention': 'Use resistant hybrids. Practice crop rotation. Reduce surface residue through tillage.',
        'icon': '🌽'
    },
    'Corn_(maize)___Common_rust': {
        'name': 'Common Rust',
        'plant': 'Corn (Maize)',
        'scientific_name': 'Puccinia sorghi',
        'severity': 'Moderate',
        'symptoms': 'Small, circular to elongated brown pustules on both leaf surfaces. Pustules may appear on husks and stalks.',
        'cause': 'Fungal pathogen Puccinia sorghi. Spores carried by wind from southern regions.',
        'treatment': 'Apply fungicides if infection is severe before tasseling. Use resistant hybrids for future plantings.',
        'prevention': 'Plant resistant hybrids. Early planting to avoid peak spore periods. Scout fields regularly.',
        'icon': '🌽'
    },
    'Corn_(maize)___Northern_Leaf_Blight': {
        'name': 'Northern Leaf Blight',
        'plant': 'Corn (Maize)',
        'scientific_name': 'Exserohilum turcicum',
        'severity': 'High',
        'symptoms': 'Long, elliptical gray-green lesions (1-6 inches). Lesions start on lower leaves and progress upward. Severe cases cause premature death.',
        'cause': 'Fungal pathogen surviving in crop debris. Favored by moderate temperatures and heavy dew.',
        'treatment': 'Apply foliar fungicides at early infection. Rotate crops. Use resistant hybrids.',
        'prevention': 'Plant resistant varieties. Rotate with non-host crops. Manage crop residue.',
        'icon': '🌽'
    },
    'Corn_(maize)___healthy': {
        'name': 'Healthy Corn',
        'plant': 'Corn (Maize)',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms detected. Leaves are uniformly green and vigorous.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue standard agricultural practices.',
        'prevention': 'Maintain proper nutrition, irrigation, and pest management.',
        'icon': '🌽'
    },
    'Grape___Black_rot': {
        'name': 'Black Rot',
        'plant': 'Grape',
        'scientific_name': 'Guignardia bidwellii',
        'severity': 'High',
        'symptoms': 'Tan circular lesions with dark borders on leaves. Fruit turns brown, shrivels into hard black mummies.',
        'cause': 'Fungal infection from Guignardia bidwellii. Overwinters in mummified berries and infected canes.',
        'treatment': 'Apply fungicides (mancozeb, myclobutanil) from bud break through veraison. Remove mummified fruit.',
        'prevention': 'Sanitation is critical. Remove all mummies and infected debris. Ensure good air circulation.',
        'icon': '🍇'
    },
    'Tomato___Bacterial_spot': {
        'name': 'Bacterial Spot',
        'plant': 'Tomato',
        'scientific_name': 'Xanthomonas vesicatoria',
        'severity': 'High',
        'symptoms': 'Small, water-soaked spots on leaves that turn brown with yellow halos. Raised, scab-like spots on fruit.',
        'cause': 'Bacterial pathogen spread by rain splash, contaminated seed, and infected transplants.',
        'treatment': 'Apply copper-based bactericides. Remove severely infected plants. Use certified disease-free seed.',
        'prevention': 'Use resistant varieties. Avoid overhead irrigation. Practice crop rotation (2-3 years).',
        'icon': '🍅'
    },
    'Tomato___Early_blight': {
        'name': 'Early Blight',
        'plant': 'Tomato',
        'scientific_name': 'Alternaria solani',
        'severity': 'Moderate',
        'symptoms': 'Dark brown concentric ring spots (target-like) on lower leaves. Leaves yellow and drop. Fruit may develop dark, leathery spots.',
        'cause': 'Fungal infection by Alternaria solani. Favored by warm, humid conditions and stressed plants.',
        'treatment': 'Apply chlorothalonil or mancozeb fungicides. Remove affected lower leaves. Mulch around plants.',
        'prevention': 'Rotate crops. Stake plants for air circulation. Water at base, not overhead. Use resistant varieties.',
        'icon': '🍅'
    },
    'Tomato___Late_blight': {
        'name': 'Late Blight',
        'plant': 'Tomato',
        'scientific_name': 'Phytophthora infestans',
        'severity': 'Critical',
        'symptoms': 'Large, dark water-soaked lesions on leaves. White fuzzy growth on leaf undersides. Fruit develops firm, dark, greasy spots.',
        'cause': 'Oomycete pathogen Phytophthora infestans. The same organism that caused the Irish Potato Famine.',
        'treatment': 'Apply fungicides immediately (chlorothalonil, mancozeb). Remove and destroy infected plants. Do not compost.',
        'prevention': 'Use resistant varieties. Avoid overhead watering. Ensure good air circulation. Monitor weather forecasts.',
        'icon': '🍅'
    },
    'Tomato___Leaf_Mold': {
        'name': 'Leaf Mold',
        'plant': 'Tomato',
        'scientific_name': 'Passalora fulva',
        'severity': 'Moderate',
        'symptoms': 'Pale green to yellowish spots on upper leaf surface. Olive-green to brown velvety mold on lower surface.',
        'cause': 'Fungal pathogen favored by high humidity (>85%) and moderate temperatures in greenhouse conditions.',
        'treatment': 'Improve ventilation. Reduce humidity. Apply fungicides if severe. Remove heavily infected leaves.',
        'prevention': 'Maintain humidity below 85%. Space plants adequately. Use resistant varieties. Ensure good air flow.',
        'icon': '🍅'
    },
    'Tomato___Septoria_leaf_spot': {
        'name': 'Septoria Leaf Spot',
        'plant': 'Tomato',
        'scientific_name': 'Septoria lycopersici',
        'severity': 'Moderate',
        'symptoms': 'Numerous small circular spots with dark borders and gray-white centers. Tiny black dots (pycnidia) visible in centers.',
        'cause': 'Fungal pathogen that survives on infected debris. Spread by rain splash and overhead irrigation.',
        'treatment': 'Apply chlorothalonil or copper fungicides. Remove infected lower leaves. Mulch to prevent splash.',
        'prevention': 'Crop rotation. Avoid overhead watering. Remove plant debris. Stake plants for air circulation.',
        'icon': '🍅'
    },
    'Tomato___Spider_mites_(Two-spotted_spider_mite)': {
        'name': 'Spider Mites',
        'plant': 'Tomato',
        'scientific_name': 'Tetranychus urticae',
        'severity': 'Moderate',
        'symptoms': 'Fine stippling on leaves. Leaves turn yellow-bronze. Fine webbing on leaf undersides. Plant may defoliate.',
        'cause': 'Two-spotted spider mites thrive in hot, dry conditions. They feed on plant cell contents.',
        'treatment': 'Spray with insecticidal soap or neem oil. Use miticides for severe infestations. Introduce predatory mites.',
        'prevention': 'Maintain adequate moisture. Avoid dusty conditions. Monitor regularly with hand lens. Encourage beneficial insects.',
        'icon': '🍅'
    },
    'Tomato___Target_Spot': {
        'name': 'Target Spot',
        'plant': 'Tomato',
        'scientific_name': 'Corynespora cassiicola',
        'severity': 'Moderate',
        'symptoms': 'Brown spots with concentric rings and yellow halos. Affects leaves, stems, and fruit. Lower leaves affected first.',
        'cause': 'Fungal pathogen Corynespora cassiicola. Favored by warm, wet conditions.',
        'treatment': 'Apply fungicides (chlorothalonil, azoxystrobin). Remove infected plant material. Improve air circulation.',
        'prevention': 'Rotate crops. Space plants properly. Avoid overhead irrigation. Use mulch.',
        'icon': '🍅'
    },
    'Tomato___Tomato_Yellow_Leaf_Curl_Virus': {
        'name': 'Yellow Leaf Curl Virus',
        'plant': 'Tomato',
        'scientific_name': 'TYLCV (Begomovirus)',
        'severity': 'Critical',
        'symptoms': 'Severe leaf curling upward. Yellowing of leaf margins. Stunted growth. Flower drop and reduced fruit set.',
        'cause': 'Viral infection transmitted by whiteflies (Bemisia tabaci). Cannot be cured once infected.',
        'treatment': 'Remove and destroy infected plants immediately. Control whitefly populations with insecticides or sticky traps.',
        'prevention': 'Use resistant varieties. Control whiteflies. Use reflective mulches. Install insect-proof netting.',
        'icon': '🍅'
    },
    'Tomato___Tomato_mosaic_virus': {
        'name': 'Tomato Mosaic Virus',
        'plant': 'Tomato',
        'scientific_name': 'ToMV (Tobamovirus)',
        'severity': 'High',
        'symptoms': 'Light and dark green mosaic pattern on leaves. Leaves may be distorted or fern-like. Fruit may show internal browning.',
        'cause': 'Viral infection spread mechanically through contaminated tools, hands, and seed. Extremely stable virus.',
        'treatment': 'No cure available. Remove infected plants. Disinfect all tools with 10% bleach solution.',
        'prevention': 'Use certified virus-free seed. Wash hands before handling plants. Disinfect tools. Use resistant varieties.',
        'icon': '🍅'
    },
    'Tomato___healthy': {
        'name': 'Healthy Tomato',
        'plant': 'Tomato',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms. Uniform green color with no spots, curling, or discoloration.',
        'cause': 'Plant is healthy.',
        'treatment': 'No treatment needed. Continue regular care.',
        'prevention': 'Maintain consistent watering, proper nutrition, and good garden hygiene.',
        'icon': '🍅'
    },
    'Potato___Early_blight': {
        'name': 'Early Blight',
        'plant': 'Potato',
        'scientific_name': 'Alternaria solani',
        'severity': 'Moderate',
        'symptoms': 'Dark brown circular spots with concentric rings on older leaves. Leaves yellow and die. Tubers may develop dry, dark, sunken lesions.',
        'cause': 'Fungal pathogen Alternaria solani. Favored by warm temperatures and alternating wet/dry periods.',
        'treatment': 'Apply chlorothalonil or mancozeb fungicides. Remove infected foliage. Harvest tubers when skin is set.',
        'prevention': 'Rotate crops (3+ years). Use certified seed potatoes. Maintain adequate fertility. Irrigate consistently.',
        'icon': '🥔'
    },
    'Potato___Late_blight': {
        'name': 'Late Blight',
        'plant': 'Potato',
        'scientific_name': 'Phytophthora infestans',
        'severity': 'Critical',
        'symptoms': 'Water-soaked lesions on leaves and stems. White mold on leaf undersides. Tubers develop reddish-brown granular rot.',
        'cause': 'Oomycete Phytophthora infestans. Spreads rapidly in cool, wet weather. Historically devastating pathogen.',
        'treatment': 'Apply fungicides immediately. Remove and destroy all infected plant material. Kill vines before harvest if infected.',
        'prevention': 'Plant certified seed. Eliminate cull piles. Ensure good drainage. Monitor weather for blight-favorable conditions.',
        'icon': '🥔'
    },
    'Potato___healthy': {
        'name': 'Healthy Potato',
        'plant': 'Potato',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease detected. Foliage is green and vigorous.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue standard care practices.',
        'prevention': 'Use certified seed, practice rotation, maintain good soil health.',
        'icon': '🥔'
    },
    'Pepper,_bell___Bacterial_spot': {
        'name': 'Bacterial Spot',
        'plant': 'Bell Pepper',
        'scientific_name': 'Xanthomonas campestris pv. vesicatoria',
        'severity': 'High',
        'symptoms': 'Small, water-soaked spots on leaves. Spots turn brown and may have yellow halos. Raised, scab-like lesions on fruit.',
        'cause': 'Bacterial pathogen spread by rain splash, wind, and contaminated seed.',
        'treatment': 'Apply copper bactericides. Remove infected plants. Avoid working in wet fields.',
        'prevention': 'Use certified seed. Practice crop rotation. Avoid overhead irrigation. Use resistant varieties.',
        'icon': '🫑'
    },
    'Pepper,_bell___healthy': {
        'name': 'Healthy Bell Pepper',
        'plant': 'Bell Pepper',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms. Plant appears healthy and vigorous.',
        'cause': 'Plant is healthy.',
        'treatment': 'No treatment needed.',
        'prevention': 'Continue regular maintenance and monitoring.',
        'icon': '🫑'
    },
    'Strawberry___Leaf_scorch': {
        'name': 'Leaf Scorch',
        'plant': 'Strawberry',
        'scientific_name': 'Diplocarpon earlianum',
        'severity': 'Moderate',
        'symptoms': 'Irregular purple spots that merge, causing burned appearance. Leaves may dry and curl. Affects older leaves first.',
        'cause': 'Fungal pathogen spread by splashing rain and overhead irrigation.',
        'treatment': 'Apply fungicides (captan, myclobutanil). Remove infected leaves. Renovate beds after harvest.',
        'prevention': 'Plant resistant varieties. Avoid overhead watering. Maintain proper spacing. Remove old infected leaves.',
        'icon': '🍓'
    },
    'Strawberry___healthy': {
        'name': 'Healthy Strawberry',
        'plant': 'Strawberry',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms detected.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue standard care.',
        'prevention': 'Maintain good cultural practices.',
        'icon': '🍓'
    },
    'Squash___Powdery_mildew': {
        'name': 'Powdery Mildew',
        'plant': 'Squash',
        'scientific_name': 'Podosphaera xanthii',
        'severity': 'Moderate',
        'symptoms': 'White powdery coating on leaf surfaces. Leaves yellow and die. Reduced fruit quality and yield.',
        'cause': 'Fungal pathogen favored by warm days, cool nights, and moderate humidity.',
        'treatment': 'Apply sulfur or potassium bicarbonate sprays. Use neem oil. Apply fungicides for severe cases.',
        'prevention': 'Plant resistant varieties. Ensure good air circulation. Avoid excess nitrogen fertilization.',
        'icon': '🎃'
    },
    'Peach___Bacterial_spot': {
        'name': 'Bacterial Spot',
        'plant': 'Peach',
        'scientific_name': 'Xanthomonas arboricola pv. pruni',
        'severity': 'High',
        'symptoms': 'Angular water-soaked spots on leaves. Spots turn purple-brown and may shot-hole. Fruit develops sunken, cracked lesions.',
        'cause': 'Bacterial pathogen spread by rain and wind. Favored by warm, wet weather.',
        'treatment': 'Apply oxytetracycline or copper sprays. Prune for air circulation. Remove severely infected branches.',
        'prevention': 'Plant resistant varieties. Avoid overhead irrigation. Maintain tree vigor through proper nutrition.',
        'icon': '🍑'
    },
    'Peach___healthy': {
        'name': 'Healthy Peach',
        'plant': 'Peach',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue regular care.',
        'prevention': 'Maintain proper pruning, nutrition, and pest management.',
        'icon': '🍑'
    },
    'Cherry_(including_sour)___Powdery_mildew': {
        'name': 'Powdery Mildew',
        'plant': 'Cherry',
        'scientific_name': 'Podosphaera clandestina',
        'severity': 'Moderate',
        'symptoms': 'White powdery patches on leaves, shoots, and fruit. Leaves may curl and distort. Fruit may crack.',
        'cause': 'Fungal pathogen favored by warm, dry conditions with cool nights.',
        'treatment': 'Apply sulfur or myclobutanil fungicides. Remove infected shoots. Improve air circulation.',
        'prevention': 'Prune for good air flow. Avoid excessive nitrogen. Use resistant varieties when available.',
        'icon': '🍒'
    },
    'Cherry_(including_sour)___healthy': {
        'name': 'Healthy Cherry',
        'plant': 'Cherry',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease detected.',
        'cause': 'Plant is healthy.',
        'treatment': 'No treatment needed.',
        'prevention': 'Continue proper orchard management.',
        'icon': '🍒'
    },
    'Grape___Esca_(Black_Measles)': {
        'name': 'Esca (Black Measles)',
        'plant': 'Grape',
        'scientific_name': 'Complex (Phaeomoniella, Phaeoacremonium spp.)',
        'severity': 'Critical',
        'symptoms': 'Tiger-stripe pattern on leaves. Dark spots on berries. Sudden vine collapse possible. Internal wood discoloration.',
        'cause': 'Complex of fungal pathogens that invade through pruning wounds.',
        'treatment': 'No effective cure. Remove severely affected vines. Trunk renewal may help mild cases.',
        'prevention': 'Protect pruning wounds. Delay pruning until late winter. Use proper pruning techniques.',
        'icon': '🍇'
    },
    'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': {
        'name': 'Leaf Blight (Isariopsis Leaf Spot)',
        'plant': 'Grape',
        'scientific_name': 'Pseudocercospora vitis',
        'severity': 'Moderate',
        'symptoms': 'Dark brown spots with yellow margins on leaves. Spots may merge causing leaf blight. Premature defoliation.',
        'cause': 'Fungal infection favored by humid conditions and poor air circulation.',
        'treatment': 'Apply copper or mancozeb fungicides. Remove infected leaves. Improve canopy management.',
        'prevention': 'Prune for air circulation. Avoid overhead irrigation. Apply preventive fungicides.',
        'icon': '🍇'
    },
    'Grape___healthy': {
        'name': 'Healthy Grape',
        'plant': 'Grape',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms detected.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue standard vineyard management.',
        'prevention': 'Maintain good canopy management and disease monitoring.',
        'icon': '🍇'
    },
    'Orange___Haunglongbing_(Citrus_greening)': {
        'name': 'Huanglongbing (Citrus Greening)',
        'plant': 'Orange',
        'scientific_name': 'Candidatus Liberibacter asiaticus',
        'severity': 'Critical',
        'symptoms': 'Asymmetric yellowing of leaves (blotchy mottle). Small, lopsided, bitter fruit. Green fruit at maturity. Tree decline.',
        'cause': 'Bacterial pathogen transmitted by Asian citrus psyllid. Most devastating citrus disease worldwide.',
        'treatment': 'No cure exists. Nutritional therapy may extend tree life. Remove severely affected trees.',
        'prevention': 'Control psyllid vectors aggressively. Use certified disease-free nursery stock. Scout regularly.',
        'icon': '🍊'
    },
    'Blueberry___healthy': {
        'name': 'Healthy Blueberry',
        'plant': 'Blueberry',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue regular care.',
        'prevention': 'Maintain acidic soil pH, proper pruning, and adequate mulching.',
        'icon': '🫐'
    },
    'Raspberry___healthy': {
        'name': 'Healthy Raspberry',
        'plant': 'Raspberry',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease detected.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue standard care.',
        'prevention': 'Proper cane management and disease monitoring.',
        'icon': '🫐'
    },
    'Soybean___healthy': {
        'name': 'Healthy Soybean',
        'plant': 'Soybean',
        'scientific_name': 'N/A',
        'severity': 'None',
        'symptoms': 'No disease symptoms.',
        'cause': 'Plant is healthy.',
        'treatment': 'Continue standard agricultural practices.',
        'prevention': 'Practice crop rotation and maintain soil health.',
        'icon': '🌱'
    }
}

def get_disease_info(class_name):
    """Get disease information by class name"""
    return DISEASE_INFO.get(class_name, {
        'name': class_name.replace('___', ' - ').replace('_', ' '),
        'plant': class_name.split('___')[0].replace('_', ' '),
        'scientific_name': 'Unknown',
        'severity': 'Unknown',
        'symptoms': 'Information not available.',
        'cause': 'Information not available.',
        'treatment': 'Consult a local agricultural expert.',
        'prevention': 'Practice good agricultural hygiene.',
        'icon': '🌿'
    })

def get_all_plants():
    """Get list of all unique plants"""
    plants = set()
    for info in DISEASE_INFO.values():
        plants.add(info['plant'])
    return sorted(list(plants))

def get_diseases_by_plant(plant_name):
    """Get all diseases for a specific plant"""
    diseases = []
    for key, info in DISEASE_INFO.items():
        if info['plant'].lower() == plant_name.lower():
            diseases.append({'key': key, **info})
    return diseases

def get_severity_color(severity):
    """Get color code for severity level"""
    colors = {
        'None': '#22c55e',
        'Moderate': '#f59e0b',
        'High': '#f97316',
        'Critical': '#ef4444'
    }
    return colors.get(severity, '#6b7280')
