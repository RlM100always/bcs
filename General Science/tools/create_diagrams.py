#!/usr/bin/env python3
"""Create ten compact vector teaching diagrams and high-resolution PNG renders."""
from pathlib import Path
import cairosvg

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "diagrams"
OUT.mkdir(parents=True, exist_ok=True)

STYLE = """<style>
text{font-family:"Noto Sans Bengali",sans-serif;fill:#183044}.latin{font-family:"Noto Sans",sans-serif}
.title{font-size:30px;font-weight:700}.label{font-size:23px}.small{font-size:18px}
.line{stroke:#26465f;stroke-width:5;fill:none;stroke-linecap:round;stroke-linejoin:round}
.arrow{stroke:#26465f;stroke-width:5;fill:none;marker-end:url(#arrow)}
</style>
<defs><marker id="arrow" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0,0 L9,3 L0,6 Z" fill="#26465f"/></marker></defs>"""

def svg(width, height, body):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">
<rect width="100%" height="100%" rx="24" fill="#ffffff"/>
{STYLE}
{body}
</svg>'''

files = {}
files["fiber_optic.svg"] = svg(1200,520, """
<text x="600" y="60" text-anchor="middle" class="title">অপটিক্যাল ফাইবারে পূর্ণ অভ্যন্তরীণ প্রতিফলন</text>
<rect x="100" y="170" width="1000" height="210" rx="105" fill="#d8eaff" stroke="#2865c7" stroke-width="8"/>
<rect x="120" y="192" width="960" height="166" rx="83" fill="#fff" stroke="#5ba0ff" stroke-width="5"/>
<path d="M155 275 L290 215 L425 335 L560 215 L695 335 L830 215 L965 335 L1040 275" fill="none" stroke="#e43c3c" stroke-width="12" stroke-linejoin="round" stroke-linecap="round"/>
<text x="135" y="145" class="label">আলো প্রবেশ</text><text x="1060" y="145" text-anchor="end" class="label">আলো বের হয়</text>
<text x="600" y="435" text-anchor="middle" class="small">কোর: বেশি প্রতিসরাঙ্ক; ক্ল্যাডিং: কম প্রতিসরাঙ্ক</text>
""")
files["em_spectrum.svg"] = svg(1200,520, """
<text x="600" y="58" text-anchor="middle" class="title">তড়িৎচৌম্বক বর্ণালি</text>
<text x="80" y="125" class="small">দীর্ঘ তরঙ্গদৈর্ঘ্য</text><text x="1120" y="125" text-anchor="end" class="small">ক্ষুদ্র তরঙ্গদৈর্ঘ্য</text>
<g transform="translate(65 165)">
<rect x="0" y="0" width="145" height="125" rx="12" fill="#7c8795"/><rect x="150" y="0" width="145" height="125" rx="12" fill="#4e83bc"/><rect x="300" y="0" width="145" height="125" rx="12" fill="#e0a34b"/><rect x="450" y="0" width="145" height="125" rx="12" fill="#52b86c"/><rect x="600" y="0" width="145" height="125" rx="12" fill="#8b65c7"/><rect x="750" y="0" width="145" height="125" rx="12" fill="#e17b58"/><rect x="900" y="0" width="145" height="125" rx="12" fill="#b74a55"/>
<g fill="#fff" text-anchor="middle" font-size="22" font-weight="700"><text x="72" y="52">বেতার</text><text x="222" y="52">মাইক্রো</text><text x="372" y="52">অবলোহিত</text><text x="522" y="52">দৃশ্যমান</text><text x="672" y="52">অতিবেগুনি</text><text x="822" y="52">এক্স-রে</text><text x="972" y="52">গামা</text></g>
<g fill="#fff" text-anchor="middle" font-size="18"><text x="222" y="83">ওয়েভ</text><text x="822" y="83">রশ্মি</text></g></g>
<path d="M90 350 H1110" class="arrow"/><text x="600" y="410" text-anchor="middle" class="label">কম্পাঙ্ক ও ফোটনের শক্তি বাড়ে</text>
""")
files["rainbow.svg"] = svg(1200,520, """
<text x="600" y="58" text-anchor="middle" class="title">বৃষ্টির ফোঁটায় রংধনু সৃষ্টি</text>
<circle cx="600" cy="285" r="145" fill="#e7f4ff" stroke="#4c88b8" stroke-width="7"/>
<path d="M95 175 L475 240" stroke="#f4b942" stroke-width="12"/><path d="M475 240 Q600 120 725 240" fill="none" stroke="#f4b942" stroke-width="10"/>
<path d="M725 240 Q765 330 650 405" fill="none" stroke="#e34c4c" stroke-width="10"/><path d="M725 240 Q775 350 675 420" fill="none" stroke="#4778d0" stroke-width="10"/>
<path d="M725 240 L1090 150" stroke="#e34c4c" stroke-width="10"/><path d="M725 240 L1090 210" stroke="#f2a33b" stroke-width="10"/><path d="M725 240 L1090 270" stroke="#4e9d68" stroke-width="10"/><path d="M725 240 L1090 330" stroke="#4a75c8" stroke-width="10"/>
<text x="105" y="135" class="label">সাদা সূর্যালোক</text><text x="920" y="120" class="label">বিভিন্ন বর্ণ</text><text x="600" y="480" text-anchor="middle" class="small">প্রতিসরণ; এরপর বিচ্ছুরণ; তারপর অভ্যন্তরীণ প্রতিফলন; শেষে পুনরায় প্রতিসরণ</text>
""")
files["ear_path.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">মানুষের কানে শব্দ চলার পথ</text>
<path d="M150 265 C150 150 250 120 330 185 C385 230 350 330 290 345 C250 355 250 410 285 430" fill="none" stroke="#d99b61" stroke-width="22" stroke-linecap="round"/>
<path d="M360 265 L510 265" class="arrow"/><path d="M510 265 Q565 210 610 265 Q565 320 510 265" fill="#f2d5a9" stroke="#a87543" stroke-width="7"/>
<path d="M620 265 L760 265" class="arrow"/><path d="M760 180 Q900 140 1000 260 Q900 380 760 350 Z" fill="#d7ecf7" stroke="#4d88a6" stroke-width="7"/>
<path d="M810 250 Q870 220 930 265 Q870 310 810 280" fill="none" stroke="#e29c49" stroke-width="8"/>
<text x="230" y="115" text-anchor="middle" class="label">বহিঃকর্ণ</text><text x="560" y="155" text-anchor="middle" class="label">মধ্যকর্ণ</text><text x="870" y="125" text-anchor="middle" class="label">অন্তঃকর্ণ</text>
<text x="230" y="475" text-anchor="middle" class="small">শব্দ সংগ্রহ</text><text x="560" y="475" text-anchor="middle" class="small">কম্পন প্রেরণ</text><text x="870" y="475" text-anchor="middle" class="small">স্নায়ু সংকেত</text>
""")
files["magnetic_field.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">দণ্ড চুম্বকের চৌম্বক বলরেখা</text>
<rect x="430" y="205" width="340" height="115" rx="8" fill="#f4f6f8" stroke="#334c62" stroke-width="6"/><rect x="430" y="205" width="170" height="115" fill="#d95b5b"/><rect x="600" y="205" width="170" height="115" fill="#4b7cc4"/>
<text x="515" y="275" text-anchor="middle" font-size="48" fill="#fff" font-weight="700" class="latin">N</text><text x="685" y="275" text-anchor="middle" font-size="48" fill="#fff" font-weight="700" class="latin">S</text>
<g fill="none" stroke="#3b8f8c" stroke-width="5"><path d="M455 205 C380 70 820 70 745 205"/><path d="M455 320 C380 455 820 455 745 320"/><path d="M430 230 C280 120 920 120 770 230"/><path d="M430 295 C280 405 920 405 770 295"/></g>
<text x="600" y="490" text-anchor="middle" class="small">বাইরে উত্তর মেরু থেকে দক্ষিণ মেরু; ভেতরে দক্ষিণ থেকে উত্তর — বন্ধ বক্ররেখা</text>
""")
files["water_treatment.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">পানীয় পানি শোধনের সাধারণ ধাপ</text>
<g transform="translate(55 180)">
<rect x="0" y="0" width="185" height="150" rx="18" fill="#d8efff" stroke="#4386ad" stroke-width="5"/><rect x="215" y="0" width="185" height="150" rx="18" fill="#e4f1db" stroke="#6a9d5a" stroke-width="5"/><rect x="430" y="0" width="185" height="150" rx="18" fill="#f7ebcf" stroke="#bd9952" stroke-width="5"/><rect x="645" y="0" width="185" height="150" rx="18" fill="#e5e0f7" stroke="#8974b8" stroke-width="5"/><rect x="860" y="0" width="185" height="150" rx="18" fill="#d8f0ed" stroke="#4d9c8f" stroke-width="5"/>
<g text-anchor="middle" font-size="24" font-weight="700"><text x="92" y="58">ছাঁকনি</text><text x="307" y="58">জমাট বাঁধা</text><text x="522" y="58">অবক্ষেপণ</text><text x="737" y="58">পরিস্রাবণ</text><text x="952" y="58">জীবাণুনাশ</text></g>
<g text-anchor="middle" class="small"><text x="92" y="100">বড় ময়লা</text><text x="307" y="100">কণা একত্র</text><text x="522" y="100">তলায় জমা</text><text x="737" y="100">বালি/মিডিয়া</text><text x="952" y="100">ক্লোরিন বা অতিবেগুনি</text></g>
<path d="M188 75 H208 M403 75 H423 M618 75 H638 M833 75 H853" class="arrow"/></g>
<text x="600" y="420" text-anchor="middle" class="small">দূষকের ধরন অনুযায়ী অতিরিক্ত আর্সেনিক/লবণ অপসারণের ধাপ লাগতে পারে</text>
""")
files["arsenic_release.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">পলল থেকে ভূগর্ভস্থ পানিতে আর্সেনিক মুক্তি</text>
<rect x="75" y="120" width="1050" height="300" rx="20" fill="#e7d7b7" stroke="#987b54" stroke-width="5"/>
<path d="M75 210 Q250 170 420 210 T760 210 T1125 210" fill="none" stroke="#7b9cbe" stroke-width="28"/>
<g fill="#9a7a50"><circle cx="200" cy="285" r="18"/><circle cx="310" cy="340" r="22"/><circle cx="480" cy="300" r="18"/><circle cx="700" cy="350" r="24"/><circle cx="900" cy="300" r="20"/></g>
<g fill="#bb7549"><circle cx="260" cy="285" r="13"/><circle cx="560" cy="340" r="13"/><circle cx="800" cy="280" r="13"/></g>
<path d="M600 95 V175" class="arrow"/><text x="620" y="105" class="label">জৈব পদার্থের অবক্ষয়</text>
<text x="600" y="255" text-anchor="middle" class="label">লোহা অক্সিহাইড্রক্সাইডের বিজারণ ও দ্রবীভবন</text>
<path d="M600 275 V380" class="arrow"/><text x="625" y="390" class="label">আর্সেনিক পানিতে মুক্ত হয়</text>
<text x="600" y="470" text-anchor="middle" class="small">এটি বাংলাদেশের বহু পলল-অ্যাকুইফারের একটি গুরুত্বপূর্ণ প্রক্রিয়া; সব স্থানে একমাত্র প্রক্রিয়া নয়</text>
""")
files["ph_scale.svg"] = svg(1200,430, """
<text x="600" y="55" text-anchor="middle" class="title latin">pH SCALE</text>
<g transform="translate(80 145)">
""" + "".join(f'<rect x="{i*68}" y="0" width="64" height="105" rx="8" fill="{c}" stroke="#ffffff" stroke-width="2"/><text x="{i*68+32}" y="65" text-anchor="middle" font-size="26" fill="#ffffff" font-weight="700">{i}</text>' for i,c in enumerate(["#c62828","#d84335","#e65b36","#ee813c","#f4a33f","#f2c24a","#b9c54d","#65ad69","#3fa8a2","#3889b7","#3168ad","#4a55a5","#65489e","#7d3e8e","#943f78"])) + """</g>
<text x="100" y="300" class="label">অম্লীয়</text><text x="600" y="300" text-anchor="middle" class="label">নিরপেক্ষ (৭)</text><text x="1090" y="300" text-anchor="end" class="label">ক্ষারীয়</text>
<text x="600" y="365" text-anchor="middle" class="small">স্কেলটি লগারিদমিক; মান কমলে অম্লত্ব বাড়ে</text>
""")
files["rust.svg"] = svg(1200,470, """
<text x="600" y="55" text-anchor="middle" class="title">লোহায় মরিচা ধরার শর্ত ও প্রতিরোধ</text>
<circle cx="245" cy="210" r="85" fill="#e4a23b"/><circle cx="600" cy="210" r="85" fill="#b9dff2"/><circle cx="955" cy="210" r="85" fill="#d8dfe5"/>
<text x="245" y="225" text-anchor="middle" font-size="34" font-weight="700">লোহা</text><text x="600" y="225" text-anchor="middle" font-size="34" font-weight="700">পানি</text><text x="955" y="225" text-anchor="middle" font-size="34" font-weight="700">অক্সিজেন</text>
<path d="M340 210 H495 M695 210 H850" class="arrow"/>
<rect x="405" y="335" width="390" height="70" rx="18" fill="#a75d3e"/><text x="600" y="380" text-anchor="middle" font-size="30" fill="#fff" font-weight="700">জলযুক্ত আয়রন অক্সাইড (মরিচা)</text>
<text x="600" y="445" text-anchor="middle" class="small">রোধ: রং/তেল, গ্যালভানাইজিং, ধাতব প্রলেপ বা উপযুক্ত সংকর ধাতু</text>
""")
files["ruby_laser.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">রুবি লেজারের গঠন ও কাজের ধারণা</text>
<rect x="300" y="205" width="600" height="105" rx="48" fill="#c95b67" stroke="#7e2638" stroke-width="7"/>
<rect x="270" y="175" width="32" height="165" rx="5" fill="#35485b"/>
<rect x="900" y="175" width="32" height="165" rx="5" fill="#9aa8b5" stroke="#35485b" stroke-width="4"/>
<path d="M340 165 C380 110 820 110 860 165 M340 350 C380 405 820 405 860 350" fill="none" stroke="#5ba7d5" stroke-width="12" stroke-linecap="round"/>
<path d="M370 165 Q400 205 370 350 M830 165 Q800 205 830 350" fill="none" stroke="#5ba7d5" stroke-width="8" stroke-dasharray="10 9"/>
<path d="M932 258 H1080" stroke="#e3363d" stroke-width="12" stroke-linecap="round"/><path d="M1080 244 L1105 258 L1080 272 Z" fill="#e3363d"/>
<text x="286" y="145" text-anchor="middle" class="small">সম্পূর্ণ প্রতিফলক</text>
<text x="915" y="145" text-anchor="middle" class="small">আংশিক স্বচ্ছ দর্পণ</text>
<text x="600" y="260" text-anchor="middle" font-size="29" fill="#ffffff" font-weight="700">সক্রিয় মাধ্যম: রুবি দণ্ড</text>
<text x="600" y="295" text-anchor="middle" font-size="18" fill="#ffffff" class="latin">Cr3+ : Al2O3</text>
<text x="600" y="115" text-anchor="middle" class="label">ফ্ল্যাশ ল্যাম্পের আলো দিয়ে পাম্পিং</text>
<text x="1040" y="220" text-anchor="middle" class="label">লাল লেজার রশ্মি</text>
<text x="600" y="455" text-anchor="middle" class="small">রুবি লেজারের নির্গত আলো লাল বর্ণের</text>
""")
files["titration_curve.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">শক্তিশালী অ্যাসিড–ক্ষার টাইট্রেশন কার্ভ</text>
<path d="M140 420 V115 M140 420 H1080" class="line"/>
<path d="M160 390 C360 385 470 370 540 335 C585 310 595 260 605 220 C615 165 645 140 700 130 C810 115 900 110 1040 105" fill="none" stroke="#2678c8" stroke-width="10" stroke-linecap="round"/>
<path d="M605 220 V420" stroke="#d65b4d" stroke-width="4" stroke-dasharray="10 8"/><circle cx="605" cy="220" r="12" fill="#d65b4d"/>
<text x="85" y="125" class="label">pH</text><text x="1080" y="465" text-anchor="end" class="label">ক্ষার যোগের আয়তন</text>
<text x="650" y="200" class="label">সমতুল্য বিন্দু</text><text x="150" y="455" class="small">শুরু</text><text x="600" y="455" text-anchor="middle" class="small">সমতুল্য আয়তন</text>
""")


files["photoelectric.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">ফটোতড়িৎ ক্রিয়া</text>
<rect x="700" y="135" width="35" height="260" rx="8" fill="#aeb9c4" stroke="#42586b" stroke-width="5"/>
<text x="720" y="115" text-anchor="middle" class="label">ধাতব পৃষ্ঠ</text>
<circle cx="150" cy="245" r="48" fill="#f4c54b" stroke="#c18b21" stroke-width="6"/>
<path d="M205 245 H640" class="arrow" stroke="#d49a26"/>
<text x="420" y="205" text-anchor="middle" class="label">ফোটন (hν)</text>
<g fill="#e5a53d" stroke="#a56d20" stroke-width="3"><circle cx="805" cy="180" r="13"/><circle cx="875" cy="125" r="13"/><circle cx="960" cy="205" r="13"/></g>
<path d="M750 180 Q790 110 835 80" class="arrow"/><path d="M750 260 Q830 220 910 150" class="arrow"/><path d="M750 330 Q850 320 970 265" class="arrow"/>
<text x="920" y="95" class="label">নির্গত ইলেকট্রন</text>
<text x="600" y="455" text-anchor="middle" class="small">ফোটনের শক্তি কার্যফলনের সমান বা বেশি হলে ইলেকট্রন বের হয়: hν = φ + Kmax</text>
""")
files["myopia.svg"] = svg(1200,560, """
<text x="600" y="55" text-anchor="middle" class="title">মায়োপিয়া ও অবতল লেন্সে সংশোধন</text>
<line x1="600" y1="95" x2="600" y2="475" stroke="#d6dde4" stroke-width="4"/>
<text x="300" y="105" text-anchor="middle" class="label">মায়োপিয়া</text>
<text x="900" y="105" text-anchor="middle" class="label">অবতল লেন্সে সংশোধন</text>
<path d="M100 200 H180 M100 280 H180 M100 360 H180" stroke="#2868a3" stroke-width="7"/>
<path d="M180 200 L350 260 L420 280 M180 280 L350 280 L420 280 M180 360 L350 300 L420 280" stroke="#2868a3" stroke-width="5" fill="none"/>
<path d="M420 170 Q500 280 420 390" fill="#e1f0f5" stroke="#52849d" stroke-width="7"/>
<line x1="470" y1="150" x2="470" y2="410" stroke="#bd5a4d" stroke-width="7"/>
<text x="455" y="445" class="small">রেটিনা</text><circle cx="350" cy="280" r="9" fill="#d44e4e"/><text x="310" y="150" class="small">ফোকাস আগে পড়ে</text>
<path d="M650 200 H720 M650 280 H720 M650 360 H720" stroke="#2868a3" stroke-width="7"/>
<path d="M720 200 L770 230 L820 250 M720 280 L770 280 L820 280 M720 360 L770 330 L820 310" stroke="#2868a3" stroke-width="5" fill="none"/>
<path d="M770 205 Q745 280 770 355 Q795 280 770 205" fill="#e9f3fa" stroke="#39749b" stroke-width="6"/>
<path d="M820 250 L1000 280 M820 280 L1000 280 M820 310 L1000 280" stroke="#2868a3" stroke-width="5" fill="none"/>
<path d="M1000 170 Q1080 280 1000 390" fill="#e1f0f5" stroke="#52849d" stroke-width="7"/>
<line x1="1050" y1="150" x2="1050" y2="410" stroke="#bd5a4d" stroke-width="7"/>
<circle cx="1050" cy="280" r="9" fill="#3d9b64"/><text x="1040" y="445" class="small">রেটিনা</text>
<text x="600" y="510" text-anchor="middle" class="small">অবতল লেন্স ফোকাসকে রেটিনায় আনতে সাহায্য করে</text>
""")
files["doppler.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">ডপলার ক্রিয়া: চলন্ত শব্দ উৎস</text>
<g fill="none" stroke="#4c88b8" stroke-width="5">
<circle cx="280" cy="260" r="65"/><circle cx="390" cy="260" r="110"/><circle cx="500" cy="260" r="155"/><circle cx="610" cy="260" r="200"/>
</g>
<path d="M650 260 H760" class="arrow" stroke="#d35c4d"/><circle cx="650" cy="260" r="20" fill="#d35c4d"/>
<text x="650" y="215" text-anchor="middle" class="small">চলন্ত উৎস</text>
<g fill="none" stroke="#d35c4d" stroke-width="5"><path d="M700 130 Q760 260 700 390"/><path d="M745 160 Q795 260 745 360"/><path d="M785 185 Q825 260 785 335"/></g>
<circle cx="1000" cy="260" r="25" fill="#3f7e58"/><text x="1000" y="315" text-anchor="middle" class="label">শ্রোতা</text>
<text x="210" y="455" class="small">পেছনে: তরঙ্গফ্রন্ট দূরে দূরে</text><text x="820" y="455" class="small">সামনে: তরঙ্গফ্রন্ট ঘন</text>
<text x="600" y="490" text-anchor="middle" class="small">উৎস কাছে এলে বেশি কম্পাঙ্ক; দূরে গেলে কম কম্পাঙ্ক</text>
""")
files["eutrophication.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">ইউট্রোফিকেশন ও মাছের অক্সিজেন-ঘাটতি</text>
<g transform="translate(45 170)">
<rect x="0" y="0" width="190" height="150" rx="16" fill="#e7f0d8" stroke="#759b55" stroke-width="5"/>
<rect x="235" y="0" width="190" height="150" rx="16" fill="#d7eddf" stroke="#4d9b6b" stroke-width="5"/>
<rect x="470" y="0" width="190" height="150" rx="16" fill="#f6e8c9" stroke="#c49b4f" stroke-width="5"/>
<rect x="705" y="0" width="190" height="150" rx="16" fill="#f5d8d3" stroke="#bf675d" stroke-width="5"/>
<g text-anchor="middle" font-size="24" font-weight="700"><text x="95" y="55">সার/বর্জ্য</text><text x="330" y="55">শৈবাল বৃদ্ধি</text><text x="565" y="55">পচন</text><text x="800" y="55">DO কমে</text></g>
<g text-anchor="middle" class="small"><text x="95" y="100">N ও P বাড়ে</text><text x="330" y="100">Algal bloom</text><text x="565" y="100">অণুজীব O₂ খরচ</text><text x="800" y="100">মাছের শ্বাসকষ্ট</text></g>
<path d="M193 75 H228 M428 75 H463 M663 75 H698" class="arrow"/>
</g>
<path d="M980 265 Q1040 220 1100 265 Q1040 310 980 265" fill="#e7a85d" stroke="#996a3b" stroke-width="5"/>
<text x="1040" y="365" text-anchor="middle" class="small">মাছ</text>
<text x="600" y="440" text-anchor="middle" class="small">এয়ারেশন সাময়িকভাবে DO বাড়ায়; পুষ্টি ও বর্জ্যের উৎস কমানো দীর্ঘমেয়াদি সমাধান</text>
""")
files["acid_rain.svg"] = svg(1200,520, """
<text x="600" y="55" text-anchor="middle" class="title">অ্যাসিড বৃষ্টি কীভাবে তৈরি হয়</text>
<rect x="70" y="280" width="220" height="125" rx="8" fill="#b7c5d0" stroke="#566a79" stroke-width="5"/>
<rect x="115" y="210" width="50" height="70" fill="#8999a7" stroke="#566a79" stroke-width="4"/>
<rect x="210" y="170" width="42" height="110" fill="#8999a7" stroke="#566a79" stroke-width="4"/>
<path d="M140 205 Q120 145 165 115 Q210 90 235 140" fill="none" stroke="#7a8790" stroke-width="18" stroke-linecap="round"/>
<text x="180" y="445" text-anchor="middle" class="small">শিল্প ও যানবাহন</text>
<path d="M290 190 Q390 120 500 165" class="arrow"/>
<g fill="#e8edf1" stroke="#82919d" stroke-width="5"><ellipse cx="600" cy="145" rx="160" ry="60"/><ellipse cx="500" cy="165" rx="85" ry="45"/><ellipse cx="700" cy="165" rx="90" ry="45"/></g>
<text x="600" y="150" text-anchor="middle" font-size="26" font-weight="700">SO₂ + NOₓ</text>
<text x="600" y="215" text-anchor="middle" class="small">বায়ুমণ্ডলে বিক্রিয়া করে H₂SO₄ ও HNO₃</text>
<path d="M600 230 V300" class="arrow"/>
<g stroke="#4d83b1" stroke-width="7" stroke-linecap="round"><path d="M520 315 l-10 25 M575 315 l-10 25 M630 315 l-10 25 M685 315 l-10 25"/></g>
<text x="600" y="380" text-anchor="middle" class="label">অম্লীয় বৃষ্টি</text>
<path d="M720 345 Q820 380 900 345 Q980 310 1080 350" fill="none" stroke="#4d83b1" stroke-width="18"/>
<text x="920" y="420" text-anchor="middle" class="small">মাটি, জলাশয় ও স্থাপনার ক্ষতি</text>
""")

for name, content in files.items():
    svg_path = OUT / name
    svg_path.write_text(content, encoding="utf-8")
    png_path = OUT / name.replace(".svg", ".png")
    cairosvg.svg2png(bytestring=content.encode("utf-8"), write_to=str(png_path), output_width=2400)
    print("created", name, "and", png_path.name, png_path.stat().st_size)
