# Hypothesis

## Primary falsifiable claim

A correlation-aware reconciliation system can combine weak, noisy, partially independent measurements to improve recovery of latent physical state while remaining better calibrated than a pipeline that treats every measurement as an independent vote.

## Null hypothesis

After controlling for shared error, additional low-cost signals do not materially improve latent-state recovery or uncertainty calibration over the strongest single deployable signal.

## What would count as failure

The research direction should be weakened or abandoned for a signal family if any of these repeatedly hold under held-out conditions:

1. Removing or shuffling the signal does not degrade downstream recovery.
2. Adding the signal improves apparent confidence without improving error.
3. Benefits disappear once shared/correlated error is modeled.
4. The system must silently override contradictory measurements to look correct.
5. A privileged teacher signal produces gains that do not survive removal of that signal at deployment.

A decisive negative result is valuable evidence.
