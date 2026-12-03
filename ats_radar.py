"""
Apply Studio v5.1 - Electrical Engineering-First Precision Radar
================================================================
Grounded 1:1 in Oktafian Bayu Prakosa's verified UII Ijazah & Transkrip Akademik
(NIM 21524065, S.T. Teknik Elektro, IABEE Accredited, IPK 3.20/4.00, 144 SKS):
  - Pillar 1 (Power, Smart Grid, Protection & Renewable Energy):
      Smart Grid (A), Energi Terbarukan (A/B), Proteksi Tenaga Listrik (B+),
      Sistem Tenaga Listrik (B), KP PT PLN 20 kV / 347 PDKB (A/B), PLTS 600W (DOI)
  - Pillar 2 (PLC, SCADA, Control, Instrumentation & Field Automation):
      PLC & SCADA (A/B), PT INKA 15 kW Motor Protection & Web SCADA (<10 ms),
      Siemens S7-1200, Beckhoff TwinCAT 3, Pengukuran & Instrumentasi, Sistem Kendali
  - Pillar 3 (Telecommunications, Cellular, Embedded IoT, Hardware & Biomedical):
      Sistem Komunikasi Selular (A), Kapita Selekta Telekomunikasi (A),
      Skripsi Solar 4G LTE/NB-IoT (A), Mikroprosesor (A), Sistem Biomedis (A/B),
      Perancangan Sistem Elektronis (B+), Sertifikat UKK TKJ (VLAN & Routing)
  - Pillar 4 (Hybrid Graduate / MT / Application / Industrial IIoT & Linux Systems)

Strictly rejects:
  - Pure non-industrial software CRUD (banking/fintech backend, frontend, mobile, web)
  - Non-electrical engineering disciplines (civil, structural, chemical, geology, garment)
  - US/UK/EU/Japan-only locations, Mandarin/Japanese required, Senior/Manager/VP roles
  - Non-engineering spam (Office Assistant, Customer Success, Sales, HR, Glints)
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import html as html_lib
import json
import os
import re
import time
import urllib.parse
import urllib.request

# Curated public ATS boards with genuine Embedded/IoT/Hardware/Linux/Infra Worldwide/APAC roles
# (Major Electrical/Power/Automation MNCs like Siemens, Eaton, Schneider, ABB, Sidel, AWS
#  are harvested live via JobStreet ID, LinkedIn ID, Indeed ID & Gmail Alerts.)
PUBLIC_ATS_BOARDS = [
    ("greenhouse", "Canonical", "canonical"),
    ("greenhouse", "Cloudflare", "cloudflare"),
    ("greenhouse", "GitLab", "gitlab"),
    ("greenhouse", "Grafana Labs", "grafanalabs"),
]

INDONESIA_LOC_TERMS = [
    "indonesia", "jakarta", "bekasi", "tangerang", "cikarang", "karawang",
    "bandung", "surabaya", "madiun", "yogyakarta", "semarang", "salatiga",
    "batam", "kalimantan", "sulawesi", "sumatra", "bali", "gambir", "sidoarjo",
    "gresik", "cilegon", "aceh", "medan", "makassar", "balikpapan",
    "jabodetabek", "jawa", "banten", "bogor", "depok", "solo", "surakarta",
    "malang", "purwakarta", "cikande", "pasuruan", "mojokerto", "cilacap",
    "cirebon", "palembang", "pekanbaru", "lampung", "denpasar", "manado",
    "morowali", "halmahera", "sorowako", "timika", "gresik", "subang",
    "serang", "kendal", "demak", "klaten", "boyolali", "kudus", "lamongan",
]

APAC_WORLDWIDE_TERMS = [
    "singapore", "malaysia", "johor", "penang", "kuala lumpur", "thailand", "vietnam",
    "philippines", "brunei", "apac", "southeast asia", "asia pacific",
    "australia", "new zealand", "middle east", "gcc", "uae", "dubai", "abu dhabi",
    "saudi arabia", "riyadh", "neom", "qatar", "doha", "oman", "kuwait", "bahrain",
    "europe", "germany", "netherlands", "ireland", "united kingdom", "japan", "korea",
    "worldwide", "anywhere in the world", "anywhere", "global", "remote - global",
    "home based - worldwide", "home based - apac", "asia only", "relocation", "international",
]

STRICT_LOC_REJECTS = [
    "united states", "u.s.", "usa", "us only", "us remote", "remote (us)", "remote - us",
    "us - remote", "san francisco", "new york", "boston", "austin", "chicago", "alameda",
    "seattle", "mississippi", "california", "texas", "united states only",
    "uk only", "canada only", "eu only", "americas only", "india only",
    "mandarin speaker", "fluent in mandarin", "chinese speaking", "cantonese",
    "jlpt n1", "jlpt n2", "fluent in japanese", "korean speaker",
    "clearance", "citizenship required", "us citizen",
]

ENGLISH_TOEFL_TERMS = [
    "toefl", "ielts", "toeic", "fluent in english", "proficient in english",
    "english proficiency", "professional working english", "cross-border",
    "international client", "global commissioning", "multinational team",
]

STRICT_ROLE_REJECTS = [
    # Non-engineering & admin/business noise
    "customer success", "office assistant", "executive assistant", "virtual assistant",
    "assistant manager", "admin ", "administrasi", "project manager", "product manager",
    "program manager", "pmo", "service desk", "helpdesk", "desktop support", "it support",
    "tier iii", "recruiter", "talent acquisition", "sales executive", "account executive",
    "business development", "inside sales", "account manager", "deal desk",
    "marketing", "gtm", "growth ", "analytics manager", "manager", "director", "vp ",
    "vice president", "head of", "chief ", "principal", "staff ", "senior", "sr.", "sr ",
    "lead ", "architect", "fellow", "phd", "engineer 4", "engineer iv", "engineer iii",
    "engineer ii", "engr 3", "engr 4", "level 4", "level 3", "superintendent",
    "supervisor", "spv ", "section head", "dept head", "expert",
    "mandarin", "japanese", "korean", "chinese",
    "designer", "ui/ux", "ux ", "graphic", "copywriter", "content writer", "social media",
    "legal", "counsel", "attorney", "finance", "accounting", "tax ", "audit ",
    "hr ", "hrga", "human resources", "payroll", "nurse", "perawat", "dokter", "apoteker",
    "chef", "driver", "supir", "sopir", "security guard", "satpam", "cleaning",
    "barista", "kasir", "waiter", "kurir", "warehouse", "gudang", "purchasing",
    "procurement", "intern ", "internship", "magang", "lecturer", "dosen", "guru", "teacher",
    # Non-electrical engineering disciplines
    "civil engineer", "teknik sipil", "sipil", "structural engineer", "struktur bangunan",
    "geotechnical", "geologist", "mining engineer", "pertambangan", "chemical engineer",
    "teknik kimia", "process engineer (chemical", "metallurg", "metalurgi", "petroleum",
    "quantity surveyor", "arsitek", "architectural", "interior", "landscape",
    "piping engineer", "welding engineer", "welder", "fitter", "forklift", "cnc operator",
    "hvac only", "plumbing only", "textile", "garment", "garmen", "food technologist",
    "agronom", "environmental engineer", "lingkungan", "industrial designer",
    # Email / portal non-job notifications
    "lamaranmu berhasil", "hapus hal ini", "new jobs match", "tips cv", "your application",
    "glints",
]

# Pure non-industrial software / fintech / agency CRUD titles (rejected ONLY when zero electrical/engineering/industrial/IoT context exists)
PURE_SOFTWARE_CRUD_REJECTS = [
    "backend developer", "back-end developer", "back end developer",
    "backend engineer", "back-end engineer", "back end engineer",
    "fullstack", "full stack", "full-stack",
    "frontend", "front-end", "front end",
    "web developer", "web programmer", "software developer",
    "software engineer", "programmer",
    "react developer", "vue developer", "angular", "next.js", "nodejs", "node.js",
    "laravel", "php developer", "golang", "ruby on rails", "ruby)", "java developer",
    "junior java", ".net", "c# developer", "sap ", "abap", "odoo", "salesforce",
    "ios ", "swift", "android developer", "flutter", "react native", "mobile developer",
    "unity ", "game developer", "wordpress", "shopify", "seo ", "blockchain", "web3",
    "solidity", "crypto", "banking client", "fintech", "e-commerce",
    "data analyst", "data engineer", "data scientist", "business intelligence",
    "llm engineer", "machine learning engineer", "ai engineer", "cdp specialist",
    "qa engineer", "quality assurance software", "sdet", "cloud consultant",
    "go-to-market", "alliances", "revops",
]

# Context cues indicating a Software/Backend/Fullstack/DevOps role belongs to Electrical/Engineering/Industrial/IoT/Energy
HYBRID_EE_CONTEXT_TERMS = [
    "electrical", "elektro", "listrik", "power", "energy", "energi", "solar", "plts",
    "smart grid", "plc", "scada", "hmi", "modbus", "mqtt", "iot", "iiot", "embedded",
    "firmware", "esp32", "microcontroller", "hardware", "electronics", "elektronika",
    "instrumentation", "instrumentasi", "automation", "otomasi", "robotics", "mechatronics",
    "manufacturing", "manufaktur", "industrial", "industri", "plant", "factory", "pabrik",
    "telco", "telekomunikasi", "telemetry", "telemetri", "linux", "kernel", "data center",
    "automotive", "otomotif", "railway", "kereta", "semiconductor", "biomedical", "bess",
    "battery", "utility", "pln", "inka", "pertamina", "schneider", "siemens", "abb",
    "eaton", "hitachi", "alstom", "yokogawa", "honeywell", "bosch", "astra", "formulatrix",
    "delos", "maestronic", "canonical", "cloudflare", "grafana", "vale", "freeport",
]

HARD_NON_EE_SW_REJECTS = [
    "banking client", "fintech", "e-commerce", "ecommerce", "crypto", "web3", "solidity",
    "blockchain", "shopify", "wordpress", "game developer", "unity ", "seo ", "digital agency",
    "ruby on rails", "sap ", "abap", "odoo", "salesforce", "flutter", "react native", "ios ", "swift",
]

# Pillar 1: Power Systems, Smart Grid, Protection, Energy/Solar/EV, MEP & Data Center Electrical
PILLAR_POWER_ENERGY = [
    "electrical", "elektro", "listrik", "power system", "power engineer",
    "power distribution", "power plant", "pembangkit", "substation", "gardu",
    "switchgear", "protection", "proteksi", "relay", "smart grid", "grid",
    "high voltage", "medium voltage", "20 kv", "tegangan menengah", "tegangan tinggi",
    "solar", "pv", "plts", "renewable", "energi terbarukan", "energy engineer",
    "energy system", "bess", "battery", "electric vehicle", "ev charging",
    "kendaraan listrik", "mep", "m&e", "transformer", "trafo", "generator",
    "genset", "turbine", "turbin", "inverter", "ups", "data center",
    "critical facility", "critical infrastructure", "cyme", "etap",
    "panel listrik", "panel maker", "arus kuat", "ketenagalistrikan",
]

# Pillar 2: PLC, SCADA, Control, Instrumentation, Field Service & Industrial Automation
PILLAR_AUTOMATION_PLC = [
    "automation", "otomasi", "plc", "scada", "hmi", "dcs", "rtu",
    "instrumentation", "instrumentasi", "instrument", "control engineer",
    "controls", "control system", "sistem kendali", "commissioning",
    "field service", "fse", "field engineer", "electrical maintenance",
    "maintenance engineer", "reliability engineer", "utility engineer",
    "facility engineer", "plant engineer", "electroautomation",
    "electromechanical", "elektromekanikal", "mechatronics", "mekatronika",
    "robotics", "robotika", "calibration", "kalibrasi", "modbus",
    "motor control", "vfd", "servo", "teknisi listrik", "teknisi elektro",
    "teknisi instrument", "teknisi otomasi", "electrician",
]

# Pillar 3: Telecommunications, Cellular, Embedded IoT, Hardware, Electronics & Biomedical
PILLAR_EMBEDDED_TELCO_BIO = [
    "embedded", "firmware", "microcontroller", "mikrokontroler", "esp32", "stm32",
    "pcb", "hardware engineer", "hardware systems", "electronics", "elektronika",
    "electronic engineer", "iot", "iiot", "telemetry", "telemetri",
    "telecommunication", "telekomunikasi", "telco", "rf engineer", "cellular",
    "selular", "4g", "5g", "bts", "drive test", "fiber optic", "network engineer",
    "it/ot", "it-ot", "biomedical", "biomedis", "elektromedis", "medical device",
    "medical equipment", "silicon", "fpga", "dsp", "signal processing", "sensor",
    "arus lemah", "elv", "bms", "building automation", "kernel engineer",
]

# Pillar 4: Hybrid Graduate / MT / Application / Project / Linux Systems (secondary score tier)
PILLAR_HYBRID_MT = [
    "application engineer", "graduate engineer", "management trainee",
    "officer development", "odp", "mt engineering", "mt teknik", "enabler",
    "system integration", "operations support system", "production engineer",
    "manufacturing engineer", "project engineer", "site engineer",
    "test engineer", "hardware test", "linux support", "embedded linux",
    "linux field", "linux systems", "devsecops",
]

MNC_ELECTRICAL_COMPANIES = [
    "schneider", "siemens", "eaton", "abb", "hitachi", "alstom", "yokogawa",
    "rockwell", "honeywell", "emerson", "ge vernova", "general electric",
    "endress+hauser", "beckhoff", "phoenix contact", "wago", "vestas",
    "mitsubishi power", "mitsubishi electric", "toshiba", "fuji electric",
    "hyundai electric", "ls electric", "delta electronics", "sungrow", "sma solar",
    "fluence", "envision", "vena energy", "goldwind", "orsted", "edf ",
    "omron", "festo", "danfoss", "legrand", "chint", "bosch",
    "slb", "schlumberger", "halliburton", "baker hughes", "sidel", "krones", "tetra pak",
    "aws", "amazon web services", "equinix", "digital realty", "digital edge",
    "ntt global", "airtrunk", "princeton digital", "vertiv", "cummins", "bdx", "dci indonesia",
    "fluor", "bechtel", "worley", "wood ", "technip", "mcdermott", "jgc", "chiyoda",
    "saipem", "samsung e&a", "aecom", "arup", "afry", "ramboll", "black & veatch",
    "atkinsrealis", "parsons", "beca", "downer", "cpb contractors",
    "infineon", "stmicroelectronics", "texas instruments", "nxp", "intel", "aixtron",
    "applied materials", "stadler", "caf ", "wabtec", "wartsila", "kongsberg",
    "nes fircroft", "brunel", "airswift",
    "shell", "chevron", "exxon", "bp ", "totalenergies", "petrosea", "medco",
    "freeport", "vale", "amman", "antam", "adaro", "pama", "united tractors",
    "toyota", "astra", "denso", "hyundai", "honda", "panasonic", "daikin",
    "lg ", "samsung", "philips", "ge healthcare", "mindray", "ericsson",
    "huawei", "nokia", "zte", "telkomsel", "indosat", "xl axiata", "telkom",
    "unilever", "nestle", "danone", "pertamina", "pln", "inka", "kai",
    "pupuk", "semen indonesia", "len industri", "pindad", "wika", "tripatra",
    "rekayasa industri", "ikpt", "sun energy", "xurya", "total energies",
    "delos", "formulatrix", "canonical", "waruna",
]


def http_get_json(url: str, timeout: int = 12):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; ApplyStudioRadar/5.1)"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8", "ignore"))


def is_specific_job_url(url: str) -> bool:
    u = (url or "").strip()
    if not u.startswith("http"):
        return False
    m = re.match(r"^https?://[^/?#]+(/.*)?$", u)
    if not m:
        return False
    rest = (m.group(1) or "").strip("/")
    return bool(rest or "?" in u)


def is_indonesia_location(location: str, company: str = "", channel: str = "") -> bool:
    hay = f"{location} {company} {channel}".lower()
    return any(t in hay for t in INDONESIA_LOC_TERMS) or "jobstreet" in hay or "id.indeed" in hay


def _kw_in(kw: str, text: str) -> bool:
    if len(kw) <= 3 and kw.isalpha():
        return bool(re.search(rf"\b{re.escape(kw)}\b", text))
    return kw in text


def evaluate_job_strict(title: str, company: str, location: str, text_blob: str = "", channel: str = "") -> dict | None:
    t_low = (title or "").strip().lower()
    c_low = (company or "").strip().lower()
    loc_low = (location or "").strip().lower()
    blob_low = (text_blob or "").lower()
    hay = f"{t_low} {c_low} {loc_low} {blob_low}"

    if not t_low or len(t_low) < 4:
        return None
    if any(bad in t_low for bad in STRICT_ROLE_REJECTS):
        return None
    if any(bad in c_low for bad in ("jobstreet employer", "linkedin employer")):
        return None
    if any(non_el in f"{t_low} {c_low}" for non_el in ("sipil", "civil", "fintech", "banking client", "bank ocbc", "ocbc indonesia", "crypto", "web3")):
        # Allow if title explicitly requires electrical/data center/facility/power/embedded
        if not any(_kw_in(k, t_low) for k in ("electrical", "elektro", "listrik", "power", "mep", "data center", "plc", "scada")):
            return None

    # Location check: Indonesia / APAC / Worldwide ONLY
    is_id = is_indonesia_location(location, company, channel)
    has_apac_world = any(ok in loc_low for ok in APAC_WORLDWIDE_TERMS)
    has_reject_loc = any(rej in loc_low or rej in t_low for rej in STRICT_LOC_REJECTS)

    if is_id:
        if any(lang_rej in t_low for lang_rej in ("mandarin", "chinese speaking", "japanese", "korean")):
            return None
        if any(lang_req in blob_low for lang_req in ("mandarin speaker", "fluent in mandarin", "fluent in japanese", "jlpt n1", "jlpt n2", "korean speaker")):
            return None
    else:
        if has_reject_loc or not has_apac_world:
            return None
        if "americas" in loc_low and "worldwide" not in loc_low and "apac" not in loc_low:
            return None

    # Match against Oktafian's 4 transcript-grounded engineering pillars
    hits_p1 = [k for k in PILLAR_POWER_ENERGY if _kw_in(k, t_low)]
    hits_p2 = [k for k in PILLAR_AUTOMATION_PLC if _kw_in(k, t_low)]
    hits_p3 = [k for k in PILLAR_EMBEDDED_TELCO_BIO if _kw_in(k, t_low)]
    hits_p4 = [k for k in PILLAR_HYBRID_MT if _kw_in(k, t_low)]

    core_ee_hits = hits_p1 + hits_p2 + hits_p3
    sw_title_hit = any(sw in t_low for sw in PURE_SOFTWARE_CRUD_REJECTS)
    hard_non_ee_sw = any(bad in f"{t_low} {c_low}" for bad in HARD_NON_EE_SW_REJECTS)
    hybrid_ee_context = [k for k in HYBRID_EE_CONTEXT_TERMS if _kw_in(k, hay)]

    # Reject pure non-industrial software / fintech / banking / agency CRUD roles
    if hard_non_ee_sw and not core_ee_hits:
        return None
    if sw_title_hit and not core_ee_hits:
        # Allow Software/Backend/Fullstack roles ONLY when company or JD has genuine Electrical/Industrial/IoT/Energy/Engineering context!
        if not hybrid_ee_context:
            return None
        hits_p4 = list(dict.fromkeys(hits_p4 + ["hybrid_ee_software"] + hybrid_ee_context[:2]))

    # Special guard: generic DevOps/DevSecOps only passes if tied to IoT/Embedded/Network/Hardware/Industrial
    if ("devops" in t_low or "devsecops" in t_low) and not core_ee_hits:
        if not hybrid_ee_context:
            return None

    # Special guard: generic Management Trainee / Project / Site / Production Engineer must NOT be pure HR/Sales/Civil/Retail/F&B
    if not core_ee_hits and hits_p4:
        non_tech_mt = ("sales", "marketing", "retail", "store", "restaurant", "f&b", "outlet", "branch", "credit", "funding", "relationship", "accounting", "finance", "hr", "supply chain", "logistics", "sipil", "civil", "arsitek")
        if any(bad in f"{t_low} {blob_low[:200]}" for bad in non_tech_mt):
            return None
        if any(t in t_low for t in ("project engineer", "site engineer", "production engineer", "manufacturing engineer")):
            if blob_low and any(bad in blob_low for bad in ("teknik sipil", "s1 sipil", "civil engineering", "kimia", "textile", "garment", "jahit")):
                return None

    all_hits = core_ee_hits + hits_p4
    if not all_hits:
        return None

    # Determine primary pillar & recommended CV track (TRACK_A = default Electrical & Automation)
    if hits_p1 or hits_p2:
        pillar = "POWER_ENERGY" if len(hits_p1) >= len(hits_p2) else "AUTOMATION_PLC"
        track = "TRACK_B" if (sw_title_hit and not hits_p1) else "TRACK_A"
    elif hits_p3:
        pillar = "EMBEDDED_TELCO_BIO"
        is_sw_heavy = sw_title_hit or any(k in t_low for k in ("linux", "kernel", "devsecops", "firmware", "software", "iot platform"))
        track = "TRACK_B" if is_sw_heavy else "TRACK_A"
    else:
        pillar = "HYBRID_EE_SOFTWARE" if (sw_title_hit or "hybrid_ee_software" in hits_p4) else "HYBRID_GRADUATE"
        if sw_title_hit or any(k in t_low for k in ("linux", "devsecops", "operations support system")):
            track = "TRACK_B"
        else:
            track = "MASTER"

    is_mnc_ee = any(mnc in c_low for mnc in MNC_ELECTRICAL_COMPANIES)
    is_junior = any(jr in t_low for jr in ("fresh", "junior", "graduate", "associate", "entry", "trainee", "odp", "enabler"))
    english_match = any(et in hay for et in ENGLISH_TOEFL_TERMS)

    # Transcript & TOEFL-aligned unified scoring:
    if is_id:
        if core_ee_hits:
            score = 86 + min(6, len(core_ee_hits) * 3)
            if is_mnc_ee:
                score += 6
            if is_junior:
                score += 2
            if english_match:
                score += 2
            score = min(98, score)
        else:
            score = 80 + min(4, len(hybrid_ee_context) * 2)
            if is_mnc_ee:
                score += 4
            if is_junior:
                score += 2
            if english_match:
                score += 2
            score = min(91, score)
    else:
        if core_ee_hits:
            score = 68 + min(8, len(core_ee_hits) * 2)
            if is_mnc_ee:
                score += 6
            if is_junior:
                score += 3
            if english_match:
                score += 4
            score = min(86, score)
        else:
            score = 66 + (4 if is_mnc_ee else 0) + (3 if is_junior else 0) + (2 if hybrid_ee_context else 0) + (3 if english_match else 0)
            score = min(80, score)

    tags_out = list(dict.fromkeys(all_hits + (["english_toefl_590"] if english_match else [])))[:6]
    return {
        "score": score,
        "track": track,
        "pillar": pillar,
        "isIndonesia": is_id,
        "englishMatch": english_match,
        "tags": tags_out,
    }


def fetch_board_jobs(board_tuple) -> list[dict]:
    ats, company, slug = board_tuple
    out = []
    try:
        if ats == "greenhouse":
            data = http_get_json(f"https://boards-api.greenhouse.io/v1/boards/{slug}/jobs?content=false")
            for j in data.get("jobs", []):
                title = str(j.get("title") or "").strip()
                loc = str((j.get("location") or {}).get("name") or "")
                ev = evaluate_job_strict(title, company, loc, "", "Greenhouse")
                if not ev:
                    continue
                out.append({
                    "id": f"gh_{slug}_{j.get('id')}",
                    "title": title,
                    "company": company,
                    "ats": "Greenhouse",
                    "location": loc or "Worldwide",
                    "salary": "Competitive",
                    "url": str(j.get("absolute_url") or ""),
                    "postedAt": str(j.get("updated_at") or "")[:10],
                    "matchScore": ev["score"],
                    "recommendedTrack": ev["track"],
                    "pillar": ev["pillar"],
                    "isIndonesia": ev["isIndonesia"],
                    "tags": ev["tags"],
                })
    except Exception:
        pass
    return out


def fetch_remote_aggregators() -> list[dict]:
    out = []
    # Strictly filter for Embedded / IoT / Hardware / Electrical / Systems engineering only
    for cat in ("devops-sysadmin", "software-dev"):
        try:
            data = http_get_json(f"https://remotive.com/api/remote-jobs?category={cat}&limit=35")
            for j in data.get("jobs", []):
                title = str(j.get("title") or "").strip()
                company = str(j.get("company_name") or "").strip()
                loc = str(j.get("candidate_required_location") or "")
                tags_txt = " ".join(j.get("tags") or [])
                ev = evaluate_job_strict(title, company, loc, tags_txt, "Remotive")
                if not ev:
                    continue
                out.append({
                    "id": f"rem_{j.get('id')}",
                    "title": title,
                    "company": company,
                    "ats": "Remotive",
                    "location": loc,
                    "salary": str(j.get("salary") or "Remote Competitive"),
                    "url": str(j.get("url") or ""),
                    "postedAt": str(j.get("publication_date") or "")[:10],
                    "matchScore": ev["score"],
                    "recommendedTrack": ev["track"],
                    "pillar": ev["pillar"],
                    "isIndonesia": ev["isIndonesia"],
                    "tags": ev["tags"],
                })
        except Exception:
            pass

    try:
        data = http_get_json("https://jobicy.com/api/v2/remote-jobs?count=40&tag=engineering")
        for j in data.get("jobs", []):
            title = str(j.get("jobTitle") or "").strip()
            company = str(j.get("companyName") or "").strip()
            loc = str(j.get("jobGeo") or "")
            ev = evaluate_job_strict(title, company, loc, "", "Jobicy")
            if not ev:
                continue
            out.append({
                "id": f"jcy_{j.get('id')}",
                "title": title,
                "company": company,
                "ats": "Jobicy",
                "location": loc or "Anywhere",
                "salary": "Remote Competitive",
                "url": str(j.get("url") or ""),
                "postedAt": str(j.get("pubDate") or "")[:10],
                "matchScore": ev["score"],
                "recommendedTrack": ev["track"],
                "pillar": ev["pillar"],
                "isIndonesia": ev["isIndonesia"],
                "tags": ev["tags"],
            })
    except Exception:
        pass
    return out


def load_public_id_jobs_from_tracker(tracker_csv: str, max_id_jobs: int = 75) -> list[dict]:
    """Export strictly ZERO-PII public Indonesia Electrical job cards into radar_feed.json so iPhone PWA also sees Indonesia core roles first."""
    import csv
    if not tracker_csv or not os.path.isfile(tracker_csv):
        return []
    out = []
    seen = set()
    with open(tracker_csv, "r", encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            st = str(r.get("status") or "").upper()
            if st not in ("DISCOVERED", "DRAFT_READY"):
                continue
            url = str(r.get("hr_email_or_url") or "").strip()
            if not is_specific_job_url(url) or "@" in url or "glints" in url.lower():
                continue
            clean_url = url.split("&qd=")[0].split("&tk=")[0]
            title = str(r.get("role") or "").strip()
            company = str(r.get("company") or "").strip()
            loc = str(r.get("location") or "Indonesia").strip()
            chan = str(r.get("channel") or "").strip()
            ev = evaluate_job_strict(title, company, loc, "", chan)
            if not ev or not ev["isIndonesia"]:
                continue
            key = re.sub(r"[^a-z0-9]+", "", (company + title).lower())
            if key in seen:
                continue
            seen.add(key)
            portal_label = (
                "JobStreet ID" if "jobstreet" in chan.lower() or "jobstreet" in clean_url.lower()
                else ("LinkedIn ID" if "linkedin" in chan.lower() or "linkedin" in clean_url.lower()
                else ("Indeed ID" if "indeed" in chan.lower() or "indeed" in clean_url.lower() else "Indonesia"))
            )
            out.append({
                "id": f"id_{str(r.get('job_id') or len(out)).lower()}",
                "title": title,
                "company": company,
                "ats": portal_label,
                "location": loc,
                "salary": str(r.get("salary_info") or "Not Disclosed"),
                "url": clean_url,
                "altUrls": str(r.get("alt_urls") or ""),
                "postedAt": str(r.get("discovered_date") or "")[:10],
                "firstSeen": str(r.get("discovered_date") or "")[:10],
                "lastSeen": str(r.get("last_seen_date") or r.get("discovered_date") or "")[:10],
                "matchScore": ev["score"],
                "recommendedTrack": ev["track"],
                "pillar": ev["pillar"],
                "isIndonesia": True,
                "tags": ev["tags"],
            })
    out.sort(key=lambda x: x["matchScore"], reverse=True)
    return out[:max_id_jobs]


LINKEDIN_ID_GUEST_QUERIES = [
    ("LinkedIn ID", "Electrical Engineer", "Indonesia"),
    ("LinkedIn ID", "Automation Engineer", "Indonesia"),
    ("LinkedIn ID", "PLC SCADA", "Indonesia"),
    ("LinkedIn ID", "Field Service", "Indonesia"),
    ("LinkedIn ID", "Power Solar Energy Engineer", "Indonesia"),
    ("LinkedIn ID", "Embedded IoT Telecommunication Engineer", "Indonesia"),
    ("LinkedIn ID", "Industrial IoT SCADA Software Engineer", "Indonesia"),
    ("LinkedIn APAC (Singapore)", "Electrical Automation SCADA Engineer", "Singapore"),
    ("LinkedIn Global (UAE/GCC)", "Electrical Commissioning Power Engineer", "United Arab Emirates"),
    ("LinkedIn Global (Australia)", "Power Systems SCADA Engineer", "Australia"),
]

_CLOUD_CO_NOISE = re.compile(
    r"\b(pt|cv|tbk|persero|indonesia|group|east\s+asia|asia\s+pacific|apac|pte|ltd|inc|llc|corp|corporation|gmbh|limited|holdings|holding|co)\b",
    re.I,
)


def _cloud_portal_id(url: str) -> str:
    low = (url or "").strip().lower()
    if not low:
        return ""
    if "linkedin.com" in low:
        m = re.search(r"/(?:comm/)?jobs/view/(?:[^/?#]*-)?(\d{6,})", low)
        if m:
            return f"linkedin:{m.group(1)}"
    if "jobstreet." in low or "seek.com" in low:
        m = re.search(r"/(?:id/)?job/(\d+)", low)
        if m:
            return f"jobstreet:{m.group(1)}"
    if "indeed.com" in low:
        m = re.search(r"[?&](?:v)?jk=([a-z0-9]+)", low)
        if m:
            return f"indeed:{m.group(1)}"
    return low.split("#")[0].rstrip("/")


def _cloud_norm_co(name: str) -> str:
    c = re.sub(r"[^a-z0-9]+", " ", _CLOUD_CO_NOISE.sub(" ", (name or "").lower())).strip()
    return c or re.sub(r"[^a-z0-9]+", " ", (name or "").lower()).strip()


def _cloud_norm_role(role: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", (role or "").lower().replace("&", " and ")).strip()


def _cloud_same_job(a: dict, b: dict) -> bool:
    ida = _cloud_portal_id(a.get("url", ""))
    idb = _cloud_portal_id(b.get("url", ""))
    if ida and idb and ida == idb:
        return True
    ca, cb = _cloud_norm_co(a.get("company", "")), _cloud_norm_co(b.get("company", ""))
    ra, rb = _cloud_norm_role(a.get("title", "")), _cloud_norm_role(b.get("title", ""))
    if not ca or not cb or not ra or not rb:
        return False
    if ca != cb and not (len(ca) >= 3 and ca in cb.split()) and not (len(cb) >= 3 and cb in ca.split()) and not (len(ca) >= 4 and len(cb) >= 4 and (ca in cb or cb in ca)):
        return False
    if ra == rb:
        return True
    ta, tb = set(ra.split()), set(rb.split())
    return (len(ta & tb) / len(ta | tb)) >= 0.85


def _fetch_linkedin_guest_single(kw_tuple: tuple, pages: int = 2) -> list[dict]:
    src_label = kw_tuple[0]
    kw = kw_tuple[1]
    loc_filter = kw_tuple[2] if len(kw_tuple) > 2 else "Indonesia"
    out = []
    for p in range(1, max(1, pages) + 1):
        params = urllib.parse.urlencode({
            "keywords": kw,
            "location": loc_filter,
            "f_TPR": "r604800",
            "sortBy": "DD",
            "start": str((p - 1) * 25),
        })
        url = f"https://www.linkedin.com/jobs-guest/jobs/api/seeMoreJobPostings/search?{params}"
        try:
            req = urllib.request.Request(
                url,
                headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0.0.0 Safari/537.36"},
            )
            with urllib.request.urlopen(req, timeout=10) as resp:
                raw_html = resp.read().decode("utf-8", "ignore")
            blocks = re.split(r'(?=<div[^>]+class="[^"]*base-card[^"]*")', raw_html)
            page_hits = 0
            for blk in blocks:
                lm = re.search(r'href="(https://[^"]*linkedin\.com/jobs/view/[^"?]+)', blk)
                tm = re.search(r'class="[^"]*base-search-card__title[^"]*"[^>]*>(.*?)</h', blk, re.S)
                cm = re.search(r'class="[^"]*base-search-card__subtitle[^"]*"[^>]*>(.*?)</h', blk, re.S)
                locm = re.search(r'class="[^"]*job-search-card__location[^"]*"[^>]*>(.*?)</span', blk, re.S)
                if not lm or not tm:
                    continue
                clean_s = lambda s: re.sub(r"\s+", " ", html_lib.unescape(re.sub(r"<[^>]+>", " ", s or ""))).strip()
                href = html_lib.unescape(lm.group(1)).split("?")[0].strip()
                title = clean_s(tm.group(1))
                company = clean_s(cm.group(1)) if cm else "LinkedIn Indonesia"
                loc = clean_s(locm.group(1)) if locm else "Indonesia"
                if not title or "***" in title or "***" in company:
                    continue
                page_hits += 1
                ev = evaluate_job_strict(title, company, loc, "", src_label)
                if not ev:
                    continue
                out.append({
                    "id": _cloud_portal_id(href).replace(":", "_"),
                    "title": title,
                    "company": company,
                    "ats": src_label,
                    "location": loc or loc_filter,
                    "salary": "Competitive",
                    "url": href,
                    "postedAt": dt.date.today().isoformat(),
                    "matchScore": ev["score"],
                    "recommendedTrack": ev["track"],
                    "pillar": ev["pillar"],
                    "isIndonesia": ev["isIndonesia"],
                    "tags": ev["tags"],
                })
            if page_hits == 0:
                break
            if p < pages:
                time.sleep(0.35)
        except Exception:
            break
    return out


def fetch_linkedin_indonesia_guest(pages_per_query: int = 2) -> list[dict]:
    if pages_per_query <= 0:
        return []
    found = []
    with ThreadPoolExecutor(max_workers=2) as pool:
        for res in pool.map(lambda q: _fetch_linkedin_guest_single(q, pages=pages_per_query), LINKEDIN_ID_GUEST_QUERIES):
            found.extend(res)
    return found


def merge_cloud_radar_feed(existing_path: str, fresh_jobs: list[dict], max_jobs: int = 120) -> tuple[list[dict], dict]:
    today = dt.date.today().isoformat()
    cutoff = (dt.date.today() - dt.timedelta(days=14)).isoformat()
    retained = []
    if existing_path and os.path.isfile(existing_path):
        try:
            prev = json.load(open(existing_path, "r", encoding="utf-8"))
            for old in prev.get("jobs", []):
                url = str(old.get("url") or "").strip()
                if not is_specific_job_url(url) or "glints" in url.lower():
                    continue
                ls = str(old.get("lastSeen") or old.get("postedAt") or today)[:10]
                if ls < cutoff:
                    continue
                ev = evaluate_job_strict(old.get("title", ""), old.get("company", ""), old.get("location", ""), " ".join(old.get("tags") or []), old.get("ats", ""))
                if not ev:
                    continue
                old_clean = dict(old)
                old_clean["matchScore"] = ev["score"]
                old_clean["recommendedTrack"] = ev["track"]
                old_clean["isIndonesia"] = ev["isIndonesia"]
                old_clean["firstSeen"] = str(old.get("firstSeen") or old.get("postedAt") or today)[:10]
                old_clean["lastSeen"] = ls
                old_clean["isNew"] = old_clean["firstSeen"] == today
                retained.append(old_clean)
        except Exception:
            retained = []

    consolidated = list(retained)
    new_count = 0
    dup_count = 0
    for item in fresh_jobs:
        ev = evaluate_job_strict(item.get("title", ""), item.get("company", ""), item.get("location", ""), " ".join(item.get("tags") or []), item.get("ats", ""))
        if not ev:
            continue
        inc = dict(item)
        inc.setdefault("firstSeen", today)
        inc["lastSeen"] = today
        matched_idx = -1
        for i, ex in enumerate(consolidated):
            if _cloud_same_job(ex, inc):
                matched_idx = i
                break
        if matched_idx >= 0:
            ex = consolidated[matched_idx]
            ex["lastSeen"] = today
            if inc.get("firstSeen", today) < ex.get("firstSeen", today):
                ex["firstSeen"] = inc["firstSeen"]
            ex["isNew"] = ex["firstSeen"] == today
            ex["matchScore"] = max(int(ex.get("matchScore") or 0), int(inc.get("matchScore") or 0))
            if inc.get("url") and inc["url"] != ex.get("url"):
                alts = [u.strip() for u in str(ex.get("altUrls") or "").split(" | ") if u.strip()]
                if inc["url"] not in alts:
                    alts.append(inc["url"])
                    ex["altUrls"] = " | ".join(alts[:3])
            dup_count += 1
        else:
            inc["firstSeen"] = inc.get("firstSeen") or today
            inc["lastSeen"] = today
            inc["isNew"] = inc["firstSeen"] == today
            consolidated.append(inc)
            new_count += 1

    consolidated.sort(
        key=lambda x: (1 if x.get("isIndonesia") else 0, 1 if x.get("isNew") else 0, int(x.get("matchScore") or 0)),
        reverse=True,
    )
    return consolidated[:max_jobs], {"new_added": new_count, "duplicates_skipped": dup_count, "retained_active": len(retained)}


def collect_ats_radar(max_jobs: int = 120, tracker_csv: str = "", linkedin_pages: int = 2, existing_out: str = "") -> dict:
    all_jobs = []
    if tracker_csv:
        all_jobs.extend(load_public_id_jobs_from_tracker(tracker_csv, max_id_jobs=75))
    if linkedin_pages > 0:
        all_jobs.extend(fetch_linkedin_indonesia_guest(pages_per_query=linkedin_pages))
    with ThreadPoolExecutor(max_workers=6) as pool:
        for res in pool.map(fetch_board_jobs, PUBLIC_ATS_BOARDS):
            all_jobs.extend(res)
    all_jobs.extend(fetch_remote_aggregators())

    deduped, dedup_stats = merge_cloud_radar_feed(existing_out, all_jobs, max_jobs=max_jobs)
    return {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "focus": "Global Electrical, Power, PLC/SCADA & IIoT Engineering (Indonesia Priority #1 + APAC/GCC/EU/AU/Remote + English/TOEFL 590)",
        "sourcesScanned": len(PUBLIC_ATS_BOARDS) + 3 + (len(LINKEDIN_ID_GUEST_QUERIES) if linkedin_pages > 0 else 0) + (3 if tracker_csv and os.path.isfile(tracker_csv) else 0),
        "totalMatchedBeforeCap": len(all_jobs),
        "dedupStats": dedup_stats,
        "jobs": deduped,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply Studio v6.0 24/7 Cloud + Local Electrical Precision Radar")
    parser.add_argument(
        "--out",
        default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "pwa", "radar_feed.json"),
        help="Output path for radar_feed.json",
    )
    parser.add_argument(
        "--include-tracker",
        default="",
        help="Optional path to APPLICATION_TRACKER.csv to include public zero-PII Indonesia Electrical job links",
    )
    parser.add_argument("--linkedin-pages", type=int, default=2, help="LinkedIn Guest API pages per EE query (0 to skip)")
    parser.add_argument("--max-jobs", type=int, default=120)
    args = parser.parse_args()

    payload = collect_ats_radar(
        max_jobs=args.max_jobs,
        tracker_csv=args.include_tracker,
        linkedin_pages=args.linkedin_pages,
        existing_out=args.out,
    )
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)
    size_kb = os.path.getsize(args.out) / 1024.0
    id_n = sum(1 for j in payload["jobs"] if j.get("isIndonesia"))
    new_n = sum(1 for j in payload["jobs"] if j.get("isNew"))
    print(f"[ATS_RADAR v6.0] Scanned {payload['sourcesScanned']} sources -> saved {len(payload['jobs'])} EE-focused jobs (ID={id_n}, Remote={len(payload['jobs'])-id_n}, BARU={new_n}) to {args.out} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
