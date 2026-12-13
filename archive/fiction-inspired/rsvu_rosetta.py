"""RSVU Rosetta Stone research bridge, v0.001.
This is a decipherment aid, NOT a new Gallifreyan alphabet or a verified
general translator. Five Old High name/role associations from secondary
transcriptions of The Making of Doctor Who (1972); exact original page still
needs verification. Circular matches must be supplied as evidence, never invented.

Examples:
 python rsvu_rosetta.py translate english "Court Archivist"
 python rsvu_rosetta.py translate old_high "Øμ³-∝"
 python rsvu_rosetta.py measure traced_glyph.json
 python rsvu_rosetta.py --self-test
Optional --pairs JSON file: {"doctor":{"circular_id":"glyph001",
 "source":"specific independently checked source", "verified":true}}
The status is supplied by the researcher, not validated by this program.
Geometry JSON: {"circles":[[x,y,r], ...],"ordered_path":[[x,y],...]}
Coordinates must be traced manually in consistent units. The optional ordered
path must be explicit in the inscription; do not arbitrarily order vertices.
"""
import argparse, json, math, statistics, itertools

PHI=(1+math.sqrt(5))/2
GOLD=2*math.pi/PHI**2
ORDER=["golden ratio and angle","Bode spacing","sacred geometry","prime structure","RSVU recurrence"]
CRIBS={
 "doctor": {"english":"Doctor","old_high":"∂³Σx²","working_gloss":"transform",
            "working_transcription":"∂³Σx²"},
 "prosecutor":{"english":"Prosecutor","old_high":"ᔑx²-›‾‹","working_gloss":"move",
              "working_transcription":"Sx² → v"},
 "defense":{"english":"Counsel for the Defense","old_high":"Δ:ʮ≠β","working_gloss":"orient",
            "working_transcription":"Δ:ψ ≠ β"},
 "reporter":{"english":"Official Court Reporter","old_high":"ⵋᵅ/₆↑∝","working_gloss":"scale",
             "working_transcription":"χ^α/δ ↑ α"},
 "archivist":{"english":"Court Archivist","old_high":"Øμ³-∝","working_gloss":"form and record",
              "working_transcription":"∅μ³ − α"}
}
SOURCE="https://tardis.fandom.com/wiki/The_Making_of_Doctor_Who"
ALIASES={"the doctor":"doctor","defense counsel":"defense","defence counsel":"defense",
         "counsel for the defence":"defense","court reporter":"reporter"}
def bridge(text,language,pairs=None):
    pairs=pairs or {}
    text=text.strip()
    ids=[]
    for k,v in CRIBS.items():
        match= (language=="english" and (v["english"].casefold()==text.casefold() or ALIASES.get(text.casefold())==k))
        match|= (language=="old_high" and v["old_high"]==text)
        p=pairs.get(k,{})
        valid=p.get("verified") is True and bool(p.get("source")) and bool(p.get("circular_id"))
        match|= (language=="circular" and valid and p["circular_id"]==text)
        if match: ids.append(k)
    if len(ids)!=1: return {"status":"unresolved or ambiguous","input":text,"candidates":ids}
    k=ids[0]; p=pairs.get(k,{})
    valid=p.get("verified") is True and bool(p.get("source")) and bool(p.get("circular_id"))
    # Require bidirectional uniqueness: do not accept duplicated verified glyph IDs.
    if valid and sum(x.get("verified") is True and bool(x.get("source")) and x.get("circular_id")==p["circular_id"] for x in pairs.values())!=1:
        valid=False
    return {"id":k,**CRIBS[k],"old_high_status":"secondary source transcription; English role association, not literal semantics",
            "old_high_source":SOURCE,"working_gloss_status":"project hypothesis only",
            "circular_id":p["circular_id"] if valid else None,
            "circular_status":"researcher-supplied verified pairing" if valid else "unresolved",
            "circular_source":p.get("source") if valid else None}

def angular_distance(a,b):
    return abs(math.atan2(math.sin(a-b),math.cos(a-b)))
def prime(n):return n>=2 and all(n%d for d in range(2,math.isqrt(n)+1))
def residual(r,target):
    # fit one positive scale only; compare same number of radii under all hypotheses
    a=sum(x*y for x,y in zip(r,target))/sum(x*x for x in target)
    return math.sqrt(sum((x-a*y)**2 for x,y in zip(r,target))/len(r))/max(r)
