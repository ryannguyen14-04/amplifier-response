# Amplifier frequency response

Model gain, phase shift and clipping across a single-pole amplifier’s frequency range.

**Python 3.10+ · Standard library** · Project milestone November 2026

## Run locally

From the repository directory, run

~~~sh
python analog.py
python -m unittest -v
~~~

## What to check

At 1 kHz, expect a gain near 16.99 dB and a phase of −45°. Reduce the input peak and compare clipping at 10 Hz. The sweep uses an ideal single-pole model.

## Data flow

```mermaid
flowchart LR
  A["Input frequency"] --> B["Single-pole model"] --> C["Gain and phase"]
```

## Validation

At 1 kHz the test confirms 16.99 dB and −45 degrees. The 10 Hz sample clips.

## Design decision

A linear response can exceed the modeled supply rail. A separate peak check flags this condition.

## Next step

Compare a measured sweep against the ideal response.

---

Standalone reconstruction using sample inputs. [Engineering portfolio](https://ryannguyen14-04.github.io/)
