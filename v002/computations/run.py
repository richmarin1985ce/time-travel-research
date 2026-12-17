"""v0.02 deterministic reference calculations. No laboratory measurements."""
from pathlib import Path
import csv, json, math, platform
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

C = 299792458.0
G = 6.67430e-11
G0 = 9.80665
ROOT = Path(__file__).resolve().parents[1]
I = np.eye(2, dtype=complex)
X = np.array([[0,1],[1,0]], complex)
Z = np.diag([1,-1]).astype(complex)
BELL = np.array([1,0,0,1], complex)/math.sqrt(2)
RHO = np.outer(BELL, BELL.conj())

def gravity_rate(h): return G0*h/C**2
def velocity_lag_ratio(beta):
    # Stable evaluation of sqrt(1-beta**2) - 1.
    if abs(beta) >= 1: raise ValueError("subluminal beta required")
    return -beta**2/(1+math.sqrt(1-beta**2))
def closed_loop(q, beta, D=1.0):
    if not 0 < beta < 1 or D <= 0: raise ValueError("positive D and 0<beta<1 required")
    scale = 2*math.pi*D/C
    return scale*(1/beta-q), scale*math.sqrt(1-beta**2)/beta
def compactness(E,R):
    if E < 0 or R <= 0: raise ValueError("positive radius and nonnegative energy required")
    return 2*G*E/(C**4*R)
def signal_reduced(rho):
    return np.trace(rho.reshape(2,2,2,2), axis1=1, axis2=3)
def projector(vec):
    vec=np.asarray(vec,complex)
    return np.outer(vec,vec.conj())
def detector(phi): return projector([1/math.sqrt(2), np.exp(1j*phi)/math.sqrt(2)])
def joint(phi, marker):
    return float(np.trace(RHO@np.kron(detector(phi), marker)).real)
def expectation(a,b): return float(np.trace(RHO@np.kron(a,b)).real)
def chsh():
    b0,b1=(Z+X)/math.sqrt(2),(Z-X)/math.sqrt(2)
    return expectation(Z,b0)+expectation(Z,b1)+expectation(X,b0)-expectation(X,b1)
def mismatch(n,ratio):
    return abs(n*ratio-round(n*ratio))*2*math.pi
def composite_mass_energy(e1,e2,theta):
    return 2*math.sqrt(e1*e2)*abs(math.sin(theta/2))
def write_csv(name, header, rows):
    with (ROOT/"computations"/name).open("w",newline="",encoding="utf-8") as f:
        w=csv.writer(f,lineterminator="\n")
        w.writerow(header); w.writerows(rows)

