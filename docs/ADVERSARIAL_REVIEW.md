# Adversarial Review

This file is not a victory log. It is the list of ways the thesis can fool itself.

## 1. False independence

Ten phones in the same building can share multipath, GNSS, clock, map, network, and environmental errors. Ten measurements may contain far less than ten measurements worth of information.

**Attack:** duplicate one biased observation many times. A correct system should not become arbitrarily certain.

## 2. Coordinate-frame arrogance

A solver can force observations into a convenient frame and then mistake low residuals inside that frame for truth.

**Attack:** perturb frame assumptions and allow object/event evidence to challenge the frame.

## 3. Historical corpus as authority

History is evidence about expected behavior, not permission to erase new behavior.

**Attack:** inject legal but unusual events. The system should flag surprise without rewriting the observation.

## 4. Restoration hallucination

Enhancement can create visually plausible detail that was never measured.

**Attack:** compare downstream performance using raw evidence, restored evidence, and both. Restored output remains auxiliary evidence only.

## 5. Teacher-sensor leakage

A privileged sensor can teach a model to rely on information absent from the production sensor.

**Attack:** evaluate only after physically removing the teacher channel.

## 6. Confidence theater

A posterior can become narrower without becoming more correct.

**Attack:** measure calibration and geometric error separately from confidence/hot-zone area.

## 7. Anti-confirmation controls

For every signal family, run at least one destructive control:

- shuffle location measurements,
- time-shift audio,
- perturb court geometry,
- scramble source identities,
- merge independent sources into one correlation group,
- split one correlated source into fake independent identities,
- remove the strongest modality.

If the claimed contribution survives destruction of the signal, the contribution was probably not real.
