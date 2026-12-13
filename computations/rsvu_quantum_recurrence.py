"""Baseline physics checks for RSVU. No fitted parameters or physical topology inferred."""
import csv, math
from pathlib import Path
from scipy.constants import h, c, e, alpha, m_e, m_p, m_n, physical_constants
from sympy import symbols, summation, simplify
out=Path(__file__).resolve().parent
l,n=symbols('l n', integer=True, nonnegative=True)
assert simplify(summation(2*(2*l+1),(l,0,n-1))-2*n**2)==0
# Madelung order, count states between consecutive s subshell starts.
subshells=sorted([(n,l) for n in range(1,21) for l in range(n)],key=lambda x:(sum(x),x[0]))
rows=[]; z=0; p=0
for n,l in subshells:
    if l==0:
        if p>=1:
            assert z-start==2*(1+p//2)**2
            rows.append((p,z-start,z,' '.join(names)))
        if n==9: break
        p=n; start=z; names=[]
    z+=2*(2*l+1)
    names.append(f'{n}{"spdfghiklmnoqrtuvwxyz"[l]}')
assert [r[2] for r in rows[:7]]==[2,10,18,36,54,86,118]
with (out/'rsvu_quantum_periods.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['period','capacity','cumulative_end','idealized_subshell_order']);w.writerows(rows)
print('Period boundaries:',rows)
# Energy-equivalent frequencies; not necessarily emission lines or actual formation frequencies.
rest_e=m_e*c*c/e; rest_p=m_p*c*c/e; rest_n=m_n*c*c/e
benchmarks=[('H2 dissociation from v=0 approx',4.478),('H ionization approx',13.5984),('electron rest energy',rest_e),('electron-positron pair total threshold',2*rest_e),('deuteron binding approx',2.224566e6),('proton rest energy',rest_p),('neutron rest energy',rest_n),('proton-antiproton pair total threshold',2*rest_p)]
with (out/'rsvu_quantum_energy_scales.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['benchmark','energy_eV','equivalent_frequency_Hz','equivalent_vacuum_photon_wavelength_m']);
    for name,E in benchmarks:
        freq=E*e/h;w.writerow([name,E,freq,c/freq]);print(name, f'{E:.8g} eV', f'{freq:.8g} Hz')
print('Point Coulomb Zcrit:',1/alpha,'Z118 alpha:',118*alpha)
print('Z118 point-nucleus 1s binding eV:',rest_e*(1-math.sqrt(1-(118*alpha)**2)))
print('Equal-photon pair thresholds:')
for angle in [180,120,90,60,30,10]:
    E=rest_e/math.sin(math.radians(angle/2));print(angle,E,E*e/h)
