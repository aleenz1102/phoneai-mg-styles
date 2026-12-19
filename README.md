# PhoneAI Lab — MG style samples

Our own 11.5-second PhoneAI Lab scenes (email → 3 piles, demo data) written for
five motion-design engines from [Vincentwei1021/mg-styles-15](https://github.com/Vincentwei1021/mg-styles-15)
(MIT licence — see LICENSE): Isometric 2.5D, Cyberpunk HUD (Three.js), Collage
cut-out, Liquid goo, Aurora glassmorphism (WebGL shader + frosted DOM).

Rendering uses the upstream deterministic harness (`harness/render.mjs`,
puppeteer-core + headless Chrome screenshots per frame, ffmpeg mux) on
GitHub Actions runners, where WebGL/Three.js works via SwiftShader.
Voice: Kokoro `am_liam` (`assets/voice12.wav`) mixed over a synth pad by
`scripts/make_audio.py`.

Dispatch the workflow with mode=stills for a fast look, mode=full for MP4s.
