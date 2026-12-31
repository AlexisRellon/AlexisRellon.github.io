# One-time/ad-hoc: moves docs/graphic-design -> shared/creative/originals (renamed) and makes web WebPs + manifest.
# Re-run after adding items to ITEMS. Usage: python creative.py <project-root>
import os, sys, json, shutil
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
root = sys.argv[1]
src = root + '/docs/graphic-design'
orig = root + '/shared/creative/originals'; web = root + '/shared/creative/web'
# slug, source path (relative to docs/graphic-design or originals), title, category, note
ITEMS = [
 ('asip-poster', 'ASIP-Poster-Final.jpg', 'ASIP poster', 'Posters', 'Poster for ASIP Inc.'),
 ('sata-sip-and-play', 'SATA-Pubmat-Sip-and-play.jpg', 'Sip and Play', 'Posters', 'SATA pubmat'),
 ('sata-estudyantales', 'SATA-Pubmat-Estudyantales.jpg', 'Estudyantales', 'Posters', 'SATA pubmat'),
 ('sata-code-learn-create', 'SATA-Pubmat-Code-Learn-Create.jpg', 'Code, Learn, Create', 'Posters', 'SATA pubmat'),
 ('sata-general-post', 'SATA-Pubmat-General-Post.jpg', 'General post', 'Posters', 'SATA pubmat'),
 ('sata-finals-examination', 'SATA-Pubmat-Finals-Examination.jpg', 'Finals examination', 'Posters', 'SATA pubmat'),
 ('sata-congratulatory-2023', 'SATA-Pubmat-Congratulatory_2023_Template.jpg', 'Congratulatory 2023', 'Posters', 'SATA pubmat'),
 ('sata-birthday-2023', 'SATA-Pubmat-Birthday-Post-2023_Template.jpg', 'Birthday post 2023', 'Posters', 'SATA pubmat'),
 ('sata-birthday-2024', 'SATA-Pubmat-Birthday-Post-2024_Template.jpg', 'Birthday post 2024', 'Posters', 'SATA pubmat'),
 ('sata-birthday-2025', 'SATA-Pubmat-Birthday-Post-2025_Template.jpg', 'Birthday post 2025', 'Posters', 'SATA pubmat'),
 ('kabuddy-logo', 'KaBuddy Logo.png', 'KaBuddy logo', 'Logos', 'Logo design'),
 ('sata-logo-collection', 'SATA_Logo_Collection.jpg', 'SATA logo collection', 'Logos', 'Logo design'),
 ('taratech-logo', 'Thumbnail.png', 'TaraTech logo', 'Logos', 'Logo design'),
 ('ccs-logo-main', 'Main-ccs-logo-proposal.jpg', 'CCS logo proposal', 'Logos', 'Logo proposal'),
 ('ccs-logo-second', 'Second-Main-ccs-logo-proposal.jpg', 'CCS logo proposal II', 'Logos', 'Logo proposal'),
 ('ccs-brand-presentation', 'Brand-Presentation-for-CCS-logo-Proposal.jpg', 'CCS brand presentation', 'Logos', 'Brand presentation'),
 ('fall-de-spring', 'Digital-Artworks/fall_de_spring_by_mach1fire_ddbmn95.png', 'Fall de Spring', 'Digital art', 'Digital artwork'),
 ('from-afar', 'Digital-Artworks/from_afar_by_mach1fire_df2sfrb.jpg', 'From Afar', 'Digital art', 'Digital artwork'),
 ('moon-sets-sun-rise', 'Digital-Artworks/moon_sets_sun_rise_by_mach1fire_deif1za.png', 'Moon Sets, Sun Rise', 'Digital art', 'Digital artwork'),
 ('opaque-view', 'Digital-Artworks/opaque_view_by_mach1fire_df51t3q.jpg', 'Opaque View', 'Digital art', 'Digital artwork'),
 ('shades-of-darkness', 'Digital-Artworks/shades_of_darkness_by_mach1fire_dez6ttf.jpg', 'Shades of Darkness', 'Digital art', 'Digital artwork'),
 ('visionary', 'Digital-Artworks/visionary_by_mach1fire_deuq2qd.jpg', 'Visionary', 'Digital art', 'Digital artwork'),
]
os.makedirs(orig, exist_ok=True); os.makedirs(web, exist_ok=True)
man = []
for slug, rel, title, cat, note in ITEMS:
    s = os.path.join(src, rel)
    ext = os.path.splitext(rel)[1].lower()
    d = os.path.join(orig, slug + ext)
    if os.path.exists(s) and not os.path.exists(d): shutil.move(s, d)
    im = Image.open(d)
    if im.height > im.width * 4: im = im.crop((0, 0, im.width, im.width))      # very tall strip: keep top square
    im = im.convert('RGB'); im.thumbnail((760, 760), Image.LANCZOS)
    im.save(os.path.join(web, slug + '.webp'), 'WEBP', quality=64, method=6)
    man.append({'slug': slug, 'title': title, 'cat': cat, 'note': note, 'w': im.width, 'h': im.height})
    print(slug, im.size, os.path.getsize(os.path.join(web, slug + '.webp')) // 1024, 'KB')
json.dump(man, open(root + '/shared/creative/creative.json', 'w', encoding='utf8'), indent=1)
