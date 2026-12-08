# The Steadfast notes for the three.js skills
Vendored from cloudai-x/threejs-skills (MIT, (c) 2026 CloudAI-X): threejs-fundamentals, -materials, -textures,
-postprocessing, -animation. Headless renders here have no GPU: use `WebGLRenderer` (never WebGPU), load three.js
from node_modules (no CDN), expose a pure `renderAt(t)` and capture frames with Playwright, or render through
HyperFrames. Cut-out layers: `MeshBasicMaterial({map, alphaTest: 0.5})` (materials skill, the alphaTest section).
