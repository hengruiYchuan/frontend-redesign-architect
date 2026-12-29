# Tactile Motion Engine & Optical Physics Craft (v3 · Rendering & Micro-Interaction Engineering)

This module encodes **9.5–10/10 optical rendering craft, analytical spring physics, and anti-cheapness micro-interaction engineering** so selected signature spots feel like gallery-grade physical objects rather than 3/10 "programmer art".

> **Medium-Serves-Project Rule (严禁为了 3D 而 3D)**: High-precision **2D physical materials** (layered frosted glass, stitched leather, creased paper), **precision state-machine micro-interactions**, **discrete particle/optical typography**, **data art**, and **appropriate WebGL/3D** hold equal creative status. Never force crude generic 3D primitives where 2D tactile craft or optical typography serves the project better.
> For the beginner-facing **5–10 pick 2–3 visual menu**, **multi-round self-negation**, **per-scene visual sign-off**, and **0–10 score-driven jump protocol**, follow `references/director-craft-loop.md`.

---

## 1. The 90/10 Allocation Law & Single-Piece Focus

- **90% Quiet Base + 2–3 Signature Focal Points**: Keep 90% of the site calm, legible, and fast (`0ms–160ms`). Concentrate high-craft material/motion/shader engineering strictly on the **2–3 user-selected signature moments**.
- **NEVER cram 5–6 complex effects into one monolithic pass**: Isolate each signature artifact into its own dedicated craft pass so 100% of engineering depth goes into lighting, optical falloff, and physics.

---

## 2. Mandatory 4-Layer Optical Rendering Pipeline (Eliminating 3/10 Programmer Art)

Naive `createRadialGradient()`, flat `arc()` dots, and per-frame `ctx.shadowBlur` always look plastic. Every signature visual MUST be engineered across **4 distinct layers**:

### Layer 1 — Material & Coherent Noise (Linear Space)
- Replace uniform fills and raw white noise with **Simplex / Value Noise + 4–5 octave FBM + Domain Warping** (or clamped **Cellular/Worley Noise** `[0.75, 1.0]` for leather pebble plates; `abs(signedNoise)` ridged turbulence for paper creases).
- Keep flow maps and masks in linear space (do not gamma-crush `0.5` neutral vectors via sRGB).

### Layer 2 — Optical & Directional Lighting (Asymmetry Creates Depth)
- **Asymmetric Relativistic / Directional Illumination**: Avoid dead symmetric halos. For accretion/energy visuals, apply **Keplerian differential shear** ($v \propto r^{-1/2}$) + **Doppler beaming** ($D = \frac{1}{1 - \beta \cos\theta}$, $I_{\text{obs}} = I_{\text{emit}} \cdot D^3$, clamped) so approaching energy burns bright/cool and receding energy dims warm.
- **Fresnel Rim & Specular Lip**: Add view-dependent edge sheen (`pow(1.0 - abs(dot(V, N)), fresnelPower)`) + Blinn-Phong specular (`pow(dot(N, H), 28.0)`) on glass/metallic edges.
- **Layered Natural Shadows (Never Pure Black)**: Stack 5–6 elevation shadows doubling offset/blur (`1, 2, 4, 8, 16px`, vertical ≈ `2×` horizontal) tinted to the background hue; never animate `box-shadow` directly (animate `opacity` on a pre-rendered `::after` pseudo-element).
- **Canvas2D Glow Rule**: **NEVER call `ctx.shadowBlur` inside `requestAnimationFrame`**. Pre-bake radial exponential/cubic-pulse glow sprites once onto an `OffscreenCanvas` / `ImageBitmap` and stamp via `drawImage()`.

### Layer 3 — Real Physics & Fluid Motion
- **Particles & Trails**: Use **divergence-free 2D Curl Noise** advection + **velocity-stretched motion streaks** (`moveTo(prev) → lineTo(curr)`) instead of uniform rigid dots.
- **Analytical Damped Springs (Apple / Motion Standard)**:
  - Convert SwiftUI/Apple `response` to `stiffness = (2 * Math.PI / response) ** 2` (`mass = 1`).
  - **Everyday taps/toggles/menus**: `dampingRatio = 1.0` (`bounce = 0`, `response = 0.3–0.4s`) — *bounce must be earned by momentum*.
  - **Drag / flick releases**: `dampingRatio = 0.8` (`bounce ≈ 0.15–0.2`) inheriting pointer release velocity via Apple projection `project(v, 0.998) = (v / 1000) * 0.998 / (1 - 0.998)`. In `motion`, use `visualDuration` (NOT `duration`) to preserve initial velocity.
  - **Boundary Rubber-Banding**: `b = (1 - 1 / ((x * 0.55 / d) + 1)) * d`.

