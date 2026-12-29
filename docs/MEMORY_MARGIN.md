# Retained operator-memory robustness margins

29 December 2026. The new [signed seam history](https://github.com/Parveen117/Publications/blob/b881b5ceb8f60432a738e2e8864646cb80a89cb9/papers/signed-seam-history/THEOREM.md) distinguishes order from endpoint and winding. The [robust recognition gate](https://github.com/Parveen117/Publications/blob/b881b5ceb8f60432a738e2e8864646cb80a89cb9/papers/entropy-gates/THEOREM.md) turns a signed gap into an explicit bounded-error admission rule. This audit applies the **margin logic**, not a new physical model or a claim that the benchmark implements the SH free-group carrier, to the existing three-backend replication summary.

## Exact perturbation theorem

For scalar summary values x and y with independent adversarial perturbations bounded in absolute value by e, a strict comparison x>y survives if e<(x-y)/2; equality at the boundary can be forced by opposite errors in the unconstrained box. A one-sided fixed threshold has margin equal to its slack. For a finite vector of scalar summaries its range max-min can change by at most 2e, because each extremum changes by at most e. The minimum of all applicable slack radii is therefore a sufficient common open radius under the declared summary-coordinate model. These facts follow from the triangle inequality, without a stochastic model.

Apply these rules to the archived metrics and their original per-run and cross-run thresholds. Recompute reset signature spread from the three stored reset readouts to avoid independently perturbing the derived spread. Treat the other published summary metrics as scalar coordinates; this is not a model for measurement shots, probabilities of errors, operator uncertainty, backend independence or systematic calibration. Retain the original gates and their provenance; this neither replaces the release verifier nor certifies source authenticity.

## Results

| Backend | Full vs best reduced MAE gap | All per-run metric gates open radius |
|---|---:|---:|
| IBM Kingston | 0.118803 | 0.006403 |
| IBM Fez | 0.122790 | 0.023734 |
| IBM Marrakesh | 0.125376 | 0.014338 |

The best reduced model in all three is pair_m23. Across all backends the full versus best reduced comparison survives arbitrary summary changes below **0.059401** MAE units each. That is stronger than comparing only to the no-memory model. All original numeric metric threshold gates, including cross-run stability, survive a common summary-coordinate perturbation below **0.006403** (use the exact rational certificate for the strict bound; the rounded number is explanatory). The full versus projection-erased readout contrast survives perturbations below **0.481689** in each readout summary. Adversarial ties and a deliberately superior reduced model are negative controls.

These are deterministic retrospective sensitivity margins on existing observed summaries. They are not statistical confidence bounds, measured future hardware noise, new runs, a claim of quantum advantage, authorization, an information-theoretic lower bound, or independent proof of physical memory. No historical certificate or circuit was modified. Authenticated raw-shot uncertainty, calibration and prospective replication are separate next steps.

```sh
python -B tools/audit_memory_margin.py --self-test
python -B tools/audit_memory_margin.py
```

[Exact margin certificate](MEMORY_MARGIN_CERTIFICATE.json) · [Original replication summary](../evidence/replication/20260714T165820Z/replication_certificate.json).
