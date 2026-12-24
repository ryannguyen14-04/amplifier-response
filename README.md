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

---

Standalone reconstruction using sample inputs. [More projects by Ryan Nguyen](https://github.com/ryannguyen14-04)
