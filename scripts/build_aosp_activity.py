#!/usr/bin/env python3
"""
Tier2 real-data builder: per-category development activity from real git history.

For each visual lane we pick a representative AOSP repo (aosp-mirror on GitHub),
treeless-clone it (--filter=tree:0 --bare, commits only) and aggregate REAL
commits / merges / distinct-authors per year. Merged into src/data/aosp-real.json
under "activityByCat". Lanes without a representative AOSP repo (Wear, IoT/Things)
are marked structuralOnly.

Idempotent: re-uses existing clones in data_raw/.
"""
import json, os, subprocess, sys, collections

RAW = "data_raw"
OUT = "src/data/aosp-real.json"
GS = "https://android.googlesource.com/platform/"   # official, supports --filter=tree:0

# category -> ordered candidate googlesource paths (first that exists is used)
REPOS = {
    "Core OS":      ["system/core"],
    "Native":       ["bionic"],
    "Runtime/ART":  ["art"],
    "Framework":    ["frameworks/base"],
    "Graphics":     ["frameworks/native"],
    "Media":        ["frameworks/av"],
    "Connectivity": ["packages/modules/Connectivity", "frameworks/opt/net/wifi"],
    "Apps":         ["packages/apps/Settings"],
    "Security":     ["system/security"],
    "Kernel/HAL":   ["hardware/interfaces", "hardware/libhardware"],
    "Build":        ["build", "build/soong"],
    "TV":           ["packages/apps/TV", "packages/apps/TvSettings"],
    "Automotive":   ["packages/services/Car"],
    "AI/ML":        ["packages/modules/NeuralNetworks"],
    # Wear / IoT-Things: no representative repo in AOSP platform -> structuralOnly
}

def run(args, timeout=300):
    return subprocess.run(args, capture_output=True, text=True, timeout=timeout)

def slug(path):
    return "platform_" + path.replace("/", "_")

def exists(path):
    r = run(["git", "ls-remote", "--exit-code", GS + path, "HEAD"], timeout=40)
    return r.returncode == 0

def clone(path):
    dest = os.path.join(RAW, slug(path) + ".git")
    if os.path.isdir(dest):
        return dest
    print(f"    clone {path} ...", end=" ", flush=True)
    r = run(["git", "clone", "--filter=tree:0", "--bare", "--quiet", GS + path, dest], timeout=1200)
    if r.returncode != 0:
        print("FAIL"); print(r.stderr[-300:], file=sys.stderr); return None
    sz = run(["du", "-sh", dest]).stdout.split()[0]
    print(f"ok ({sz})")
    return dest

def aggregate(gitdir):
    r = run(["git", "-C", gitdir, "log", "--pretty=%ad|%ae|%p", "--date=format:%Y", "HEAD"], timeout=300)
    yc, ym, ya = collections.Counter(), collections.Counter(), collections.defaultdict(set)
    for line in r.stdout.splitlines():
        p = line.split("|")
        if len(p) < 3 or not p[0].isdigit():
            continue
        y = int(p[0]); yc[y] += 1
        if len(p[2].split()) >= 2: ym[y] += 1
        ya[y].add(p[1].lower())
    out = {}
    for y in sorted(yc):
        out[str(y)] = {"commits": yc[y], "merges": ym[y], "authors": len(ya[y])}
    return out

def main():
    os.makedirs(RAW, exist_ok=True)
    data = json.load(open(OUT, encoding="utf-8"))
    activity, repo_for, structural = {}, {}, []
    for cat, cands in REPOS.items():
        repo = next((c for c in cands if exists(c)), None)
        if not repo:
            print(f"  {cat}: no repo (tried {cands})"); structural.append(cat); continue
        gd = clone(repo)
        if not gd:
            structural.append(cat); continue
        agg = aggregate(gd)
        activity[cat] = agg; repo_for[cat] = repo
        yrs = sorted(int(y) for y in agg)
        tot = sum(v["commits"] for v in agg.values())
        print(f"  {cat:13s} <- {repo:42s} {yrs[0]}-{yrs[-1]}  commits={tot}")
    for cat in ["Wear", "IoT/Things"]:
        if cat not in activity: structural.append(cat)

    data["activityByCat"] = activity
    data["repoForCat"] = repo_for
    data["structuralOnly"] = sorted(set(structural))
    data["meta"]["activitySource"] = (
        "REAL per-year commits/merges/authors from treeless git clones of representative "
        "aosp-mirror repos (one per lane). Each repo is a real proxy for its category; "
        "values are measured, not estimated. Lanes in structuralOnly have no AOSP repo.")
    json.dump(data, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"\nwrote {OUT}  (activity for {len(activity)} lanes, structuralOnly={data['structuralOnly']})")

if __name__ == "__main__":
    main()
