# A04 — Exploring Spiking Neurons with Wolfram

**Problem.** Build, visualize, and experiment with a leaky integrate-and-fire (LIF) spiking neuron in Wolfram Mathematica.

**Approach.**
- Solved the LIF differential equation with `NDSolve` and used `WhenEvent` for threshold detection + reset.
- Wrapped it in a reusable `simulateLIF` helper, then built an interactive `Manipulate` dashboard for threshold, time constant, and input current.
- Ran the firing-rate (f-I) curve, sine-wave rate-coding demo, and six experiments: threshold sweep, time-constant comparison, noisy input, 3 ms refractory period, two f-I curves at different τ, and frequency encoding.

**Result.**
- Rheobase ≈ 16 nA at the default settings.
- Smaller τ → faster firing; larger τ smooths the response.
- 3 ms refractory period caps the high-current firing rate near a biological saturation; without it, the basic LIF keeps speeding up.
- Spike density tracks a 5 Hz sine input — the neuron rate-codes the signal but loses fine sub-threshold detail.

**What I learned.** Sliders made the threshold/all-or-none nature of spiking obvious in a way that the equation alone did not. Refractory dynamics are the missing piece between "math LIF" and biological saturation.

**File.** `A04_Martin_Demel_ITAI4374.pdf` (built in Mathematica 14.3 on macOS)
