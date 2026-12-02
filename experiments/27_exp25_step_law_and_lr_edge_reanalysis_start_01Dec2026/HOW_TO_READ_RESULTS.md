# How to read Experiment 27 results (added 12-01-2026 after mid-effort QA)

- **Second-fitter check wording:** `results.md` says independent second-fitter parity holds across "all 96 fitted quantities". Precisely: the second fitter re-fitted the 33 stored models (3 geo_full, 3 nl_full, 3 ea_int, 15 nl_fixed, 3 nl_nonedge, 3 nl_loso, 3 ea_loso); the 96 are reported summary scalars derived from them and from other fits (geo_interior, per-size geo, extrap_alpha002), which were not second-fitted. Max relative difference `8.10e-07` applies to the 33 models.
- Everything in this experiment is EXPLORATORY (post-hoc analysis of Experiment 25's committed outputs; no LLM, python on skampere1).