### Layer 4 — Post-Processing & Anti-Banding
- **Kill 8-bit Gradient Banding**: Always add **Interleaved Gradient Noise (IGN)** dithering at exact `±0.5 / 255.0` amplitude (`fract(52.9829189 * fract(dot(gl_FragCoord.xy, vec2(0.06711056, 0.00583715))))`) + ACES Filmic tone mapping in WebGL2 shaders, rendered at exact physical pixel scale (`dpr = Math.min(devicePixelRatio, 2)`).
- **Bloom & Frosted Depth**: Use **Dual Kawase Blur** (downsample/upsample pyramid) or multi-pass additive HDR glow for bloom; for Apple Liquid Glass / partitioned frosted folders, capture backdrop into an FBO, refract via Snell's law + alternating RGB chromatic dispersion, blur, and top with Fresnel lip + fine frost grain.

---

## 3. WebGL2 / OGL vs. Canvas2D Hard Thresholds

| Trigger Condition | Required Renderer | Guardrail |
| :--- | :--- | :--- |
| `< 5,000` particles, 2D typography/pixel sampling, layered physical paper/leather/glass UI, simple card stacks | **CSS/SVG + Canvas2D** (`dpr <= 2`, `willReadFrequently: true` on readback offscreen canvas) | Zero per-frame `shadowBlur`; pre-bake glow sprites; pause `rAF` when offscreen |
| `> 5,000` particles, **gravitational lensing**, **frosted glass refraction/dispersion**, **curved paper/3D peel**, **FBM fluid/mesh shaders** | **WebGL2 (`#version 300 es`)** or **OGL (`~15 KB`)** / **Paper Shaders** | Share a single WebGL context when rendering multiple cards (browsers cap at ~16 contexts); cap `dpr <= 2`; provide graceful 2D/static fallback & `prefers-reduced-motion` |

---

## 4. Anti-Cheapness Micro-Interaction Laws (Emil Kowalski / Jakub Krehel Standard)

1. **4-State Interruptible Contract**: Every core control implements `Trigger (<16ms)` → `Physical Transition` → `Settle/Confirm` → `Mid-Flight Interrupt & Smooth Reversal` (use CSS `transition` or spring JS state, NEVER `@keyframes` for reversible states).
2. **No `scale(0)` & No `ease-in` Enters**: Start popovers/menus at `scale(0.93–0.97)` anchored to trigger `transform-origin`; use custom `ease-out` (`cubic-bezier(0.23, 1, 0.32, 1)` or `cubic-bezier(0.32, 0.72, 0, 1)`); keep standard UI `<= 200ms` (max `< 300ms` for large sheets); make exits ~20% faster with `2–4px` blur crossfade.
3. **Zero Animation on High-Frequency / Keyboard Actions**: Command palettes, arrow-key navigation, and chained adjacent tooltips (`data-instant`) use `0ms` enter duration.
4. **Tactile Press & Optional Zero-Asset Web Audio**: Apply `:active { transform: scale(0.97) }`; optionally synthesize `40ms` highpass noise clicks or sine ticks via lazy `AudioContext` (ramps floor at `0.0001`, never `0`, opt-in toggle, muted under `prefers-reduced-motion`).
5. **Avoid "AI Slop" UI Kits**: Prefer unstyled/token-inheriting `motion`, `Motion Primitives`, `Cult UI`, `OGL`, or `Paper Shaders` over heavy dark-spotlight template kits like Aceternity UI.

---

## 5. Workflow Handoff

Execute spot selection, multi-round self-negation, per-scene/mid-motion frame sign-off (`0% / 25% / 50% / 75% / 100%`), and `0–10` score-driven iteration strictly per **`references/director-craft-loop.md`**.
