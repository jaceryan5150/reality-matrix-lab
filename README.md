# Reality Matrix Lab

Reality Matrix Lab is an adversarial research scaffold for reconstructing latent physical state from messy, partially independent measurements.

The project is intentionally **not** a generic AI platform and is independent from Volley (a computer-vision volleyball object-tracking project of mine). Its first purpose is to test a narrow claim:

> Can a practical system recover useful latent-state constraints from noisy, cheap, partially independent signals better than a conventional stream-by-stream pipeline, while preserving uncertainty, correlation, provenance, and falsifiability?

## Governing idea

**Recover as many genuinely independent constraints on latent reality as possible, preserve uncertainty and correlation, then reconcile them into the smallest defensible set of physical states consistent with evidence.**

A measurement is not truth. A model is not reality. A current "ground truth" is only the best evidence-constrained model for a specified time, condition, and evidence version.

## First experiment: spatial signal hot zone

The first runnable experiment is synthetic on purpose. It asks whether weak spatial measurements can shrink a latent location hot zone without allowing duplicated/correlated measurements to manufacture certainty.

It includes:

- a known structural court prior,
- a biased cluster of correlated GPS-like observations,
- independent camera-geometry and acoustic constraints,
- a low-trust contradictory map-like observation,
- a correlation-aware reconciler,
- a deliberately naive independent-observation baseline,
- ablations and anti-confirmation controls,
- JSON experiment output (an append-only ledger is specified but not yet wired — see _Honest result_ below).

Run:

```bash
python -m pip install -e .
python -m reality_matrix.cli experiment spatial --out artifacts/spatial_hot_zone.json
python -m unittest discover -s tests -v
```

The output compares the prior, correlated-only evidence, independent constraints, full correlation-aware fusion, and a naive fusion that incorrectly counts correlated measurements as independent.

## Honest result (what the experiment actually shows)

The default single-seed demo (`--seed 7`) looks like a win for fusion: correlation-aware fusion lands at **0.40 m** error versus **0.87 m** for the naive baseline and **0.60 m** for the two clean independent sensors (camera + acoustic) alone.

That result does **not** generalize. Swept across seeds 0–99:

- correlation-aware fusion averages **0.40 m**; the independent camera + acoustic sensors **alone** average **0.29 m**.
- camera + acoustic alone is more accurate than the full fusion in **76 of 100 seeds**. Seed 7 is one of the 24 where fusion happens to win.
- fusion does still beat the naive "count correlated copies as independent" baseline in **100 of 100 seeds** — so the correlation-awareness earns its keep against the wrong way to fuse, just not against dropping the noisy GPS cluster entirely.

Read plainly: on this synthetic setup the biased GPS cluster adds more noise than signal, and the honest move is often to trust the two clean sensors rather than fuse everything. That is a negative result for the headline the single-seed demo implies, and it is kept on purpose (see _Non-goals_: "Hiding failed hypotheses or null results"). Reproduce it by running the experiment across seeds and comparing `independent_only` against `correlation_aware_all`.

See `docs/FAILURE_MODES.md` for known open issues in the current build (cross-call duplicate re-weighting; a determinant-only covariance check).

## Core architecture

- `Observation` — immutable measurement with uncertainty, provenance, and a correlation group.
- `Constraint` — hard or soft domain/physics restriction.
- `RealityBelief` — versioned distribution over candidate latent states.
- `Residual` — disagreement between a measurement and the current belief.
- `Reconciler` — updates belief without silently erasing contradictory evidence.
- `ExperimentLedger` — append-only empirical exhaust *(specified; not yet wired into the run path — output is currently overwritten)*.

The intended generative loop is:

**observe → hypothesize reality → predict measurements → compare residuals → reconcile → update reality belief**

## Non-goals

- Cleaning images until they look convincing.
- Treating restoration as canonical truth.
- Letting a universal embedding become authority.
- Counting correlated sensors as independent votes.
- Hiding failed hypotheses or null results.
- Claiming observability where the sensors do not contain enough information.

See `docs/` for the falsification doctrine and experiment protocol.
