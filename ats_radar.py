"""
Apply Studio v5.0 - Strict Precision ATS & Remote Radar (Zero Server, Zero AI Token, Zero PII)
==============================================================================================
Focuses strictly on Indonesia / APAC / Worldwide Remote engineering roles matching
Oktafian Bayu Prakosa's actual verified profile:
  - Track A: Electrical, Power, PLC, SCADA, Instrumentation, Commissioning, Field Service, Solar/Energy
  - Track B: Backend, Full-Stack, Laravel/PHP, Python, DevOps, Linux, Embedded/ESP32, IIoT/MQTT
Strictly eliminates US-only / UK-only / EU-only / Mandarin-only / Senior / Non-Engineering spam.
"""

import argparse
from concurrent.futures import ThreadPoolExecutor
import datetime as dt
import json
import os
import re
import urllib.request

# Strictly curated boards that hire in Indonesia / APAC / Worldwide Remote (NO US-only defense/fintech)
PUBLIC_ATS_BOARDS = [
    ("greenhouse", "Xendit", "xendit"),
    ("greenhouse", "Workato", "workato"),
    ("greenhouse", "Canonical", "canonical"),
    ("greenhouse", "GitLab", "gitlab"),
    ("greenhouse", "Cloudflare", "cloudflare"),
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
]

APAC_WORLDWIDE_TERMS = [
    "singapore", "malaysia", "apac", "southeast asia", "asia pacific",
    "worldwide", "anywhere in the world", "anywhere", "global", "remote - global",
    "home based - worldwide", "home based - apac", "asia only",
]

STRICT_LOC_REJECTS = [
    "united states", "u.s.", "usa", "us only", "us remote", "remote (us)", "remote - us",
    "us - remote", "san francisco", "new york", "boston", "austin", "chicago", "alameda",
    "seattle", "mississippi", "california", "texas", "united kingdom", "remote, uk",
    "remote, united kingdom", "london", "canada", "remote, canada", "poland", "germany",
    "france", "spain", "netherlands", "europe", "emea", "americas", "latam", "brazil",
    "mexico", "japan", "tokyo", "taiwan", "taipei", "korea", "seoul", "china",
    "mandarin", "chinese speaking", "cantonese", "india only", "bengaluru", "bangalore",
    "australia only", "sydney", "melbourne", "clearance", "citizen", "nordics",
]

STRICT_ROLE_REJECTS = [
    "customer success", "office assistant", "executive assistant", "virtual assistant",
    "assistant", "project manager", "product manager", "program manager", "pmo",
    "service desk", "helpdesk", "desktop engineer", "desktop support", "tier iii",
    "recruiter", "talent acquisition", "sales", "account executive", "business development",
    "marketing", "gtm", "growth ", "analytics manager", "manager", "director", "vp ",
    "vice president", "head of", "chief ", "principal", "staff ", "senior", "sr.", "sr ",
    "lead ", "architect", "fellow", "phd", "engineer 4", "engineer iv", "engineer iii",
    "engineer ii", "level 4", "level 3", "mandarin", "japanese", "korean",
    "unity ", "ruby on rails", "ruby)", "sap ", "abap", ".net", "java developer",
    "backend developer (java)", "junior java", "ios ", "swift", "android developer",
    "cdp specialist", "llm engineer", "machine learning engineer", "designer",
    "copywriter", "content writer", "legal", "counsel", "attorney", "finance",
    "accounting", "hr ", "human resources", "payroll", "nurse", "chef", "driver",
    "security guard", "cleaning", "barista", "kasir", "intern ", "internship",
    "lamaranmu berhasil", "hapus hal ini", "new jobs match", "tips cv", "your application",
]

TITLE_TRACK_A_SIGNALS = [
    "electrical", "elektro", "listrik", "automation", "otomasi", "plc", "scada",
    "hmi", "control", "instrumentation", "instrumentasi", "power", "switchgear",
    "substation", "commissioning", "field service", "fse", "field engineer",
    "maintenance", "facility", "production engineer", "electro", "protection",
    "relay", "energy", "solar", "renewable", "data center", "utility", "mep",
    "mechatronics", "robotics", "hardware", "electronics", "cyme", "etap",
]

TITLE_TRACK_B_SIGNALS = [
    "software engineer", "software developer", "backend", "full stack", "full-stack",
    "fullstack", "laravel", "php", "python", "devops", "devsecops", "embedded",
    "firmware", "iot", "iiot", "linux", "systems engineer", "system integration",
    "network engineer", "infrastructure engineer", "application engineer",
    "forward deployed", "operations support system", "platform engineer",
    "support engineer", "qa engineer", "test engineer", "management trainee",
    "graduate engineer", "enabler",
]

MNC_PRIORITY_COMPANIES = [
    "schneider", "siemens", "eaton", "abb", "hitachi", "alstom", "yokogawa",
    "rockwell", "honeywell", "bosch", "slb", "schlumberger", "sidel", "aws",
    "amazon web services", "shell", "freeport", "vale", "toyota", "astra",
    "unilever", "nestle", "pertamina", "pln", "inka", "kai", "xendit", "workato",
    "canonical", "gitlab", "cloudflare", "ntt data", "formulatrix", "delos",
]


