# Reality Matrix Lab — Full Target Architecture

Reality Matrix Lab is an **independent research project**. It is not the volleyball product and must not become a generic platform merely because the ideas can generalize.

Its purpose is to experimentally attack one thesis:

> Can cheap, messy, partially independent measurements be reconciled into better estimates of latent physical reality than conventional stream-by-stream processing, while preserving uncertainty, correlation, provenance, and falsifiability?

## Governing doctrine

1. Recover as many genuinely independent constraints as possible.
2. Make reality legible enough that being wrong becomes informative.
3. Prefer a fast decisive failure over a slow ambiguous success.
4. Reality is latent; “ground truth” is only the best evidence-constrained model at a specified time/condition/evidence version.
5. Measurements constrain semantics; semantics do not erase contradictory measurements.
6. Do not pre-decide which sensor or coordinate frame defines reality.
7. Preserve uncertainty, correlation, provenance, competing hypotheses, residuals, and null results.
8. Space is inferred with objects, not merely imposed on objects.
9. Privileged sensors may create better training truth, but deployed claims must survive removal of privileged sensors.
10. More measurements do not imply more information.
11. Abstention is preferable to fabricated precision.

## The epistemic split

The lab explicitly separates:

- **Observation:** immutable measurement/event exhaust.
- **Live lens:** current interpretation of incoming observations.
- **Current model of ground truth:** best defensible latent-state estimate at time `t`, condition `c`, evidence version `v`.
- **Residual:** disagreement between measurement/live lens and current model.

Belief revision must remain visible. New evidence updates the belief; it does not rewrite the historical measurement.

## Generative loop

**observe → hypothesize reality → predict measurements → compare residuals → reconcile → update reality belief**

The system should model how a proposed latent reality would have generated each sensor reading, then prefer the smallest defensible set of latent states consistent with the evidence.

## Core abstractions

### Observation

Fields should include at minimum:

- observation id
- modality
- source/device
- event/timestamp estimate
- measurement/estimate
- uncertainty model
- correlation group
- provenance
- calibration/evidence version

### DerivedConstraint

An observation can produce a new relational/physics/domain constraint without losing its ancestry.

Examples:

- GPS cluster → weak spatial hot-zone constraint
- audio onset pair → time-difference-of-arrival constraint
- photodiode waveform → illumination-phase constraint
- camera/gyro → camera-motion constraint
- ball blur → motion/readout constraint

Derived evidence can become an observation for another stage, but provenance remains traversable to the original measurement.

### Constraint

- hard or soft
- latent dimensions constrained
- applicability conditions
- uncertainty/confidence
- correlation dependencies
- failure/null model

### RealityState / RealityBelief

A versioned distribution over possible realities, potentially spanning:

- time
- space/reference frame
- identity
- object state
- motion
- interaction/contact
- illumination
- acoustics
- sensor condition
- domain state

Do not collapse to one state until evidence warrants it.

### Residual

Each sensor/model should expose how badly the current candidate reality predicts its observation. Residuals are not merely errors to suppress; they are gradient for model revision and diagnostics.

### Resolution

Resolution is a decision to surface/persist a state only when evidence supports it. Unresolved ambiguity stays explicit.

### ExperimentLedger

Append-only record of:

- hypotheses
- parameters
- observations
- belief updates
- residuals
- ablations
- negative results
- revisions

## Correlation model

False independence is a central failure mode. Measurements can share:

- GNSS multipath
- clock errors
- map provider assumptions
- network timing
- camera calibration
- environmental effects
- model/preprocessing lineage

The reconciler needs correlation groups/graphs so ten correlated measurements do not become ten independent votes.

Every claimed signal should be tested by destructive controls such as duplication, shuffling, time shifts, channel scrambling, group splitting/merging, and removal of the strongest modality.

## Sensor/constraint families

### Sensor/telemetry

- exposure/shutter
- ISO/gain
- white balance/RGB gains
- frame timing
- codec/compression metadata
- gyro/accelerometer
- rolling-shutter/readout timing
- EIS state
- GoPro GPMF when available

### Photometric/illumination

- brightness/chromaticity
- contrast
- illumination phase/flicker
- spectral-context teacher measurements

Ordinary RGB is not spectroscopy and cannot uniquely reconstruct the optical spectrum; spectral sensors are teacher/context instruments, not magic recovery of missing RGB information.

### Geometric/kinematic

