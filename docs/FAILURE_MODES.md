# Failure Modes

- **Correlation laundering:** duplicated evidence receives independent weight.
- **Silent semantic overwrite:** interpretation replaces the original observation.
- **Frame lock-in:** early spatial calibration cannot be revised.
- **Posterior collapse:** one candidate is selected before evidence warrants it.
- **Outlier worship:** every contradiction causes the entire model to move.
- **Outlier deletion:** every contradiction is discarded as sensor failure.
- **Privilege dependence:** a training-only sensor becomes required in practice.
- **Metric substitution:** prettier imagery is mistaken for better latent-state recovery.
- **Downstream masking:** aggregate score hides a trust-critical subsystem failure.
- **Temporal drift blindness:** clock offset or drift is treated as fixed when it changes.
- **Provenance loss:** a derived belief can no longer be traced to measurements.

## Known open issues (observed in the current build)

Real, reproduced gaps in the current implementation — kept here rather than hidden.

- **Cross-call duplicate re-weighting.** Correlation grouping de-duplicates only *within* a single `reconciler.update()` call; it does not remember observations already fused into the prior. Re-submitting the same observations in a later `update()` re-applies their likelihood and shrinks the 95% hot zone (e.g. ~24.9 → ~5.3 m² on the seed-7 GPS group) with no new information. Feed each observation once per fusion run. This is the one case the `CorrelationAwareReconciler` docstring's guarantee does **not** cover.
- **Determinant-only covariance check.** `Observation.validate()` checks only `det(cov) > 0`, which is weaker than positive-definite: `[[-1, 0], [0, -1]]` (det = 1) passes, reaches the likelihood, and inverts the Gaussian so the posterior is pushed *away* from the observation. Needs a true positive-definite check (e.g. Cholesky).
- **"Append-only" output is aspirational.** `ExperimentLedger` (append-only) is specified but not wired into the CLI/experiment path; `write_result` currently overwrites the artifact via `Path.write_text`.
