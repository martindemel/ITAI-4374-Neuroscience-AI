# L04 — Simulating Spiking Neurons

Hands-on Python lab implementing and visualizing spiking neuron models (leaky integrate-and-fire family).

**What I did.** Numerically integrated the membrane potential, applied threshold + reset to produce spikes, and plotted the resulting voltage traces and spike trains under different inputs.

**What I learned.** Spikes emerge naturally from a simple ODE plus a threshold rule — no continuous activation function needed. Timing and rate both carry information, which is exactly the property that makes spiking models attractive for low-power neuromorphic hardware.

**File.** `L04_Demel_ITAI4374.ipynb`