def run():
    plt.rcParams.update({"font.size":11,"axes.spines.top":False,"axes.spines.right":False,
                         "figure.facecolor":"white","axes.facecolor":"white"})
    results=[]
    def check(id, desc, observed, expected, atol):
        ok=bool(abs(observed-expected)<=atol)
        results.append(dict(id=id,description=desc,observed=float(observed),
                            expected=float(expected),absolute_tolerance=atol,passed=ok))
        if not ok: raise AssertionError(id)
    check("T01","exact SI c",C,299792458,0)
    check("T02","proper-time fraction beta=.6",1+velocity_lag_ratio(.6),.8,1e-14)
    check("T03","weak-field fractional rate 1 m",gravity_rate(1),1.09114e-16,1e-21)
    check("T04","prescribed closure q=1/beta",closed_loop(1.25,.8)[0],0,1e-21)
    check("T05","proper time positive at q=1.3",float(closed_loop(1.3,.8)[1]>0),1,0)
    check("T06","negative coordinate interval at q=1.3",float(closed_loop(1.3,.8)[0]<0),1,0)
    check("T07","flat q=0, beta=.8 proper-time ratio",closed_loop(0,.8)[1]/closed_loop(0,.8)[0],.6,1e-14)
    check("T08","Bell normalization",np.trace(RHO).real,1,1e-14)
    check("T09","Bell marginal I/2",np.max(np.abs(signal_reduced(RHO)-I/2)),0,1e-14)
    check("T10","CHSH ideal",chsh(),2*math.sqrt(2),1e-14)
    check("T11","rational phase return",mismatch(2,1.5),0,1e-14)
    check("T12","collinear null mass",composite_mass_energy(1,1,0),0,1e-14)
    check("T13","opposed null mass",composite_mass_energy(1,1,math.pi),2,1e-14)
    check("T14","illustrative 1 J / 0.1 m compactness",compactness(1,.1),1.65e-43,1e-45)
    check("T15","zero energy compactness",compactness(0,1),0,0)

    # Ordinary relativistic time differences; no observations.
    write_csv("relativity.csv",["provenance","height_m","duration_s","fractional_rate","upper_minus_lower_s"],
              [("calculated",h,t,gravity_rate(h),t*gravity_rate(h)) for h in [.001,.01,.33,1,10] for t in [3600,86400]])
    write_csv("source_scale.csv",["provenance","comparison_energy_J","assumed_radius_m","mass_equivalent_kg","compactness"],
              [("calculated comparison only",e,.1,e/C**2,compactness(e,.1)) for e in [0,1,100,10000,1e6]])
    qs=np.linspace(0,2,101); bs=np.linspace(.05,.99,100)
    grid=np.array([[closed_loop(q,b)[0]*1e9 for q in qs] for b in bs])
    write_csv("metric.csv",["provenance","q","beta","D_m","coordinate_elapsed_s","proper_elapsed_s"],
              [("prescribed metric",q,b,1,*closed_loop(q,b)) for b in bs[::5] for q in qs[::5]])
    fig,ax=plt.subplots(figsize=(8,5),layout="constrained")
    im=ax.pcolormesh(qs,bs,np.clip(grid,-30,100),cmap="RdBu_r",shading="auto",vmin=-30,vmax=30)
    qb=np.linspace(1/.99,2,100); ax.plot(qb,1/qb,color="black",lw=2,label="qβ = 1 (closure)")
    ax.set(xlabel="Prescribed q = H/D",ylabel="Local speed β",title="Stationary metric: modeled coordinate elapsed time")
    ax.legend(loc="lower right"); fig.colorbar(im,ax=ax,label="Δt (ns; clipped color scale), D=1 m")
    fig.savefig(ROOT/"figures"/"metric.png",dpi=135); plt.close(fig)

    phases=np.linspace(0,2*np.pi,129)
    marker_x=[projector([1/math.sqrt(2),s/math.sqrt(2)]) for s in [1,-1]]
    marker_z=[projector([1,0]),projector([0,1])]
    rows=[]
    max_err=0; no_signal=0; min_eigenvalue=1.0; norm_error=0
    for p in phases:
        xp,xm=[2*joint(p,m) for m in marker_x]
        zp,zm=[2*joint(p,m) for m in marker_z]
        mx=(xp+xm)/2; mz=(zp+zm)/2
        max_err=max(max_err,abs(xp-(1+np.cos(p))/2),abs(xm-(1-np.cos(p))/2))
        no_signal=max(no_signal,abs(mx-.5),abs(mz-.5))
        rows.append(("ideal density matrix",p,xp,xm,zp,zm,mx,mz))
    for overlap in np.linspace(0,1,51):
        reduced=np.array([[1,overlap],[overlap,1]],complex)/2
        min_eigenvalue=min(min_eigenvalue,np.linalg.eigvalsh(reduced)[0])
        norm_error=max(norm_error,abs(np.trace(reduced)-1))
    check("T16","conditional interference identity",max_err,0,1e-14)
    check("T17","marker choice-independent marginal",no_signal,0,1e-14)
    check("T18","density matrix positivity",float(min_eigenvalue>=-1e-14),1,0)
    check("T19","density matrix trace",norm_error,0,1e-14)
    write_csv("quantum.csv",["provenance","phase_rad","p_D_given_Xplus","p_D_given_Xminus",
                             "p_D_given_Z0","p_D_given_Z1","p_D_marginal_X","p_D_marginal_Z"],rows)
    overlaps=np.linspace(0,1,101)
    image=(1+overlaps[:,None]*np.cos(phases)[None,:])/2
    write_csv("quantum_image.csv",["provenance","marker_overlap","phase_rad","p_D"],
              [("analytic image",eta,p,(1+eta*math.cos(p))/2) for eta in overlaps[::5] for p in phases[::4]])
    fig,(a,b)=plt.subplots(1,2,figsize=(11,4.8),layout="constrained")
    a.plot(phases/np.pi,[r[2] for r in rows],label="Marker X+")
    a.plot(phases/np.pi,[r[3] for r in rows],label="Marker X−")
    a.plot(phases/np.pi,[r[6] for r in rows],"k--",label="Unconditional")
    a.set(xlabel="Signal phase / π",ylabel="P(D+)",title="Conditional vs unconditional",ylim=(-.03,1.03)); a.legend()
    im=b.imshow(image,origin="lower",aspect="auto",extent=[0,2,0,1],vmin=0,vmax=1,cmap="viridis")
    b.set(xlabel="Signal phase / π",ylabel="Marker overlap",title="Calculated detector probability image")
    fig.colorbar(im,ax=b,label="P(D+)")
    fig.suptitle("Ideal quantum model — not laboratory imaging")
    fig.savefig(ROOT/"figures"/"quantum.png",dpi=145); plt.close(fig)

    n=np.arange(1,501); errs=np.array([mismatch(int(k),math.sqrt(2)) for k in n])
    rational=np.array([mismatch(int(k),1.5) for k in n])
    write_csv("recurrence.csv",["provenance","first_coordinate_turns","rational_mismatch_rad","irrational_mismatch_rad"],
              [("torus model",int(i),r,e) for i,r,e in zip(n,rational,errs)])
    angles=np.linspace(0,math.pi,101); mass=np.array([composite_mass_energy(1,1,t) for t in angles])
    write_csv("mass.csv",["provenance","angle_rad","E1_normalized","E2_normalized","mc2_normalized"],
              [("standard kinematic relation",t,1,1,m) for t,m in zip(angles,mass)])
    fig,(a,b)=plt.subplots(1,2,figsize=(10,4.5),layout="constrained")
    a.semilogy(n,np.minimum.accumulate(errs),label="sqrt(2) winding",color="#2f6a85")
    a.text(.97,.94,"Rational 3/2: exact return\nat turn 2",ha="right",va="top",transform=a.transAxes)
    a.set(xlabel="Turns tested",ylabel="Smallest nonzero mismatch (rad)",title="Approximate recurrence")
    a.legend(loc="lower left"); b.plot(angles/np.pi,mass,color="#2f6a85")
    b.set(xlabel="Angle between momenta / π",ylabel="mc² / constituent energy",title="Two-null-momentum invariant mass")
    fig.suptitle("Mathematical benchmarks — no particle observations")
    fig.savefig(ROOT/"figures"/"recurrence_mass.png",dpi=135); plt.close(fig)

    record={"provenance":"deterministic analytic and numerical checks only","python":platform.python_version(),
            "numpy":np.__version__,"matplotlib":matplotlib.__version__,"checks":results,
            "passed":sum(r["passed"] for r in results),"total":len(results),
            "physical_measurement":False,"independent_certification":False}
    (ROOT/"computations"/"run_record.json").write_text(json.dumps(record,indent=2)+"\n")
    print(f"{record['passed']}/{record['total']} model checks passed. No physical experiment performed.")

if __name__=="__main__": run()
