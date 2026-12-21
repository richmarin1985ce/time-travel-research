# Molecular PBR: multiscale material descriptions
Working research note — not peer reviewed.

## Abstract
We propose MPBR, a material-description extension linking optical appearance, geometry, composition and volumetric structure. It is a digital manufacturing specification, not a demonstrated matter-creation mechanism.

## Model
A voxel has volume V, density rho, species mass fractions w_i, phase, temperature, microstructure and optical parameters. Require rho >= 0, w_i >= 0 and sum(w_i)=1. Total mass is sum(rho V); species mass is sum(rho V w_i). Molecular identifiers and uncertainty are explicit. Specularity constrains optical response but cannot uniquely identify chemistry. Distinct interiors can have identical opaque surface appearance.

## Analytic example
A synthetic 100 cm³ food phantom of density 1 g/cm³ with mass fractions 0.8 water, 0.15 glucose and 0.05 cellulose has 100 g total mass and constituent masses 80, 15 and 5 g. These are illustrative inputs, not a nutritional recipe or measured fruit composition.

## Test plan
Construct two visually identical digital phantoms with different interiors. Compare surface-only reconstruction against composition-aware reconstruction using mass error, species error and volumetric overlap. Record resolution and uncertainty. Use conventional feedstock fabrication as the initial physical benchmark; no ingestion or biological reconstruction tests.

## References
- Guarnera et al., https://doi.org/10.1109/TVCG.2018.2886877
- Eigler and Schweizer (1990), https://doi.org/10.1038/344524a0
- Kouros et al. (2024 preprint), https://arxiv.org/abs/2404.12819