def http_get_json(url: str, timeout: int = 12):
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; ApplyStudioRadar/5.0)"},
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

    # Location check: Indonesia/APAC/Worldwide ONLY (strict allowlist + strict denylist)
    is_id = is_indonesia_location(location, company, channel)
    has_apac_world = any(ok in loc_low for ok in APAC_WORLDWIDE_TERMS)
    has_reject_loc = any(rej in loc_low or rej in t_low for rej in STRICT_LOC_REJECTS)

    if is_id:
        # Even for Indonesia listings, reject explicit Mandarin/Japanese/Korean language requirements
        if any(lang_rej in t_low for lang_rej in ("mandarin", "chinese speaking", "japanese", "korean")):
            return None
        if any(lang_req in blob_low for lang_req in ("mandarin speaker", "fluent in mandarin", "fluent in japanese", "jlpt n1", "jlpt n2", "korean speaker")):
            return None
    else:
        if has_reject_loc or not has_apac_world:
            return None
        # Reject multi-region strings that explicitly list Americas/EMEA without Worldwide/APAC/Indonesia
        if "americas" in loc_low and "worldwide" not in loc_low and "apac" not in loc_low:
            return None

    # Role relevance MUST appear in title (prevents Marketing/Office Assistant matching generic "remote" or "automation" in body)
    hits_a = [k for k in TITLE_TRACK_A_SIGNALS if k in t_low]
    hits_b = [k for k in TITLE_TRACK_B_SIGNALS if k in t_low]
    if not hits_a and not hits_b:
        return None

    # Track selection (check body too if tie)
    extra_a = sum(1 for k in TITLE_TRACK_A_SIGNALS if k in hay)
    extra_b = sum(1 for k in TITLE_TRACK_B_SIGNALS if k in hay)
    if len(hits_a) > len(hits_b):
        track = "TRACK_A"
    elif len(hits_b) > len(hits_a):
        track = "TRACK_B"
    else:
        track = "TRACK_A" if extra_a >= extra_b else "TRACK_B"

    if any(m in t_low for m in ("management trainee", "graduate", "enabler", "system integration")):
        track = "MASTER" if not hits_a else track

    # Unified scoring: Indonesia ALWAYS ranks 78-98 above Worldwide Remote 65-77
    if is_id:
        score = 78 + min(10, (len(hits_a) + len(hits_b)) * 4)
        if any(mnc in c_low for mnc in MNC_PRIORITY_COMPANIES):
            score += 8
        if any(jr in t_low for jr in ("fresh", "junior", "graduate", "associate", "entry", "staff", "trainee", "enabler")):
            score += 4
        score = min(98, score)
    else:
        score = 65 + min(8, (len(hits_a) + len(hits_b)) * 3)
        if any(jr in t_low for jr in ("junior", "graduate", "associate", "entry")):
            score += 4
        score = min(77, score)

    tags = (hits_a + hits_b)[:6]
    return {
        "score": score,
        "track": track,
        "isIndonesia": is_id,
        "tags": tags,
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
                    "isIndonesia": ev["isIndonesia"],
                    "tags": ev["tags"],
                })
    except Exception:
        pass
    return out


def fetch_remote_aggregators() -> list[dict]:
    out = []
    # Strictly software-dev & devops categories ONLY (never marketing/office!)
    for cat in ("software-dev", "devops-sysadmin"):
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
                    "isIndonesia": ev["isIndonesia"],
                    "tags": ev["tags"],
                })
        except Exception:
            pass

    # Jobicy engineering public JSON feed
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
                "isIndonesia": ev["isIndonesia"],
                "tags": ev["tags"],
            })
    except Exception:
        pass
    return out


def collect_ats_radar(max_jobs: int = 40) -> dict:
    all_jobs = []
    with ThreadPoolExecutor(max_workers=8) as pool:
        for res in pool.map(fetch_board_jobs, PUBLIC_ATS_BOARDS):
            all_jobs.extend(res)
    all_jobs.extend(fetch_remote_aggregators())

    seen_keys = set()
    deduped = []
    all_jobs.sort(key=lambda x: (1 if x.get("isIndonesia") else 0, x["matchScore"]), reverse=True)
    for item in all_jobs:
        k = re.sub(r"[^a-z0-9]+", "", (item["company"] + item["title"]).lower())
        if k in seen_keys:
            continue
        seen_keys.add(k)
        deduped.append(item)
        if len(deduped) >= max_jobs:
            break

    return {
        "generatedAt": dt.datetime.now(dt.timezone.utc).isoformat(),
        "sourcesScanned": len(PUBLIC_ATS_BOARDS) + 3,
        "totalMatchedBeforeCap": len(all_jobs),
        "jobs": deduped,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Apply Studio v5.0 Strict Precision Indonesia + Worldwide Radar")
    parser.add_argument(
        "--out",
        default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "pwa", "radar_feed.json"),
        help="Output path for radar_feed.json",
    )
    parser.add_argument("--max-jobs", type=int, default=40)
    args = parser.parse_args()

    payload = collect_ats_radar(max_jobs=args.max_jobs)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=True)
    size_kb = os.path.getsize(args.out) / 1024.0
    print(f"[ATS_RADAR v5] Scanned {payload['sourcesScanned']} clean sources -> saved {len(payload['jobs'])} high-precision jobs to {args.out} ({size_kb:.1f} KB)")


if __name__ == "__main__":
    main()
