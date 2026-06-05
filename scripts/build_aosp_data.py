#!/usr/bin/env python3
"""
Tier1 real-data builder for android-civilization-flow.

Fetches the REAL AOSP repo manifest (platform/manifest) for a series of Android
release branches from android.googlesource.com, counts the real number of repos
(projects) and groups them into category lanes by manifest path. Produces a real
repos-over-time curve + per-category real repo counts + real category inception
years. Output: src/data/aosp-real.json.

This is REAL measured structural data (repo counts from the actual manifest).
Per-lane *commit activity* is added separately by the Tier2 git analysis.
"""
import base64, json, re, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone

BASE = "https://android.googlesource.com/platform/manifest/+"

# (year, [candidate refs]) — first ref that returns 200 wins. Years = release year.
VERSIONS = [
    (2009, ["refs/tags/android-1.6_r1"]),
    (2010, ["refs/tags/android-2.2_r1", "refs/tags/android-2.1_r1"]),
    (2011, ["refs/tags/android-4.0.1_r1", "refs/tags/android-2.3.7_r1"]),
    (2012, ["refs/tags/android-4.2_r1", "refs/tags/android-4.1.1_r1"]),
    (2013, ["refs/tags/android-4.4_r1", "refs/tags/android-4.3_r1"]),
    (2014, ["refs/tags/android-5.0.0_r1"]),
    (2015, ["refs/tags/android-6.0.0_r1"]),
    (2016, ["refs/tags/android-7.0.0_r1", "refs/tags/android-7.1.0_r1"]),
    (2017, ["refs/tags/android-8.0.0_r4", "refs/tags/android-8.1.0_r1"]),
    (2018, ["refs/tags/android-9.0.0_r1"]),
    (2019, ["refs/tags/android-10.0.0_r1"]),
    (2020, ["refs/tags/android-11.0.0_r1"]),
    (2021, ["refs/tags/android-12.0.0_r1"]),
    (2022, ["refs/tags/android-13.0.0_r1"]),
    (2023, ["refs/tags/android-14.0.0_r1"]),
    (2024, ["refs/tags/android-15.0.0_r1"]),
    (2025, ["refs/tags/android-16.0.0_r1", "refs/heads/main"]),
    (2026, ["refs/heads/main"]),
]

# Ordered category rules (first match on the lowercased path wins). Maps real AOSP
# manifest paths to the 16 visual lanes. Generic third-party (external/*) falls to Native.
RULES = [
    ("AI/ML",        re.compile(r"(nnapi|neuralnetwork|tensorflow|tflite|litert|executorch|/ml[/_]|mlkit|/nn/)")),
    ("Automotive",   re.compile(r"(^car$|/car$|/car/|automotive|vehicle|evs)")),
    ("TV",           re.compile(r"(^tv$|/tv/|/tv$|leanback|tvprovider|mediahome)")),
    ("Wear",         re.compile(r"(wear|clockwork)")),
    ("IoT/Things",   re.compile(r"(things|brillo|weave|iot)")),
    ("Runtime/ART",  re.compile(r"(^art$|/art$|^dalvik|/dalvik|libcore|libnativehelper)")),
    ("Security",     re.compile(r"(trusty|keystore|keymaster|selinux|/security|boringssl|conscrypt|/crypto|gatekeeper|sepolicy|avb)")),
    ("Connectivity", re.compile(r"(/net[/_]|wifi|wpa_supplicant|bluetooth|/bt[/_]|telephony|connectivity|nfc|netd|dnsmasq)")),
    ("Media",        re.compile(r"(media|/av$|/av/|codec|/drm|audio|camera|stagefright|libvpx|ffmpeg|tremolo|sonivox)")),
    ("Graphics",     re.compile(r"(skia|/gpu|vulkan|/egl|opengl|surfaceflinger|gralloc|renderscript|freetype|harfbuzz|swiftshader)")),
    ("Apps",         re.compile(r"(^packages/apps|/apps/|launcher|/inputmethod|/providers/)")),
    ("Framework",    re.compile(r"(^frameworks|/framework)")),
    ("Kernel/HAL",   re.compile(r"(^kernel|/kernel|^hardware|/hal[/_]|^device/|/drivers)")),
    ("Build",        re.compile(r"(^build|/build/|^prebuilts|^tools|/toolchain|^sdk|soong|^developers|^development|/cts|platform_testing|^test$|/tests?$)")),
    ("Core OS",      re.compile(r"(^system|/system|^bionic|^bootable|init|/libutils|/libcutils|/liblog|/vold|/logd)")),
]
FALLBACK = "Native"   # external/* third-party native libraries, etc.

CATS = ["Core OS","Native","Runtime/ART","Framework","Graphics","Media","Connectivity",
        "Apps","Security","Kernel/HAL","Build","TV","Automotive","Wear","IoT/Things","AI/ML"]

def fetch(ref):
    url = f"{BASE}/{ref}/default.xml?format=TEXT"
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            if r.status != 200:
                return None
            return base64.b64decode(r.read()).decode("utf-8", "replace")
    except urllib.error.HTTPError:
        return None
    except Exception as e:
        print("  ! error", ref, e, file=sys.stderr)
        return None

def categorize(path):
    p = path.lower()
    for name, rx in RULES:
        if rx.search(p):
            return name
    return FALLBACK

def parse(xml):
    counts = {c: 0 for c in CATS + [FALLBACK]}
    total = 0
    for proj in re.findall(r'<project\b[^>]*>', xml):
        m = re.search(r'path="([^"]+)"', proj) or re.search(r'name="([^"]+)"', proj)
        if not m:
            continue
        total += 1
        counts[categorize(m.group(1))] += 1
    return total, counts

def main():
    series = []
    for year, refs in VERSIONS:
        xml = None; used = None
        for ref in refs:
            xml = fetch(ref)
            if xml:
                used = ref; break
            time.sleep(0.2)
        if not xml:
            print(f"{year}: no manifest (tried {refs})", file=sys.stderr); continue
        total, counts = parse(xml)
        series.append({"year": year, "ref": used.split('/')[-1], "repos": total, "perCat": counts})
        print(f"{year}: repos={total:5d}  ({used.split('/')[-1]})")
        time.sleep(0.2)

    # real inception year per category = first year with >=1 repo
    inception = {}
    for c in CATS + [FALLBACK]:
        for s in series:
            if s["perCat"].get(c, 0) > 0:
                inception[c] = s["year"]; break

    out = {
        "meta": {
            "source": "AOSP platform/manifest (android.googlesource.com), real release-branch manifests",
            "kind": "REAL structural data: repo (project) counts per release, grouped into lanes by manifest path",
            "note": "Repo counts and category inception are REAL (parsed from the actual manifest). "
                    "Path->lane grouping is rule-based (see scripts/build_aosp_data.py). "
                    "Per-lane commit activity is added by the Tier2 git analysis.",
            "fetchedAt": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "categories": CATS + [FALLBACK],
        },
        "reposByYear": series,
        "inception": inception,
    }
    out_path = "src/data/aosp-real.json"
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print(f"\nwrote {out_path}  ({len(series)} release points)")
    print("inception:", inception)

if __name__ == "__main__":
    main()