def measure(doc):
    c=[tuple(map(float,z)) for z in doc.get("circles",[])]
    if not c or any(len(z)!=3 or z[2]<=0 or not all(map(math.isfinite,z)) for z in c):
        raise ValueError("Supply finite traced [x,y,r] circles with r>0")
    rr=sorted(z[2] for z in c)
    # Select concentric groups with a declared tolerance relative to largest radius.
    tol=float(doc.get("center_tolerance",max(rr)*.01))
    if not math.isfinite(tol) or tol<0: raise ValueError("Invalid center tolerance")
    groups=[]
    for z in sorted(c):
        for g in groups:
            if all(math.hypot(z[0]-q[0],z[1]-q[1])<=tol for q in g):
                g.append(z);break
        else: groups.append([z])
    radial=[]; edges=[]; tangencies=[]
    for g in groups:
        r=sorted(set(z[2] for z in g)); n=len(r)
        if n<3: continue
        bode=[4]+[4+3*2**k for k in range(n-1)]
        radial.append({"radii":r,"phi_fit":residual(r,[PHI**k for k in range(n)]),
                       "bode_fit":residual(r,bode),"linear_fit":residual(r,list(range(1,n+1))),
                       "sqrt2_fit":residual(r,[math.sqrt(2)**k for k in range(n)]),
                       "sqrt3_fit":residual(r,[math.sqrt(3)**k for k in range(n)])})
    angles=[]
    for i,j in itertools.combinations(range(len(c)),2):
        a,b=c[i],c[j]; d=math.hypot(a[0]-b[0],a[1]-b[1])
        if d==0 and a[2]==b[2]:continue # coincident circles: not two isolated crossings
        if abs(d-a[2]-b[2])<=tol or abs(d-abs(a[2]-b[2]))<=tol:
            tangencies.append([i,j]); continue
        if abs(a[2]-b[2])<d<a[2]+b[2]:
            edges.append([i,j])
            x=(a[2]**2+b[2]**2-d*d)/(2*a[2]*b[2])
            angles.append(math.degrees(math.acos(max(-1,min(1,x)))))
    # Graph cycle rank measures cycles in the circle-intersection adjacency graph,
    # not the number of physical trajectories.
    parent=list(range(len(c)))
    def find(n):
        while parent[n]!=n:n=parent[n]
        return n
    for a,b in edges:parent[find(a)]=find(b)
    components=len({find(i) for i in range(len(c))})
    path=doc.get("ordered_path",[])
    path_angles=[]
    # explicit traversal around supplied origin only
    if path and "origin" in doc:
        ox,oy=map(float,doc["origin"])
        aa=[math.atan2(y-oy,x-ox) for x,y in path]
        path_angles=[angular_distance(x,y) for x,y in zip(aa,aa[1:])]
    return {"order":ORDER,
      "golden":{"golden_ratio":PHI,"golden_angle_deg":math.degrees(GOLD),
                "concentric_phi_residuals":[g["phi_fit"] for g in radial],
                "path_golden_angle_mean_error_deg":statistics.mean(math.degrees(abs(x-GOLD)) for x in path_angles) if path_angles else None},
      "bode":{"concentric_bode_residuals":[g["bode_fit"] for g in radial],
              "linear_control_residuals":[g["linear_fit"] for g in radial]},
      "sacred_geometry":{"concentric_ratio_models":radial,"intersection_angles_deg":angles,
                         "angle_error_to_60_90_120_deg":[min(abs(a-b) for b in [60,90,120]) for a in angles]},
      "prime":{"circle_count":len(c),"prime_circle_count":prime(len(c)),
               "isolated_crossings":2*len(edges),"prime_crossing_count":prime(2*len(edges))},
      "rsvu":{"intersecting_circle_pairs":edges,"approx_tangent_pairs":tangencies,
              "connected_components":components,"adjacency_cycle_rank":len(edges)-len(c)+components},
      "translation_status":"Geometry describes candidates only; no semantic mapping follows from a low residual."}

def test():
    for k,v in CRIBS.items():
        assert bridge(v["english"],"english")["old_high"]==v["old_high"]
        assert bridge(v["old_high"],"old_high")["english"]==v["english"]
        assert bridge(v["english"],"english")["circular_id"] is None
    assert bridge("hello","english")["status"].startswith("unresolved")
    # Synthetic test only, never evidence of a real inscription.
    pairs={"doctor":{"circular_id":"test-glyph","source":"synthetic fixture","verified":True}}
    assert bridge("test-glyph","circular",pairs)["id"]=="doctor"
    assert bridge("Doctor","english",pairs)["circular_id"]=="test-glyph"
    g=measure({"circles":[[0,0,4],[0,0,7],[0,0,10],[0,0,16]],"center_tolerance":0})
    assert g["bode"]["concentric_bode_residuals"][0]<1e-12
    assert g["bode"]["linear_control_residuals"][0]>0
    print("PASS: five reversible role associations; unknown rejection; simulated pairing; mathematical geometry fixture")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--self-test",action="store_true")
    sub=p.add_subparsers(dest="cmd")
    t=sub.add_parser("translate"); t.add_argument("language",choices=["english","old_high","circular"]);t.add_argument("text");t.add_argument("--pairs")
    m=sub.add_parser("measure");m.add_argument("file")
    a=p.parse_args()
    if a.self_test:test()
    elif a.cmd=="translate":
        pairs=json.load(open(a.pairs,encoding="utf-8")) if a.pairs else {}
        print(json.dumps(bridge(a.text,a.language,pairs),ensure_ascii=False,indent=2))
    elif a.cmd=="measure":
        print(json.dumps(measure(json.load(open(a.file,encoding="utf-8"))),ensure_ascii=False,indent=2))
    else:p.print_help()