- court/known object geometry
- trajectory
- velocity/acceleration
- rolling-shutter distortion
- camera pose/motion
- shadows/occlusion boundaries/reflections/net deformation

### Acoustic

- impact onset
- spectrum/time-frequency representation
- propagation delay
- reverberation
- source geometry

Audio can constrain event timing to a precision different from video and should be reconciled rather than treated as merely another classifier input.

### Body/interaction

- pose
- limb velocity
- proximity/contact geometry
- physical impulse

### Domain

- rules/legality
- roster/eligibility
- touch sequence
- temporal/domain state

Domain rules are structural constraints, not permission to erase contradictory sensor evidence.

## Spatial inference / signal hot zone

Location data is not primarily about identifying which parent, which court, or imposing a floor plan. It is another independent relational measurement axis.

Multiple phone/GPS/map/court/camera signals can constrain a **signal hot zone**: the best reproducible spatial belief supported by available evidence.

Indoor GPS may be systematically wrong in absolute coordinates while relative clustering remains useful. Correlation must therefore be modeled explicitly.

The coordinate frame itself remains a latent variable. Objects, frame, trajectories, and sensor transforms can refine each other. But frame flexibility carries cost/uncertainty: the solver must not warp space merely to rescue a bad object hypothesis.

## Measurement physics

The goal is not a prettier image. It is to ask what physical event most likely existed before sensors converted it into imperfect measurements.

Degradation can itself constrain reality:

- known rolling-shutter timing can constrain sub-frame motion/direction
- light flicker can constrain temporal phase
- motion blur can constrain displacement/shutter interaction
- audio propagation can constrain event time/location
- indirect shadows/reflections/net/limb impulses can constrain an otherwise tiny or occluded object

If information never reached any sensor or secondary physical effect, it is not recoverable. The correct output is ambiguity, not invented precision.

## ConditionVector and PhysicsEvidence

Two useful intermediate representations:

### ConditionVector

Describes the sensor/reality interface:

- blur/noise
- exposure
- illumination/flicker
- rolling shutter
- camera motion
- compression
- audio quality
- synchronization uncertainty

### PhysicsEvidence

Represents physically relevant candidates such as:

- compact moving-object candidate
- contact-time distribution
- trajectory discontinuity
- shadow correspondence
- physical impulse

Downstream systems should consume evidence + uncertainty rather than one fake-precise confidence scalar.

## Privileged teacher rig

Deployment can remain GoPro-only while training uses richer cheap sensors.

Candidate teacher stack:

1. Pi 5 + GoPro synchronization
2. Pi global-shutter camera for fast-motion truth
3. Pi Zero 2 + spatially separated/better audio
4. spectral/flicker sensor such as AS7341 for illumination truth
5. Pico/RP2040 + photodiode for high-rate flicker/timing waveform
6. optional extra sensors only after ablation evidence

Synchronization is load-bearing:

- shared audible impulse
- visible LED flash
- overlapping audio cross-correlation
- offset + drift estimation
- hardware triggers only if software synchronization proves insufficient

Each teacher channel must be classified:

- **transferable privilege:** richer supervision teaches GoPro-observable cues
- **nontransferable privilege:** teacher measures information absent from GoPro; useful for labels/evaluation but not runtime inference

Every new sensor must win a held-out ablation **after the teacher rig is removed**.

## Adaptation ladder

Do not assume runtime model adaptation is necessary. Test in this order:

1. robust/degradation-aware training
2. condition-aware confidence/calibration
3. condition-aware fusion
4. lightweight adapters
5. test-time parameter adaptation only if lower-complexity approaches fail

Restored/enhanced video is auxiliary evidence, never canonical truth.

## Falsification protocol

Every claimed signal needs:

- explicit hypothesis + null
- latent variable constrained
- measurement process
- correlation dependencies
- success metric
- kill threshold
- destructive control
- held-out evaluation
- postmortem if killed

Examples:

- shuffle phone locations; if performance does not change, spatial signal contribution was illusory
- time-shift audio; if no degradation, acoustic timing contribution was fake/redundant
- perturb geometry; if confidence is unchanged, geometry likely was not truly constraining the result
- duplicate biased measurements; if confidence collapses incorrectly, correlation handling failed

## Relationship to Volley

Reality Matrix Lab stays separate.

If a research result survives falsification and improves a GoPro-only held-out volleyball metric, it may later be exported through a **volleyball adapter/evidence contract**. Volley consumes the proven evidence; it does not absorb the research repo or make its product dependent on unproven experiments.
