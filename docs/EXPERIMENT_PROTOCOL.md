# Experiment Protocol

## Required record for every experiment

- hypothesis and null hypothesis,
- latent variables under test,
- measurement processes,
- source correlation groups,
- hard and soft constraints,
- train/calibration/test boundary,
- success metric,
- kill threshold,
- anti-confirmation control,
- result,
- residuals/failures,
- next belief revision.

## Minimum evaluation dimensions

1. **Accuracy:** distance/error to known or teacher-derived latent state.
2. **Calibration:** does uncertainty expand when evidence is weak or contradictory?
3. **Marginal information gain:** does adding a signal improve recovery after existing signals are present?
4. **Correlation sensitivity:** does duplicating correlated evidence manufacture certainty?
5. **Ablation sensitivity:** does removing a genuinely useful signal hurt?
6. **Observability:** when two states cannot be distinguished by available measurements, does the system preserve ambiguity?

## First experiment acceptance

The correlation-aware reconciler should:

- produce a smaller hot zone with genuinely independent signals than with the prior alone,
- remain less overconfident than the naive baseline when biased correlated measurements are duplicated,
- improve or preserve truth error when independent constraints are added,
- expose the contradictory source in residual diagnostics rather than deleting it.
