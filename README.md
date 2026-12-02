<a name="readme-top"></a>

<h1 align="center">🎨 Awesome Code Visual</h1>

<p align="center">
    A curated map of code ↔ visual systems: rendering, visual-to-code generation, visual planning, code maps, render-and-refine loops, and the products around them.
</p>

<p align="center">
   ⭐ GitHub repository references include live star badges; license terms may differ across code, weights and assets.
</p>

<p align="center">
   <a href="https://github.com/sindresorhus/awesome"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
   <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
   <a href="https://github.com/smileformylove/awesome_code_visual"><img src="https://img.shields.io/github/last-commit/smileformylove/awesome_code_visual" alt="Last Commit"></a>
   <a href="docs/VALIDATION.md"><img src="https://img.shields.io/badge/links-630%20checked-blue.svg" alt="Links checked"></a>
</p>

---

### 🧭 Start Here

| If you want to… | Jump to |
|---|---|
| Turn a screenshot or mockup into frontend code | [🖼️ Visual → Code Research](#-visual--code-research) · [💿 Products](#-products) |
| Turn a single image into a 3D asset or scene | [🧊 Single Image → 3D Assets and Scenes](#-single-image--3d-assets-and-scenes) |
| Plan a UI generation or architecture workflow | [🧩 Visual Planning](#-visual-planning-editing-and-feedback) · [🗺️ Codebase Maps](#-codebase-maps-and-architecture-visualization) |
| Render code as diagrams, charts, animation or 3D | [🎨 Code → Visual Rendering](#-code--visual-rendering) · [🧬 Graphics Synthesis](#-graphics-svg-and-diagram-program-synthesis) |
| Turn charts, SVG or widgets into executable code | [🖼️ Visual → Code Research](#-visual--code-research) · [📏 Benchmarks](#-benchmarks-datasets-and-evaluation) |
| Build a render-and-refine coding loop | [🧩 Visual Planning](#-visual-planning-editing-and-feedback) · [📏 Benchmarks](#-benchmarks-datasets-and-evaluation) |
| Compare open-source and hosted tools | [💿 Products](#-products) |
| Get oriented in the research | [📚 Surveys and Articles](#-articles-surveys-and-cross-lists) · [📏 Benchmarks](#-benchmarks-datasets-and-evaluation) |

<details>
  <summary>📋 <b>How this list is curated</b></summary>

  - GitHub repository references include live star badges. Open-source Products are ordered by current GitHub star count; ordering is not a quality ranking or endorsement.
  - Projects with fewer than 100 stars are placed in a collapsed <b>Emerging projects</b> section. The Products block is a curated shortlist; topical sections contain additional tools and references.
  - <b>Bold</b> marks open-source resources with a public repository.
  - Descriptions are factual and concise; primary paper, repository, documentation or first-party product sources are preferred.
  - Visual fidelity, rendering success, interaction correctness and code quality are separate outcomes.
  - Archived projects are moved to <a href="#archival">Archival</a> with a neutral status label.
  - Links were checked with <code>python scripts/check_links.py README.md</code> on 2026-11-30; see the <a href="docs/VALIDATION.md">validation report</a>.

</details>

<details open>
  <summary>📰 <b>In the News</b></summary>

- 📰 [Google Stitch: a new way to design UIs](https://developers.googleblog.com/stitch-a-new-way-to-design-uis/)
- 📰 [OpenAI and Figma: design and code round trips](https://openai.com/zh-Hans-CN/index/figma-partnership/)
- 📰 [Hugging Face WebSight dataset and Sightseer](https://huggingface.co/blog/websight)
- 📰 [GitHub Copilot MCP and browser screenshots](https://docs.github.com/en/copilot/concepts/customizations/mcp)

</details>

---

<details open>
  <summary>🗂️ <b>Table of Contents</b></summary>
  <ul>
    <li><a href="#-products">💿 Products</a></li>
    <ul>
      <li><a href="#open-source">Open-Source</a></li>
      <li><a href="#closed-source--hosted">Closed-Source / Hosted</a></li>
      <li><a href="#archival">Archival</a></li>
    </ul>
    <li><a href="#-code--visual-rendering">🎨 Code → Visual Rendering</a></li>
    <li><a href="#-visual--code-research">🖼️ Visual → Code Research</a></li>
    <li><a href="#-single-image--3d-assets-and-scenes">🧊 Single Image → 3D Assets and Scenes</a></li>
    <li><a href="#-visual-planning-editing-and-feedback">🧩 Visual Planning, Editing and Feedback</a></li>
    <li><a href="#-graphics-svg-and-diagram-program-synthesis">🧬 Graphics, SVG and Diagram Synthesis</a></li>
    <li><a href="#-codebase-maps-and-architecture-visualization">🗺️ Codebase Maps and Architecture Visualization</a></li>
    <li><a href="#-open-source-tools-and-agent-skills">🧰 Open-Source Tools and Agent Skills</a></li>
    <li><a href="#-benchmarks-datasets-and-evaluation">📏 Benchmarks, Datasets and Evaluation</a></li>
    <li><a href="#-articles-surveys-and-cross-lists">📰 Articles, Surveys and Cross-lists</a></li>
  </ul>
</details>

<div align="left">

**If you find this page helpful, please give it a ⭐ — starring also keeps updates in your GitHub feed.**

_Contributions welcome! See the [contributing guide](CONTRIBUTING.md) for entry formats and validation commands._

</div>

---

## 💿 Products

### Open-Source

_Ordered by current GitHub stars. Star badges are live and change over time; this is a popularity signal, not a quality ranking or endorsement._

1. **[Excalidraw](https://github.com/excalidraw/excalidraw)**
     ![Star](https://img.shields.io/github/stars/excalidraw/excalidraw.svg?style=social&label=Star)
     [[code](https://github.com/excalidraw/excalidraw)] [[docs](https://docs.excalidraw.com/)]
     _Hand-drawn collaborative canvas with serializable scenes for diagrams and visual planning._

2. **[shadcn/ui](https://ui.shadcn.com/)**
     ![Star](https://img.shields.io/github/stars/shadcn-ui/ui.svg?style=social&label=Star)
     [[code](https://github.com/shadcn-ui/ui)] [[docs](https://ui.shadcn.com/docs)]
     _Copyable React/Tailwind components frequently used as targets for visual UI generators._

3. **[three.js](https://threejs.org/)**
     ![Star](https://img.shields.io/github/stars/mrdoob/three.js.svg?style=social&label=Star)
     [[code](https://github.com/mrdoob/three.js)] [[docs](https://threejs.org/docs/)]
     _JavaScript 3D engine for programmatic scenes and browser rendering._

4. **[D3.js](https://github.com/d3/d3)**
     ![Star](https://img.shields.io/github/stars/d3/d3.svg?style=social&label=Star)
     [[code](https://github.com/d3/d3)] [[docs](https://d3js.org/)]
     _Composable toolkit for data-driven HTML, SVG and Canvas visualizations._

5. **[archify](https://github.com/tt-a1i/archify)**
     ![Star](https://img.shields.io/github/stars/tt-a1i/archify.svg?style=social&label=Star)
     [[code](https://github.com/tt-a1i/archify)]
     _Agent skill that turns a codebase, system description or plan into interactive architecture and workflow diagrams._

6. **[Mermaid](https://mermaid.js.org/)**
     ![Star](https://img.shields.io/github/stars/mermaid-js/mermaid.svg?style=social&label=Star)
     [[code](https://github.com/mermaid-js/mermaid)] [[docs](https://mermaid.js.org/intro/)]
     _Text-based diagram language for flowcharts, sequence diagrams, state diagrams and architecture views._

7. **[screenshot-to-code](https://github.com/abi/screenshot-to-code)**
     ![Star](https://img.shields.io/github/stars/abi/screenshot-to-code.svg?style=social&label=Star)
     [[code](https://github.com/abi/screenshot-to-code)]
     _Converts screenshots, mockups, Figma designs and recordings into frontend code with browser preview._

8. **[Remotion](https://www.remotion.dev/)**
     ![Star](https://img.shields.io/github/stars/remotion-dev/remotion.svg?style=social&label=Star)
     [[code](https://github.com/remotion-dev/remotion)] [[docs](https://www.remotion.dev/docs)]
     _React-based video framework that renders compositions from code and data._

9. **[diagram-design](https://github.com/cathrynlavery/diagram-design)**
     ![Star](https://img.shields.io/github/stars/cathrynlavery/diagram-design.svg?style=social&label=Star)
     [[code](https://github.com/cathrynlavery/diagram-design)] [[docs](https://diagramdesign.dev/)]
     _Agent skill for editorial, self-contained HTML/SVG diagrams across architecture, flows and data views._

10. **[Apache ECharts](https://echarts.apache.org/)**
     ![Star](https://img.shields.io/github/stars/apache/echarts.svg?style=social&label=Star)
     [[code](https://github.com/apache/echarts)] [[docs](https://echarts.apache.org/en/index.html)]
     _Declarative browser charting library with interactive SVG and Canvas rendering._

11. **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)**
     ![Star](https://img.shields.io/github/stars/ChromeDevTools/chrome-devtools-mcp.svg?style=social&label=Star)
     [[code](https://github.com/ChromeDevTools/chrome-devtools-mcp)]
     _Live Chrome screenshots, console/network/performance evidence and debugging actions for coding agents._

12. **[tldraw](https://tldraw.dev/)**
      ![Star](https://img.shields.io/github/stars/tldraw/tldraw.svg?style=social&label=Star)
      [[code](https://github.com/tldraw/tldraw)] [[docs](https://tldraw.dev/docs)]
      _Infinite-canvas SDK for collaborative, programmable whiteboards and diagram editors._

13. **[PixiJS](https://pixijs.com/)**
      ![Star](https://img.shields.io/github/stars/pixijs/pixijs.svg?style=social&label=Star)
      [[code](https://github.com/pixijs/pixijs)] [[docs](https://pixijs.com/8.x/guides)]
      _High-performance 2D rendering engine for interactive graphics._

14. **[Manim Community](https://www.manim.community/)**
      ![Star](https://img.shields.io/github/stars/ManimCommunity/manim.svg?style=social&label=Star)
      [[code](https://github.com/ManimCommunity/manim)] [[docs](https://docs.manim.community/)]
      _Python engine for programmatic mathematical animations and explanatory scenes._

15. **[Playwright MCP](https://github.com/microsoft/playwright-mcp)**
      ![Star](https://img.shields.io/github/stars/microsoft/playwright-mcp.svg?style=social&label=Star)
      [[code](https://github.com/microsoft/playwright-mcp)]
      _Browser interaction, accessibility snapshots and screenshots for coding-agent render loops._

16. **[React Flow](https://reactflow.dev/)**
      ![Star](https://img.shields.io/github/stars/xyflow/xyflow.svg?style=social&label=Star)
      [[code](https://github.com/xyflow/xyflow)] [[docs](https://reactflow.dev/learn)]
      _React component library for node-based editors, workflow builders and interactive diagrams._

17. **[CopilotKit](https://github.com/CopilotKit/CopilotKit)**
      ![Star](https://img.shields.io/github/stars/CopilotKit/CopilotKit.svg?style=social&label=Star)
      [[code](https://github.com/CopilotKit/CopilotKit)]
      _React framework for agentic and generative UI, including components that render model-produced UI states._

18. **[Onlook](https://github.com/onlook-dev/onlook)**
      ![Star](https://img.shields.io/github/stars/onlook-dev/onlook.svg?style=social&label=Star)
      [[code](https://github.com/onlook-dev/onlook)]
      _Visual React/Tailwind editor that writes rendered DOM edits back to source code._

19. **[D2](https://d2lang.com/)**
      ![Star](https://img.shields.io/github/stars/terrastruct/d2.svg?style=social&label=Star)
      [[code](https://github.com/terrastruct/d2)] [[docs](https://d2lang.com/tour/intro/)]
      _Diagram scripting language with layout engines, themes, animation and SVG/PNG output._

20. **[p5.js](https://p5js.org/)**
      ![Star](https://img.shields.io/github/stars/processing/p5.js.svg?style=social&label=Star)
      [[code](https://github.com/processing/p5.js)] [[docs](https://p5js.org/reference/)]
      _JavaScript creative-coding library for interactive graphics, animation and audiovisual sketches._

21. **[Node-RED](https://nodered.org/)**
      ![Star](https://img.shields.io/github/stars/node-red/node-red.svg?style=social&label=Star)
      [[code](https://github.com/node-red/node-red)] [[docs](https://nodered.org/docs/)]
      _Flow-based programming tool for wiring events, APIs and devices through a browser editor._

22. **[Rough.js](https://github.com/rough-stuff/rough)**
      ![Star](https://img.shields.io/github/stars/rough-stuff/rough.svg?style=social&label=Star)
      [[code](https://github.com/rough-stuff/rough)]
      _SVG and Canvas primitives rendered with a hand-drawn aesthetic._

23. **[Motion Canvas](https://motioncanvas.io/)**
      ![Star](https://img.shields.io/github/stars/motion-canvas/motion-canvas.svg?style=social&label=Star)
      [[code](https://github.com/motion-canvas/motion-canvas)] [[docs](https://motioncanvas.io/docs/)]
      _TypeScript library and editor for code-driven 2D animation with live preview._

24. **[Plotly.js](https://github.com/plotly/plotly.js)**
      ![Star](https://img.shields.io/github/stars/plotly/plotly.js.svg?style=social&label=Star)
      [[code](https://github.com/plotly/plotly.js)] [[docs](https://plotly.com/javascript/)]
      _Declarative JavaScript charting library with statistical, 3D, map and WebGL renderers._

25. **[deck.gl](https://github.com/visgl/deck.gl)**
      ![Star](https://img.shields.io/github/stars/visgl/deck.gl.svg?style=social&label=Star)
      [[code](https://github.com/visgl/deck.gl)] [[docs](https://deck.gl/)]
      _GPU-accelerated WebGL/WebGPU layers for large-scale data and geospatial visualization._

26. **[TRELLIS](https://github.com/microsoft/TRELLIS)**
      ![Star](https://img.shields.io/github/stars/microsoft/TRELLIS.svg?style=social&label=Star)
      [[code](https://github.com/microsoft/TRELLIS)]
      _Image-conditioned 3D generation with structured latents and mesh decoders._

27. **[Blockly](https://developers.google.com/blockly)**
      ![Star](https://img.shields.io/github/stars/google/blockly.svg?style=social&label=Star)
      [[code](https://github.com/google/blockly)] [[docs](https://developers.google.com/blockly)]
      _Toolkit for building block-based programming editors that generate source code._

28. **[PlantUML](https://plantuml.com/)**
      ![Star](https://img.shields.io/github/stars/plantuml/plantuml.svg?style=social&label=Star)
      [[code](https://github.com/plantuml/plantuml)] [[docs](https://plantuml.com/guide)]
      _Text-based UML and diagram language with command-line and server renderers._

29. **[TRELLIS.2](https://github.com/microsoft/TRELLIS.2)**
      ![Star](https://img.shields.io/github/stars/microsoft/TRELLIS.2.svg?style=social&label=Star)
      [[code](https://github.com/microsoft/TRELLIS.2)]
      _Single-image 3D asset generation with structured geometry and PBR materials._

30. **[Gource](https://github.com/acaudwell/gource)**
      ![Star](https://img.shields.io/github/stars/acaudwell/gource.svg?style=social&label=Star)
      [[code](https://github.com/acaudwell/gource)]
      _Version-control history visualizer that renders repository activity as an animated tree._

31. **[AntV G2](https://github.com/antvis/G2)**
      ![Star](https://img.shields.io/github/stars/antvis/G2.svg?style=social&label=Star)
      [[code](https://github.com/antvis/G2)] [[docs](https://g2.antv.antgroup.com/)]
      _Declarative grammar-based visualization library for interactive charts._

32. **[AntV G6](https://github.com/antvis/G6)**
      ![Star](https://img.shields.io/github/stars/antvis/G6.svg?style=social&label=Star)
      [[code](https://github.com/antvis/G6)] [[docs](https://g6.antv.antgroup.com/)]
      _Graph visualization engine with interactive layouts, analysis and editing._

33. **[Vega](https://vega.github.io/vega/)**
      ![Star](https://img.shields.io/github/stars/vega/vega.svg?style=social&label=Star)
      [[code](https://github.com/vega/vega)] [[docs](https://vega.github.io/vega/)]
      _Declarative JSON grammar that compiles data and interaction specifications into visual scenes._

34. **[SVG.js](https://svgjs.dev/)**
      ![Star](https://img.shields.io/github/stars/svgdotjs/svg.js.svg?style=social&label=Star)
      [[code](https://github.com/svgdotjs/svg.js)]
      _JavaScript library for manipulating and animating SVG._

35. **[Cytoscape.js](https://github.com/cytoscape/cytoscape.js)**
      ![Star](https://img.shields.io/github/stars/cytoscape/cytoscape.js.svg?style=social&label=Star)
      [[code](https://github.com/cytoscape/cytoscape.js)] [[docs](https://js.cytoscape.org/)]
      _Graph theory and network visualization library with interactive analysis APIs._

36. **[drawio-skill](https://github.com/agents365-ai/drawio-skill)**
      ![Star](https://img.shields.io/github/stars/agents365-ai/drawio-skill.svg?style=social&label=Star)
      [[code](https://github.com/agents365-ai/drawio-skill)]
      _Agent skill that turns code, infrastructure and API specifications into maintainable editable draw.io diagrams._

37. **[React Grab](https://github.com/aidenybai/react-grab)**
      ![Star](https://img.shields.io/github/stars/aidenybai/react-grab.svg?style=social&label=Star)
      [[code](https://github.com/aidenybai/react-grab)]
      _Selects a visible React element and returns source-location context to a coding agent._

38. **[PaperBanana](https://github.com/dwzhu-pku/PaperBanana)**
      ![Star](https://img.shields.io/github/stars/dwzhu-pku/PaperBanana.svg?style=social&label=Star)
      [[code](https://github.com/dwzhu-pku/PaperBanana)] [[paper](https://arxiv.org/abs/2601.23265)]
      _Agentic framework for publication-ready methodology diagrams and statistical plots with iterative visual refinement._

39. **[TripoSR](https://github.com/VAST-AI-Research/TripoSR)**
      ![Star](https://img.shields.io/github/stars/VAST-AI-Research/TripoSR.svg?style=social&label=Star)
      [[code](https://github.com/VAST-AI-Research/TripoSR)]
      _Fast feed-forward 3D object reconstruction from one image, with optional texture baking._

40. **[AntV Infographic](https://github.com/antvis/Infographic)**
      ![Star](https://img.shields.io/github/stars/antvis/Infographic.svg?style=social&label=Star)
      [[code](https://github.com/antvis/Infographic)] [[docs](https://infographic.antv.vision/)]
      _Declarative infographic framework with templates, an editor, agent skill and high-quality SVG output._

41. **[floorplan](https://github.com/haydenschmitty/floorplan)**
      ![Star](https://img.shields.io/github/stars/haydenschmitty/floorplan.svg?style=social&label=Star)
      [[code](https://github.com/haydenschmitty/floorplan)]
      _Claude/Codex skill that maps codebases, endpoints and screens into interactive diagrams with health checks._

42. **[stagewise](https://github.com/stagewise-io/stagewise)**
      ![Star](https://img.shields.io/github/stars/stagewise-io/stagewise.svg?style=social&label=Star)
      [[code](https://github.com/stagewise-io/stagewise)]
      _Browser-connected coding environment combining page inspection, debugging and source edits._

43. **[CodeFlow](https://github.com/braedonsaunders/codeflow)**
      ![Star](https://img.shields.io/github/stars/braedonsaunders/codeflow.svg?style=social&label=Star)
      [[code](https://github.com/braedonsaunders/codeflow)]
      _Interactive architecture map with dependency graphs, blast radius, ownership and security scans._

44. **[Wonder3D](https://github.com/xxlong0/Wonder3D)**
      ![Star](https://img.shields.io/github/stars/xxlong0/Wonder3D.svg?style=social&label=Star)
      [[code](https://github.com/xxlong0/Wonder3D)]
      _Single-image 3D reconstruction using cross-domain diffusion and normal fusion._

45. **[InstantMesh](https://github.com/TencentARC/InstantMesh)**
      ![Star](https://img.shields.io/github/stars/TencentARC/InstantMesh.svg?style=social&label=Star)
      [[code](https://github.com/TencentARC/InstantMesh)]
      _Feed-forward textured mesh generation from one image using sparse-view reconstruction._

46. **[flint-chart](https://github.com/microsoft/flint-chart)**
      ![Star](https://img.shields.io/github/stars/microsoft/flint-chart.svg?style=social&label=Star)
      [[code](https://github.com/microsoft/flint-chart)]
      _Semantic MCP chart server with a unified input model, local PNG/SVG rendering and a live MCP App view._

47. **[CodeGraphContext](https://github.com/CodeGraphContext/CodeGraphContext)**
      ![Star](https://img.shields.io/github/stars/CodeGraphContext/CodeGraphContext.svg?style=social&label=Star)
      [[code](https://github.com/CodeGraphContext/CodeGraphContext)]
      _MCP server that turns source code into a queryable graph of functions, classes, calls and imports._

48. **[fframes](https://github.com/dmtrKovalenko/fframes)**
      ![Star](https://img.shields.io/github/stars/dmtrKovalenko/fframes.svg?style=social&label=Star)
      [[code](https://github.com/dmtrKovalenko/fframes)]
      _Rust/SVG GPU video renderer that emits inspectable visual artifacts for code-driven media workflows._

49. **[Pixal3D](https://github.com/TencentARC/Pixal3D)**
      ![Star](https://img.shields.io/github/stars/TencentARC/Pixal3D.svg?style=social&label=Star)
      [[code](https://github.com/TencentARC/Pixal3D)]
      _Pixel-aligned single-image 3D generation with GLB and PBR material output._

50. **[TripoSG](https://github.com/VAST-AI-Research/TripoSG)**
      ![Star](https://img.shields.io/github/stars/VAST-AI-Research/TripoSG.svg?style=social&label=Star)
      [[code](https://github.com/VAST-AI-Research/TripoSG)]
      _High-fidelity image-to-3D shape generation with rectified-flow transformers._

51. **[One-2-3-45](https://github.com/One-2-3-45/One-2-3-45)**
      ![Star](https://img.shields.io/github/stars/One-2-3-45/One-2-3-45.svg?style=social&label=Star)
      [[code](https://github.com/One-2-3-45/One-2-3-45)]
      _Single-image to textured mesh reconstruction through synthesized views._

52. **[AntV AVA](https://github.com/antvis/AVA)**
      ![Star](https://img.shields.io/github/stars/antvis/AVA.svg?style=social&label=Star)
      [[code](https://github.com/antvis/AVA)] [[docs](https://ava.antv.antgroup.com/)]
      _AI-assisted chart recommendation and visualization syntax generation toolkit._

53. **[TripoSplat](https://github.com/VAST-AI-Research/TripoSplat)**
      ![Star](https://img.shields.io/github/stars/VAST-AI-Research/TripoSplat.svg?style=social&label=Star)
      [[code](https://github.com/VAST-AI-Research/TripoSplat)]
      _Single-image generation of variable-density 3D Gaussian assets._

54. **[OpenLRM](https://github.com/3DTopia/OpenLRM)**
      ![Star](https://img.shields.io/github/stars/3DTopia/OpenLRM.svg?style=social&label=Star)
      [[code](https://github.com/3DTopia/OpenLRM)]
      _Open implementation of a large reconstruction model; released model weights are non-commercial._

55. **[MIDI-3D](https://github.com/VAST-AI-Research/MIDI-3D)**
      ![Star](https://img.shields.io/github/stars/VAST-AI-Research/MIDI-3D.svg?style=social&label=Star)
      [[code](https://github.com/VAST-AI-Research/MIDI-3D)]
      _Compositional multi-instance 3D scene generation from a single image._

56. **[AntV GPT-Vis](https://github.com/antvis/GPT-Vis)**
      ![Star](https://img.shields.io/github/stars/antvis/GPT-Vis.svg?style=social&label=Star)
      [[code](https://github.com/antvis/GPT-Vis)] [[docs](https://gpt-vis.antv.vision/)]
      _AI-native declarative chart syntax and renderer for data-driven visual responses._

57. **[draw-ui](https://github.com/oil-oil/draw-ui)**
      ![Star](https://img.shields.io/github/stars/oil-oil/draw-ui.svg?style=social&label=Star)
      [[code](https://github.com/oil-oil/draw-ui)]
      _Codex/Claude skill for reconstructing webpages from UI references._

58. **[motlab](https://github.com/staryone/motlab)**
      ![Star](https://img.shields.io/github/stars/staryone/motlab.svg?style=social&label=Star)
      [[code](https://github.com/staryone/motlab)]
      _Code-based video engine and agent skill using headless browser/WebCodecs with SVG, PNG and 3D assets._

59. **[visualise](https://github.com/bentossell/visualise)**
      ![Star](https://img.shields.io/github/stars/bentossell/visualise.svg?style=social&label=Star)
      [[code](https://github.com/bentossell/visualise)]
      _Agent skill for rendering inline SVG diagrams, HTML widgets, charts and explainers._

60. **[ztd-charts](https://github.com/Junhan2/ztd-charts)**
      ![Star](https://img.shields.io/github/stars/Junhan2/ztd-charts.svg?style=social&label=Star)
      [[code](https://github.com/Junhan2/ztd-charts)]
      _Schema-driven animated React charts with CLI, MCP and agent-skill validation plus SVG/PNG/HTML rendering._

61. **[Mira-Scene](https://github.com/VAST-AI-Research/Mira-Scene)**
      ![Star](https://img.shields.io/github/stars/VAST-AI-Research/Mira-Scene.svg?style=social&label=Star)
      [[code](https://github.com/VAST-AI-Research/Mira-Scene)]
      _Editable scene reconstruction from one image with pixel-aligned object layouts._

62. **[cc-blender-skill](https://github.com/RobLe3/cc-blender-skill)**
      ![Star](https://img.shields.io/github/stars/RobLe3/cc-blender-skill.svg?style=social&label=Star)
      [[code](https://github.com/RobLe3/cc-blender-skill)]
      _Portable coding-agent skills for Blender modeling, materials, lighting, cameras, rendering and export._

63. **[visualize](https://github.com/display-dev/visualize)**
      ![Star](https://img.shields.io/github/stars/display-dev/visualize.svg?style=social&label=Star)
      [[code](https://github.com/display-dev/visualize)]
      _Coding-agent skill for on-brand HTML artifacts with teach, refine, review and polish loops._

<details>
  <summary>🌱 <b>Emerging projects</b> — smaller or newer open-source projects (click to expand)</summary>

64. **[code-video](https://github.com/Changroro/code-video)**
      ![Star](https://img.shields.io/github/stars/Changroro/code-video.svg?style=social&label=Star)
      [[code](https://github.com/Changroro/code-video)]
      _Agent skill for researching a topic and rendering hand-drawn or 8-bit promo videos entirely in code._

65. **[agent-html](https://github.com/QingYunA/agent-html)**
      ![Star](https://img.shields.io/github/stars/QingYunA/agent-html.svg?style=social&label=Star)
      [[code](https://github.com/QingYunA/agent-html)]
      _Zero-dependency offline HTML dashboards and reports with inline SVG charts and deterministic validation._

66. **[dcc-mcp-blender](https://github.com/dcc-mcp/dcc-mcp-blender)**
      ![Star](https://img.shields.io/github/stars/dcc-mcp/dcc-mcp-blender.svg?style=social&label=Star)
      [[code](https://github.com/dcc-mcp/dcc-mcp-blender)]
      _Typed Blender MCP add-on for model, edit and render operations from coding agents._

67. **[blendrelay-mcp](https://github.com/shefq/blendrelay-mcp)**
      ![Star](https://img.shields.io/github/stars/shefq/blendrelay-mcp.svg?style=social&label=Star)
      [[code](https://github.com/shefq/blendrelay-mcp)]
      _Blender add-on and MCP bridge for text, image or sketch-driven 3D modeling and scene edits._

68. **[AgentDraw](https://github.com/agentdraw/agentdraw)**
      ![Star](https://img.shields.io/github/stars/agentdraw/agentdraw.svg?style=social&label=Star)
      [[code](https://github.com/agentdraw/agentdraw)]
      _Local-first editable whiteboard that converts agent-authored SVG or Mermaid into themed boards and exports._

69. **[Arc](https://github.com/hudsonkit/arc)**
      ![Star](https://img.shields.io/github/stars/hudsonkit/arc.svg?style=social&label=Star)
      [[code](https://github.com/hudsonkit/arc)]
      _Typed architecture diagrams with validation, layout, structural diffs, rendering, an editor and an MCP server._

70. **[AgentVision](https://github.com/amitpatole/agent-vision)**
      ![Star](https://img.shields.io/github/stars/amitpatole/agent-vision.svg?style=social&label=Star)
      [[code](https://github.com/amitpatole/agent-vision)]
      _Render → see → report → fix → re-render → diff loop for coding agents._

71. **[Fysiverse-3D-Vision](https://github.com/Fysics-AI/Fysiverse-3D-Vision)**
      ![Star](https://img.shields.io/github/stars/Fysics-AI/Fysiverse-3D-Vision.svg?style=social&label=Star)
      [[code](https://github.com/Fysics-AI/Fysiverse-3D-Vision)]
      _Single-image scene reconstruction with object assets, spatial layout estimation and GLB assembly._

72. **[visual-annotator](https://github.com/wernerstrauch/visual-annotator)**
      ![Star](https://img.shields.io/github/stars/wernerstrauch/visual-annotator.svg?style=social&label=Star)
      [[code](https://github.com/wernerstrauch/visual-annotator)]
      _Chrome extension for annotating web pages, capturing screenshots and copying structured feedback for agents._

73. **[screenshot-feedback-hook-mcp](https://github.com/lkh081231/screenshot-feedback-hook-mcp)**
      ![Star](https://img.shields.io/github/stars/lkh081231/screenshot-feedback-hook-mcp.svg?style=social&label=Star)
      [[code](https://github.com/lkh081231/screenshot-feedback-hook-mcp)]
      _Cross-platform MCP server and Claude Code hook that sends screenshots and structured visual feedback to agents._

74. **[AfterPrompt](https://github.com/YTdou/AfterPrompt)**
      ![Star](https://img.shields.io/github/stars/YTdou/AfterPrompt.svg?style=social&label=Star)
      [[code](https://github.com/YTdou/AfterPrompt)]
      _Visual editor for iterating on AI-generated HTML/SVG artifacts._

75. **[gen-chart](https://github.com/gen-chart/gen-chart)**
      ![Star](https://img.shields.io/github/stars/gen-chart/gen-chart.svg?style=social&label=Star)
      [[code](https://github.com/gen-chart/gen-chart)]
      _Agent skill that turns data into polished interactive charts with standalone HTML/SVG and preview output._

76. **[shotback](https://github.com/DCCA/shotback)**
      ![Star](https://img.shields.io/github/stars/DCCA/shotback.svg?style=social&label=Star)
      [[code](https://github.com/DCCA/shotback)]
      _Chrome extension for screenshot review, annotation and LLM-assisted visual feedback that agents can act on._

77. **[project-map](https://github.com/perweum/project-map)**
      ![Star](https://img.shields.io/github/stars/perweum/project-map.svg?style=social&label=Star)
      [[code](https://github.com/perweum/project-map)]
      _Interactive repository architecture map linking scripts, services, agents, people and outputs to source files._

78. **[Design Diagrams](https://github.com/FlyAIBox/design-diagrams)**
      ![Star](https://img.shields.io/github/stars/FlyAIBox/design-diagrams.svg?style=social&label=Star)
      [[code](https://github.com/FlyAIBox/design-diagrams)]
      _Evidence-grounded agent skill that emits editable SVG plus high-resolution PNG diagrams from code, documents or screenshots._

79. **[herdr-diagrams](https://github.com/jellespijker/herdr-diagrams)**
      ![Star](https://img.shields.io/github/stars/jellespijker/herdr-diagrams.svg?style=social&label=Star)
      [[code](https://github.com/jellespijker/herdr-diagrams)]
      _Agent diagram viewer that renders Mermaid, PlantUML, Structurizr, D2 and Graphviz beside the coding session._

80. **[flow-diagram-skill](https://github.com/yokingma/flow-diagram-skill)**
      ![Star](https://img.shields.io/github/stars/yokingma/flow-diagram-skill.svg?style=social&label=Star)
      [[code](https://github.com/yokingma/flow-diagram-skill)]
      _Agent skill for editable static or animated system and process diagrams._

81. **[diago](https://github.com/amirtaherkhani/diago)**
      ![Star](https://img.shields.io/github/stars/amirtaherkhani/diago.svg?style=social&label=Star)
      [[code](https://github.com/amirtaherkhani/diago)]
      _Evidence-grounded architecture diagrams for Codex and Claude Code with deterministic renderers and standalone HTML._

82. **[RepoMap](https://github.com/samkitk/repomap)**
      ![Star](https://img.shields.io/github/stars/samkitk/repomap.svg?style=social&label=Star)
      [[code](https://github.com/samkitk/repomap)]
      _Claude Code skill that turns a repository into a four-lane interactive HTML architecture map with provenance labels._

83. **[VF-Coder](https://github.com/leozhilin/VF_Coder)**
      ![Star](https://img.shields.io/github/stars/leozhilin/VF_Coder.svg?style=social&label=Star)
      [[code](https://github.com/leozhilin/VF_Coder)]
      _Vision-feedback multi-agent system and InteractGUI benchmark for debugging desktop GUI code._

</details>

### Closed-Source / Hosted

- **[Figma Make](https://www.figma.com/solutions/design-to-code/)**
      _Prompt-to-code environment for editable, functional prototypes with in-product code editing and publishing._

- **[Google Stitch](https://developers.googleblog.com/stitch-a-new-way-to-design-uis/)**
      _Official launch resource describing text, image and wireframe to UI design and frontend-code export._

- **[Builder Visual Copilot](https://www.builder.io/c/docs/generate-code/)**
      _Figma-to-code workflow covering React, React Native, Vue, Angular, Flutter, SwiftUI and Compose._

- **[Anima](https://www.animaapp.com/landing)**
      _Design-to-code workflow for Figma and other design inputs with React, HTML and Tailwind export._

- **[Locofy](https://www.locofy.ai/solutions/designers)**
      _Figma and Adobe XD to React, Next.js, Vue, Angular, Flutter, React Native, Swift and Compose workflows._

- **[Uizard](https://uizard.io/)**
      _Screenshot, sketch and text to editable UI prototypes; component-level CSS and React copying are documented._

- **[v0](https://v0.dev/)**
      _Prompt and image-driven React/Next.js UI generation with live preview and Design Mode._

- **[Lovable](https://docs.lovable.dev/features/design)**
      _Prompt and image-assisted generation of runnable web applications with visual editing and source synchronization._

- **[Framer AI](https://www.framer.com/ai/)**
      _Natural-language website generation with visual editing in Framer._

- **[Codia AI Code](https://codia.ai/zh-CN/code)**
      _Design-to-code workflow for prompts, screenshots and Figma with HTML, React, Vue and native UI targets._

- **[Semi Design D2C](https://semi.design/code/zh-CN)**
      _Design-to-code system with Figma conversion, Open API and Node SDK integration._

- **[Trae Figma-to-code](https://docs.trae.cn/ide_figma-to-code)**
      _IDE workflow that reads Figma frames and components and generates runnable code._

- **[Baidu Comate](https://bce.bdstatic.com/p3m/pdf/bce-doc/online/COMATE/COMATE.pdf)**
      _Documentation describing Figma and screenshot to frontend-code workflows with asset extraction and browser preview._

- **[Kimi Design to Code](https://www.kimi.ai/zh-hans/capabilities/design-to-code)**
      _Figma and image inputs to structured webpage code with browser preview._

- **[Figma Code Connect](https://www.figma.com/developers/code-connect/)**
      _Maps design components to real code components and shows implementation snippets in Dev Mode._

- **[Screenshot to Code](https://screenshottocode.com/)**
      _Hosted screenshot and video to production-ready HTML, Tailwind, React and Vue generation workflow._

### Archival

- **[Sourcetrail](https://github.com/CoatiSoftware/Sourcetrail) ![Star](https://img.shields.io/github/stars/CoatiSoftware/Sourcetrail.svg?style=social&label=Star)** — Archived interactive source-code graph and symbol-navigation tool.
- **[CodeSee Maps documentation](https://github.com/Codesee-io/docs-maps) ![Star](https://img.shields.io/github/stars/Codesee-io/docs-maps.svg?style=social&label=Star)** — Archived documentation repository for a hosted codebase-mapping service.

## 🎨 Code → Visual Rendering

These projects treat source code or a declarative specification as the visual source of truth.

### Diagram-as-code and structured graphics

- **[Mermaid](https://github.com/mermaid-js/mermaid) ![Star](https://img.shields.io/github/stars/mermaid-js/mermaid.svg?style=social&label=Star)** — Markdown-inspired syntax for flowcharts, sequence diagrams, state diagrams, architecture diagrams and more; renders in browsers and documentation systems.
- **[PlantUML](https://github.com/plantuml/plantuml) ![Star](https://img.shields.io/github/stars/plantuml/plantuml.svg?style=social&label=Star)** — Text-based UML and diagram language with command-line and server renderers.
- **[Graphviz](https://graphviz.org/)** — Graph description language and layout/rendering tools for dependency, network and graph diagrams; source: [repository](https://gitlab.com/graphviz/graphviz) · ⭐ 1,477 GitLab stars (checked 2026-11-29).
- **[D2](https://github.com/terrastruct/d2) ![Star](https://img.shields.io/github/stars/terrastruct/d2.svg?style=social&label=Star)** — Diagram scripting language with a compiler, layout engines, themes, animation and SVG/PNG output.
- **[Excalidraw](https://github.com/excalidraw/excalidraw) ![Star](https://img.shields.io/github/stars/excalidraw/excalidraw.svg?style=social&label=Star)** — Hand-drawn-style canvas with a serializable scene format and embeddable React components.
- **[tldraw](https://github.com/tldraw/tldraw) ![Star](https://img.shields.io/github/stars/tldraw/tldraw.svg?style=social&label=Star)** — Infinite canvas SDK for building collaborative, programmable whiteboards and diagram editors.
- **[React Flow](https://github.com/xyflow/xyflow) ![Star](https://img.shields.io/github/stars/xyflow/xyflow.svg?style=social&label=Star)** — React component library for node-based editors, workflow builders and interactive diagrams.
- **[Rough.js](https://github.com/rough-stuff/rough) ![Star](https://img.shields.io/github/stars/rough-stuff/rough.svg?style=social&label=Star)** — SVG and Canvas primitives rendered with a hand-drawn aesthetic, useful for explainers and sketch-style diagrams.
- **[SVG.js](https://github.com/svgdotjs/svg.js) ![Star](https://img.shields.io/github/stars/svgdotjs/svg.js.svg?style=social&label=Star)** — Lightweight JavaScript library for manipulating and animating SVG.
- **[Vega](https://github.com/vega/vega) ![Star](https://img.shields.io/github/stars/vega/vega.svg?style=social&label=Star) / [Vega-Lite](https://github.com/vega/vega-lite) ![Star](https://img.shields.io/github/stars/vega/vega-lite.svg?style=social&label=Star)** — Declarative JSON grammars that compile data and interaction specifications into SVG, Canvas or scene graphs.
- **[Observable Plot](https://github.com/observablehq/plot) ![Star](https://img.shields.io/github/stars/observablehq/plot.svg?style=social&label=Star)** — Concise JavaScript grammar for exploratory data visualizations rendered as SVG.
- **[Apache ECharts](https://github.com/apache/echarts) ![Star](https://img.shields.io/github/stars/apache/echarts.svg?style=social&label=Star)** — Browser charting library with interactive SVG/Canvas rendering and a declarative option model.
- **[OpenPlotAgent](https://github.com/plll4zzx/open-plot-agent) ![Star](https://img.shields.io/github/stars/plll4zzx/open-plot-agent.svg?style=social&label=Star)** — Conversational plotting workflow that generates scripts, renders SVG and lets users edit chart properties through the visual output.
- **[vivid-figures-skill](https://github.com/SillyRoot/vivid-figures-skill) ![Star](https://img.shields.io/github/stars/SillyRoot/vivid-figures-skill.svg?style=social&label=Star)** — Agent skill for producing publication-oriented charts together with editable plotting source.
- **[D3.js](https://github.com/d3/d3) ![Star](https://img.shields.io/github/stars/d3/d3.svg?style=social&label=Star)** — Composable toolkit for data-driven HTML, SVG and Canvas visualizations.
- **[Plotly.js](https://github.com/plotly/plotly.js) ![Star](https://img.shields.io/github/stars/plotly/plotly.js.svg?style=social&label=Star)** — Declarative JavaScript charting library with statistical, 3D, map and WebGL renderers.
- **[deck.gl](https://github.com/visgl/deck.gl) ![Star](https://img.shields.io/github/stars/visgl/deck.gl.svg?style=social&label=Star)** — GPU-accelerated WebGL/WebGPU layers for large-scale data and geospatial visualization.
- **[AntV G2](https://github.com/antvis/G2) ![Star](https://img.shields.io/github/stars/antvis/G2.svg?style=social&label=Star)** — Declarative grammar-based visualization library for interactive charts.
- **[AntV G6](https://github.com/antvis/G6) ![Star](https://img.shields.io/github/stars/antvis/G6.svg?style=social&label=Star)** — Graph visualization engine with interactive layouts, analysis and editing.
- **[Cytoscape.js](https://github.com/cytoscape/cytoscape.js) ![Star](https://img.shields.io/github/stars/cytoscape/cytoscape.js.svg?style=social&label=Star)** — Graph theory and network visualization library with interactive analysis APIs.
- **[AntV Infographic](https://github.com/antvis/Infographic) ![Star](https://img.shields.io/github/stars/antvis/Infographic.svg?style=social&label=Star)** — Declarative infographic framework with templates, an editor, agent skill and high-quality SVG output.
- **[AntV AVA](https://github.com/antvis/AVA) ![Star](https://img.shields.io/github/stars/antvis/AVA.svg?style=social&label=Star)** — AI-assisted chart recommendation and visualization syntax generation toolkit.
- **[AntV GPT-Vis](https://github.com/antvis/GPT-Vis) ![Star](https://img.shields.io/github/stars/antvis/GPT-Vis.svg?style=social&label=Star)** — AI-native declarative chart syntax and renderer for data-driven visual responses.
- **[microsoft/flint-chart](https://github.com/microsoft/flint-chart) ![Star](https://img.shields.io/github/stars/microsoft/flint-chart.svg?style=social&label=Star)** — Semantic MCP chart server with unified chart input, local PNG/SVG rendering and a live MCP App view.

### Code-driven animation, video and 3D

- **[Manim Community](https://github.com/ManimCommunity/manim) ![Star](https://img.shields.io/github/stars/ManimCommunity/manim.svg?style=social&label=Star)** — Python engine for programmatic mathematical animations and explanatory scenes.
- **[Motion Canvas](https://github.com/motion-canvas/motion-canvas) ![Star](https://img.shields.io/github/stars/motion-canvas/motion-canvas.svg?style=social&label=Star)** — TypeScript library and editor for code-driven 2D animations with live preview.
- **[Remotion](https://github.com/remotion-dev/remotion) ![Star](https://img.shields.io/github/stars/remotion-dev/remotion.svg?style=social&label=Star)** — React-based video creation framework that renders compositions from code and data.
- **[Code Video Model](https://code-video-model.github.io/)** · [tech report](https://code-video-model.github.io/tech_report.pdf) · [code](https://github.com/code-video-model/CodeVideoModel) ![Star](https://img.shields.io/github/stars/code-video-model/CodeVideoModel.svg?style=social&label=Star) — Uses a code-rendered proxy video and reference image to control the structure and appearance of generated video.
- **[Invoker-Render / Code World Model 2.0](https://arxiv.org/abs/2611.22925)** · [project](https://www.inclusion-ai.org/CodeWorldModel/) · [code](https://github.com/inclusionAI/CodeWorldModel) ![Star](https://img.shields.io/github/stars/inclusionAI/CodeWorldModel.svg?style=social&label=Star) — Proxy-conditioned video renderer for offline creation and four-step causal streaming, with controllable structure, camera and motion.
- **[p5.js](https://github.com/processing/p5.js) ![Star](https://img.shields.io/github/stars/processing/p5.js.svg?style=social&label=Star)** — JavaScript creative-coding library for interactive 2D graphics, animation and audiovisual sketches.
- **[Three.js](https://github.com/mrdoob/three.js) ![Star](https://img.shields.io/github/stars/mrdoob/three.js.svg?style=social&label=Star)** — JavaScript 3D engine for rendering scenes in WebGL/WebGPU and related browser APIs.
- **[PixiJS](https://github.com/pixijs/pixijs) ![Star](https://img.shields.io/github/stars/pixijs/pixijs.svg?style=social&label=Star)** — High-performance 2D rendering engine for interactive graphics and games.
- **[llm-programmatic-image-gen](https://github.com/vidanov/llm-programmatic-image-gen) ![Star](https://img.shields.io/github/stars/vidanov/llm-programmatic-image-gen.svg?style=social&label=Star)** — Examples and tooling for having an LLM write rendering programs and execute them through image-generation engines.
- **[GenClaw](https://github.com/yejy53/GenClaw) ![Star](https://img.shields.io/github/stars/yejy53/GenClaw.svg?style=social&label=Star)** — Code-driven agentic image generation using executable SVG, HTML/CSS, Python and lightweight 3D sketches with render/verify/debug loops.
- **[svgent](https://github.com/zakideee/svgent) ![Star](https://img.shields.io/github/stars/zakideee/svgent.svg?style=social&label=Star)** — Scriptable agent sessions rendered and exported as SVG, PNG, WebP, GIF or MP4 through a browser studio and CLI.
- **[PaperBanana](https://github.com/dwzhu-pku/PaperBanana) ![Star](https://img.shields.io/github/stars/dwzhu-pku/PaperBanana.svg?style=social&label=Star)** — Agentic framework for publication-ready methodology diagrams and statistical plots with iterative visual refinement.

### Generative renderers, world models and executable proxies

- **[Video Models as Native 4D Renderers](https://arxiv.org/abs/2608.00094)** — Conditions video diffusion on animated meshes, camera paths and neural 4D G-buffers for world-grounded rendering.
- **[Code World Model](https://arxiv.org/abs/2608.25927)** — Uses a coding agent to specify world state, rules and camera, then renders depth and semantic-ID proxies into video.
- **[Programmable World Model](https://arxiv.org/abs/2609.10540)** — Encodes entities, state, rules and camera through programmable spatial control maps.
- **[CoDeR](https://arxiv.org/abs/2609.26458)** — Couples executable world plans and multi-agent rules with diffusion rendering for open-ended world modeling.
- **[CoCode-World](https://arxiv.org/abs/2611.15602)** — Shares a 3D proxy representation across multi-player world-model views and identities.
- **[SolarRenderer](https://arxiv.org/abs/2610.28630)** — Few-step generative reference renderer driven by structural videos and optional first-frame appearance.
- **[NeuralSRender](https://arxiv.org/abs/2610.29200)** — Uses G-buffers and material/weather controls for sim-to-real driving-video rendering.
- **[AnyGameRenderer](https://arxiv.org/abs/2610.31466)** — Renders entity-consistent game videos from coarse gameplay proxies and introduces an entity-level benchmark.
- **[VideoCoCo](https://arxiv.org/abs/2607.27380)** — Agentic dual-engine pipeline using code as chain-of-thought for physically consistent video generation.
- **[Diffusion as Shader](https://arxiv.org/abs/2501.03847)** — Uses 3D-aware video diffusion as a controllable shader over geometry, motion and camera signals.
- **[DiffusionRenderer](https://arxiv.org/abs/2501.18590)** — Neural inverse and forward rendering with geometry, PBR materials, lighting and video diffusion.
- **[Generative World Renderer](https://arxiv.org/abs/2604.02329)** — G-buffer-conditioned generative rendering for geometry and surface-material control.
- **[Video-Coder](https://arxiv.org/abs/2611.09894)** — Reinforces an agent that iteratively codes Blender scenes and learns from rendered white-box drafts.
- **[Generative Cinematographer](https://arxiv.org/abs/2610.02180)** — Composes camera and object motion from 3D handles and world-position maps.
- **[Proxy2World](https://arxiv.org/abs/2609.35023)** — Generates worlds from lightweight proxy depth, camera paths and first-frame references.
- **[WorldWeave](https://arxiv.org/abs/2609.34221)** — Grows persistent geometric worlds from metric terrain, placed assets, depth and masks.
- **[ProxyUp](https://arxiv.org/abs/2607.03732)** — Training-free proxy-conditioned video generation for controllable foreground dynamics.
- **[Eidetic Code World Model](https://arxiv.org/abs/2611.28878)** — Combines static code scenes, camera routes, 3D Gaussian appearance and recent-frame memory.
- **[Matrix-Game 4.0](https://arxiv.org/abs/2610.27999)** — Real-time playable game worlds driven by rules, state, layout, motion and camera controls.
- **[BoxWorld](https://arxiv.org/abs/2610.36371)** — Lets a world engine control object boxes, attributes and status while a video model renders frames.
- **[GameWM](https://arxiv.org/abs/2611.19247)** — Interaction-centric game world model with layout, hit timing, depth, semantics and collision proxies.
- **[ContextRenderer](https://arxiv.org/abs/2611.25838)** — Dynamic-context rendering for interactive game worlds with state, interaction and style shifts.
- **[MemoRenderer](https://arxiv.org/abs/2611.37359)** — Code-driven world rendering with geometry-aligned memory and instance-aware retrieval.
- **[A Mesh to Remember](https://arxiv.org/abs/2611.32445)** — Persistent appearance for interactive video worlds using mesh proxies and surface memory.
- **[RealWonder](https://arxiv.org/abs/2603.05449)** — Real-time physical action-conditioned video generation from simulated forces and coarse visual signals.
- **[Generative World Renderer at the Speed of Play](https://arxiv.org/abs/2607.18703)** — G-buffer-conditioned rendering designed for interactive game-speed generation.
- **[State World Models](https://arxiv.org/abs/2610.26811)** — Executes hidden combat and quest rules before generating pixels from compiled state and preview signals.
- **[AgentGarten](https://arxiv.org/abs/2610.12374)** — Uses scene programs and interactive state to create code worlds for evolving agents.
- **[Mallea](https://arxiv.org/abs/2610.21283)** — Coding-agent workflow for building, steering and memorizing editable worlds.
- **[GSExplorer](https://arxiv.org/abs/2611.01543)** — Interactive world generation with a persistent SLAM-updated 3D Gaussian world state.
- **[PlayGen2](https://arxiv.org/abs/2611.07867)** — Real-time playable worlds with explicit occupancy and entity 3D state.
- **[Magpie](https://arxiv.org/abs/2608.27168)** — Real-time world renderer for interactive games using white-box RGB, initial frames and prompts.
- **[UniWorld](https://arxiv.org/abs/2610.32381)** — Unified real-time visual world simulation with rolling depth trajectories and edits.
- **[Closing the Loop](https://arxiv.org/abs/2607.21848)** — Training-free revisit consistency for autoregressive generative rendering with engine depth and camera poses.

### Generative and executable UI

- **[CopilotKit](https://github.com/CopilotKit/CopilotKit) ![Star](https://img.shields.io/github/stars/CopilotKit/CopilotKit.svg?style=social&label=Star)** — React framework for agentic and generative UI, including components that render model-produced UI states.
- **[shadcn/ui](https://github.com/shadcn-ui/ui) ![Star](https://img.shields.io/github/stars/shadcn-ui/ui.svg?style=social&label=Star)** — Copyable React/Tailwind components often used as the code target for visual UI generators; the project is a component source, not a screenshot-to-code model.

### Visual programming and workflow graphs

- **[Flyde](https://github.com/flydelabs/flyde) ![Star](https://img.shields.io/github/stars/flydelabs/flyde.svg?style=social&label=Star)** — Visual programming environment for building data flows that can be embedded in JavaScript/TypeScript applications.
- **[Node-RED](https://github.com/node-red/node-red) ![Star](https://img.shields.io/github/stars/node-red/node-red.svg?style=social&label=Star)** — Flow-based programming tool with a browser editor and deployable runtime for wiring events, APIs and devices.
- **[Blockly](https://github.com/google/blockly) ![Star](https://img.shields.io/github/stars/google/blockly.svg?style=social&label=Star)** — Toolkit for building block-based programming editors that generate source code in several target languages.
- **[Structurizr](https://structurizr.com/)** — “Diagrams as code” tooling based on the C4 model, with a workspace DSL and multiple diagram renderers.
- **[Diagrams](https://diagrams.mingrammer.com/)** — Python code for cloud-system architecture diagrams using provider icons and Graphviz layout.
- **[gen-chart](https://github.com/gen-chart/gen-chart) ![Star](https://img.shields.io/github/stars/gen-chart/gen-chart.svg?style=social&label=Star)** — Agent skill that turns data into polished interactive charts with standalone HTML/SVG and preview output.
- **[ztd-charts](https://github.com/Junhan2/ztd-charts) ![Star](https://img.shields.io/github/stars/Junhan2/ztd-charts.svg?style=social&label=Star)** — Schema-driven animated React charts with CLI, MCP and agent-skill validation plus SVG/PNG/HTML rendering.
- **[fframes](https://github.com/dmtrKovalenko/fframes) ![Star](https://img.shields.io/github/stars/dmtrKovalenko/fframes.svg?style=social&label=Star)** — Rust/SVG GPU video renderer that emits inspectable visual artifacts for code-driven media workflows.
- **[motlab](https://github.com/staryone/motlab) ![Star](https://img.shields.io/github/stars/staryone/motlab.svg?style=social&label=Star)** — Code-based video engine and agent skill using headless browser/WebCodecs with SVG, PNG and 3D assets.

## 🖼️ Visual → Code Research

### Foundations and datasets

- **[pix2code](https://arxiv.org/abs/1705.07962)** · [code](https://github.com/tonybeltramelli/pix2code) ![Star](https://img.shields.io/github/stars/tonybeltramelli/pix2code.svg?style=social&label=Star) — CNN/RNN pipeline that predicts a GUI-specific DSL from a screenshot and compiles it to platform code.
- **[ReDraw](https://arxiv.org/abs/1802.02312)** — Reconstructs Android GUI prototypes from mockups by detecting and classifying components, then assembling a hierarchy.
- **[WebSight](https://arxiv.org/abs/2403.09029)** · [dataset](https://huggingface.co/datasets/HuggingFaceM4/WebSight) — Synthetic screenshot–HTML pairs used to study vision-language fine-tuning for webpage generation.
- **[WebCode2M / WebCoder](https://arxiv.org/abs/2404.06369)** · [project](https://webcode2m.github.io/) — Real-web screenshot, code and layout collection with a structural TreeBLEU metric and WebCoder baseline.
- **[Web2Code](https://arxiv.org/abs/2406.20098)** — Webpage/code data with webpage-understanding questions and screenshot-to-HTML evaluation.
- **[Flame](https://arxiv.org/abs/2503.01619)** — Rendered component data synthesis and vision-language training for image-and-instruction-to-React generation.
- **[JanusCoder / JanusCoderV](https://arxiv.org/abs/2510.23538)** — Multimodal code-synthesis toolkit and corpus covering visual coding settings such as charts, web UI and code-driven animation.
- **[Vision2Web](https://arxiv.org/abs/2603.26648)** · [project](https://vision2web-bench.github.io/) · [code](https://github.com/zai-org/Vision2Web) ![Star](https://img.shields.io/github/stars/zai-org/Vision2Web.svg?style=social&label=Star) — Hierarchical benchmark spanning static UI-to-code, multi-page frontend reproduction and long-horizon full-stack website development with agent verification.
- **[RefCraft](https://arxiv.org/abs/2610.26826)** · [project](https://wangyuchi369.github.io/RefCraft/) — Benchmark for web development from one to five visual references, with keypoint checks, rendering, inspection and iterative refinement.

### Chart, SVG and visualization code

- **[Chart2SVG](https://arxiv.org/abs/2608.26544)** — Raster-chart-to-editable-SVG generation using chart structure graphs and rendering-aware post-training.
- **[ChartGen](https://arxiv.org/abs/2507.19492)** · [code](https://github.com/SD122025/ChartGen) ![Star](https://img.shields.io/github/stars/SD122025/ChartGen.svg?style=social&label=Star) — Code-guided synthetic chart generation with large chart-image and plotting-code pairs.
- **[Chart2NCode / CharLuMA](https://arxiv.org/abs/2604.24559)** · [code](https://github.com/Zhihan72/CharLuMA) ![Star](https://img.shields.io/github/stars/Zhihan72/CharLuMA.svg?style=social&label=Star) — Cross-language chart-to-code generation from charts paired with Python, R and LaTeX scripts.

### Screenshot, sketch and design to code

- **[Design2Code](https://arxiv.org/abs/2403.03163)** · [code](https://github.com/NoviScl/Design2Code) ![Star](https://img.shields.io/github/stars/NoviScl/Design2Code.svg?style=social&label=Star) — Benchmark for reconstructing real webpages from screenshots with visual and element-level evaluation.
- **[DCGen](https://arxiv.org/abs/2406.16386)** · [code](https://github.com/WebPAI/DCGen) ![Star](https://img.shields.io/github/stars/WebPAI/DCGen.svg?style=social&label=Star) — Recursively divides screenshots into regions, generates code for subregions and assembles the result.
- **[UICoder](https://arxiv.org/abs/2406.07739)** — Compiles and renders SwiftUI candidates; uses visual scores for data selection and preference learning.
- **[Sketch2Code](https://arxiv.org/abs/2410.16232)** — Evaluates rough-sketch-to-webpage generation with simulated multi-turn user interaction.
- **[Interaction2Code](https://arxiv.org/abs/2411.03292)** — Studies interactive webpage generation from visual prototypes and interaction-specific failure modes.
- **[ComUICoder](https://arxiv.org/abs/2602.19276)** · [code](https://github.com/WebPAI/ComUICoder) ![Star](https://img.shields.io/github/stars/WebPAI/ComUICoder.svg?style=social&label=Star) — Component-based reusable UI generation using semantic segmentation, graph merging and element-wise visual feedback.
- **[DesignCoder](https://arxiv.org/abs/2506.13663)** — Combines screenshots and design metadata for component grouping, hierarchy inference and React Native generation with localized visual repair.
- **[ScreenCoder](https://arxiv.org/abs/2507.22827)** — Separates screenshot-to-code into visual grounding, layout planning and code-generation agents.
- **[LaTCoder](https://arxiv.org/abs/2508.03560)** — Uses Layout-as-Thought and region decomposition to generate and assemble webpage code.
- **[WebMMU](https://arxiv.org/abs/2508.16763)** — Multilingual website understanding benchmark with mockup/sketch-to-HTML/CSS and screenshot-based editing tasks.
- **[GUIDE](https://arxiv.org/abs/2502.21068)** · [code](https://github.com/GUIDE-Prototyper/GUIDE) ![Star](https://img.shields.io/github/stars/GUIDE-Prototyper/GUIDE.svg?style=social&label=Star) — Decomposes GUI generation into requirements, component retrieval and editable prototype construction with Figma integration.
- **[IWR-Bench](https://arxiv.org/abs/2509.24709)** — Video-and-asset-to-webpage benchmark that evaluates functional correctness and visual fidelity across interactive user journeys.
- **[WebVIA](https://arxiv.org/abs/2511.06251)** — Explores webpages through screenshots and DOM states, generates interactive frontend code and validates state transitions.
- **[UniCoder](https://arxiv.org/abs/2606.31732)** — Unified visual-to-code generation with symbolic rewards and reference-guided optimization across charts, vector graphics and webpages.
- **[UI2App](https://arxiv.org/abs/2607.06306)** · [project](https://chenmancm169.github.io/UI2App-ProjectPage/) · [code](https://github.com/chenmancm169/UI2App) ![Star](https://img.shields.io/github/stars/chenmancm169/UI2App.svg?style=social&label=Star) — Benchmark for inferring executable web-app interactions from screenshots, including functional and visual evaluation.
- **[WidgetGen](https://arxiv.org/abs/2608.12611)** — Tool-grounded visual widget generation that extracts text, color, layout and chart evidence before producing JSX.
- **[UI-UG 2](https://arxiv.org/abs/2611.00926)** — Render-aware mobile UI understanding and generation with fine-grained supervision, a UI DSL and reinforcement learning.
- **[A11yn](https://arxiv.org/abs/2510.13914)** · [code](https://github.com/jeffrobot/A11yn) ![Star](https://img.shields.io/github/stars/jeffrobot/A11yn.svg?style=social&label=Star) — Accessibility-aware UI generation trained with rendered web interfaces and Axe/WCAG audit rewards.
- **[UI2Code^N](https://arxiv.org/abs/2511.08195)** — Models drafting, polishing and local edits as code updates conditioned on visual execution feedback.
- **[Widget2Code](https://arxiv.org/abs/2512.19918)** · [project](https://djanghao.github.io/widget2code/) — Converts visual widgets into React/HTML/CSS through a widget-level multimodal pipeline.
- **[Figma2Code](https://arxiv.org/abs/2604.13648)** — Uses Figma metadata, assets and screenshots for multimodal design-to-code generation.
- **[Asset-Grounded Screenshot-to-Code](https://www.bmva.org/bmvc/2026/proceedings/papers/paper_00059.html)** — Studies screenshot reconstruction while grounding outputs in the assets visible in the reference image.

## 🧊 Single Image → 3D Assets and Scenes

A single view does not uniquely reveal hidden geometry. These systems infer unseen surfaces or nearby views from learned priors; check each project's output representation and license before treating it as a mesh, scene reconstruction or production asset.

### Object-centered mesh and asset generation

- **[TripoSR](https://github.com/VAST-AI-Research/TripoSR) ![Star](https://img.shields.io/github/stars/VAST-AI-Research/TripoSR.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2403.02151) — Fast feed-forward object mesh reconstruction from one image, with optional texture baking.
- **[Wonder3D](https://github.com/xxlong0/Wonder3D) ![Star](https://img.shields.io/github/stars/xxlong0/Wonder3D.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2310.15008) — Generates consistent color images and normal maps for multiple views, then fuses them into a textured mesh.
- **[One-2-3-45](https://github.com/One-2-3-45/One-2-3-45) ![Star](https://img.shields.io/github/stars/One-2-3-45/One-2-3-45.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2306.16928) — Synthesizes views from one image and reconstructs a textured 3D mesh.
- **[OpenLRM](https://github.com/3DTopia/OpenLRM) ![Star](https://img.shields.io/github/stars/3DTopia/OpenLRM.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2311.04400) — Open implementation of a large reconstruction model for single-image-to-3D; released weights are non-commercial.
- **[InstantMesh](https://github.com/TencentARC/InstantMesh) ![Star](https://img.shields.io/github/stars/TencentARC/InstantMesh.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2404.07191) — Produces sparse views and reconstructs a mesh with a feed-forward large reconstruction model.
- **[Stable Fast 3D](https://github.com/Stability-AI/stable-fast-3d) ![Star](https://img.shields.io/github/stars/Stability-AI/stable-fast-3d.svg?style=social&label=Star)** — Fast single-image mesh generation with UV unwrapping, texture baking and material parameters; model access is gated.
- **[SPAR3D](https://github.com/Stability-AI/stable-point-aware-3d) ![Star](https://img.shields.io/github/stars/Stability-AI/stable-point-aware-3d.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2501.04689) — Adds an image-derived, editable point cloud to improve single-image object reconstruction, especially on the back side; model access is gated.
- **[Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) ![Star](https://img.shields.io/github/stars/Tencent-Hunyuan/Hunyuan3D-2.1.svg?style=social&label=Star)** — Two-stage image-to-3D shape and PBR material generation under Tencent's custom model terms.
- **[TripoSG](https://github.com/VAST-AI-Research/TripoSG) ![Star](https://img.shields.io/github/stars/VAST-AI-Research/TripoSG.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2502.06608) — High-fidelity image-conditioned 3D shape generation with rectified-flow transformers.
- **[TRELLIS](https://github.com/microsoft/TRELLIS) ![Star](https://img.shields.io/github/stars/microsoft/TRELLIS.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2412.01506) — Image-to-3D generation through structured 3D latents, with multiple asset representations and decoders.
- **[TRELLIS.2](https://github.com/microsoft/TRELLIS.2) ![Star](https://img.shields.io/github/stars/microsoft/TRELLIS.2.svg?style=social&label=Star)** — High-fidelity single-image asset generation with complex geometry and PBR surface attributes.
- **[Pixal3D](https://github.com/TencentARC/Pixal3D) ![Star](https://img.shields.io/github/stars/TencentARC/Pixal3D.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2605.10922) — Pixel-aligned generation of a 3D mesh from one image, with GLB output.

### 3D Gaussian representations and nearby-view synthesis

- **[SHARP](https://github.com/apple-aiml-research/ml-sharp) ![Star](https://img.shields.io/github/stars/apple-aiml-research/ml-sharp.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2512.10685) · [project](https://apple.github.io/ml-sharp/) — Predicts a 3D Gaussian scene from one photograph for photorealistic nearby-view rendering; it does not produce a full object mesh.
- **[TripoSplat](https://github.com/VAST-AI-Research/TripoSplat) ![Star](https://img.shields.io/github/stars/VAST-AI-Research/TripoSplat.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2605.16355) — Converts one image into a variable-density 3D Gaussian asset rather than a polygon mesh.

### Multi-object scene generation and reconstruction

- **[SAM 3D Objects](https://github.com/facebookresearch/sam-3d-objects) ![Star](https://img.shields.io/github/stars/facebookresearch/sam-3d-objects.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2511.16624) — Predicts object geometry, texture and layout from a scene image; code and weights use the SAM License.
- **[MIDI-3D](https://github.com/VAST-AI-Research/MIDI-3D) ![Star](https://img.shields.io/github/stars/VAST-AI-Research/MIDI-3D.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2412.03558) — Generates multiple spatially related 3D instances together from one image.
- **[Mira-Scene](https://github.com/VAST-AI-Research/Mira-Scene) ![Star](https://img.shields.io/github/stars/VAST-AI-Research/Mira-Scene.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2609.23796) · [project](https://sunyangtian.github.io/Mira-Scene-web/) — Builds an editable scene from one image using instance segmentation, depth, object meshes and scene assembly.
- **[One2Scene](https://arxiv.org/abs/2602.19766)** · [project](https://one2scene5406.github.io/) · [code](https://github.com/Wang-pengfei/One2Scene) ![Star](https://img.shields.io/github/stars/Wang-pengfei/One2Scene.svg?style=social&label=Star) — Builds an explorable scene from one image using generated panorama anchors, a Gaussian-splatting geometry scaffold and novel-view synthesis.
- **[SceneReGen](https://arxiv.org/abs/2608.23930)** — Generates complete object meshes from a scene image and instance masks, then assembles them in a shared observation-aligned frame.
- **[REST3D](https://github.com/ShirleyMaxx/REST3D) ![Star](https://img.shields.io/github/stars/ShirleyMaxx/REST3D.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2605.30338) — Reconstructs physically stable scenes from one image for interactive physics inspection; requires a Gemini API key and is CC BY-NC 4.0.
- **[Fysiverse-3D-Vision](https://github.com/Fysics-AI/Fysiverse-3D-Vision) ![Star](https://img.shields.io/github/stars/Fysics-AI/Fysiverse-3D-Vision.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2609.25741) — Assembles an editable indoor scene from one RGB image using object masks, generated assets and estimated transforms; third-party model terms vary.
- **[GenIA](https://github.com/facebookresearch/GenIA) ![Star](https://img.shields.io/github/stars/facebookresearch/GenIA.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2610.12388) — Aligns a generative object prior to one image, a few views or monocular video; the project is CC BY-NC 4.0.
- **[WonderWorld](https://github.com/KovenYu/WonderWorld) ![Star](https://img.shields.io/github/stars/KovenYu/WonderWorld.svg?style=social&label=Star)** · [paper](https://arxiv.org/abs/2406.09394) · [project](https://kovenyu.com/WonderWorld/) — Extends a starting image into connected scenes through user-directed camera movement and text prompts.

## 🧩 Visual Planning, Editing and Feedback

### Render-and-refine methods

- **[ReLook](https://arxiv.org/abs/2510.11498)** — Trains a coding agent with screenshot rewards and actionable multimodal-critic feedback; the paper distinguishes training-time feedback from its self-editing inference procedure.
- **[VisRefiner](https://arxiv.org/abs/2602.05998)** — Aligns target/rendered screenshot differences with corrective code and learns visual self-refinement.
- **[VISTA](https://arxiv.org/abs/2605.26144)** — Benchmarks agents building multi-page Web and Android applications from visual design handoffs, combining component localization and behavioral execution.
- **[WebGen-V Bench](https://arxiv.org/abs/2510.15306)** · [code](https://github.com/sony/web_gen_v_bench) ![Star](https://img.shields.io/github/stars/sony/web_gen_v_bench.svg?style=social&label=Star) — Section-level design instructions, multimodal visual assessment and targeted webpage refinement.
- **[WebUIProof](https://arxiv.org/abs/2610.02617)** · [code](https://github.com/yunyuntsai/webuiproof-benchmark) ![Star](https://img.shields.io/github/stars/yunyuntsai/webuiproof-benchmark.svg?style=social&label=Star) — UI-agent execution harness that tests generated websites through interaction, assertions, DOM observations and visual states.
- **[MT-Web2Code](https://arxiv.org/abs/2608.03474)** — Multi-turn regional reconstruction and localized modification benchmark with preservation checks for unaffected content.
- **[Pattern2Code](https://arxiv.org/abs/2608.03691)** — Tests whether visual evidence can override pattern-completion bias when recovering masked webpage style values.
- **[Vision-Guided Iterative Refinement](https://arxiv.org/abs/2604.05839)** — Generates code, obtains visual critique, translates it into code-level advice and keeps the best candidate through iterative revision.
- **[IR4RL](https://arxiv.org/abs/2609.34587)** — Converts changes in intermediate rendered code prefixes into localized RL rewards for image-to-SVG and image-to-TikZ.
- **[RefineSVG](https://arxiv.org/abs/2607.27699)** — Image-to-SVG generation with rendered visual self-feedback and refinement.
- **[Render-in-the-Loop](https://arxiv.org/abs/2604.20730)** — Uses intermediate rendering during visual program generation rather than waiting for a final program output.
- **[WebGen-Agent](https://arxiv.org/abs/2509.22644)** — Website-generation agent combining screenshot appearance scores, GUI-agent functional feedback and backtracking.
- **[WebGen-Bench](https://arxiv.org/abs/2505.03733)** — Multi-file interactive website benchmark evaluated through web navigation and execution.
- **[Render Structure Uncertainty](https://dash.harvard.edu/entities/publication/d21284a4-94ab-4ddd-a95d-65f4efdb7337)** — Post-generation HTML repair that identifies uncertain DOM regions, renders local candidates and reranks repairs against a target screenshot.
- **[VinciCoder](https://arxiv.org/abs/2511.00391)** — Coarse-to-fine visual reinforcement learning for multimodal code generation where textual metrics can disagree with visual equivalence.
- **[VF-Coder](https://arxiv.org/abs/2604.19750)** · [code](https://github.com/leozhilin/VF_Coder) ![Star](https://img.shields.io/github/stars/leozhilin/VF_Coder.svg?style=social&label=Star) — Vision-feedback multi-agent GUI debugging system released with InteractGUI Bench and executable interaction checks.
- **[VibeVideoAgent](https://arxiv.org/abs/2611.34237)** · [code](https://github.com/Kling-Keye/VibeVideoAgent) ![Star](https://img.shields.io/github/stars/Kling-Keye/VibeVideoAgent.svg?style=social&label=Star) — Training-free MCP perceptual loop for code-driven video authoring, with staged previews, multimodal requirement checks and revision comparisons.

### Visual editing and source grounding

- **[Onlook](https://github.com/onlook-dev/onlook) ![Star](https://img.shields.io/github/stars/onlook-dev/onlook.svg?style=social&label=Star)** — Visual React/Tailwind editor that selects rendered DOM elements and writes visual edits back to source code.
- **[React Grab](https://github.com/aidenybai/react-grab) ![Star](https://img.shields.io/github/stars/aidenybai/react-grab.svg?style=social&label=Star)** — Selects a visible React element and returns component-stack and source-location context to a coding agent.
- **[stagewise](https://github.com/stagewise-io/stagewise) ![Star](https://img.shields.io/github/stars/stagewise-io/stagewise.svg?style=social&label=Star)** — Browser-connected coding environment that combines page inspection, console/debugger access and source edits.
- **[ui2code](https://github.com/zoewys/ui2code) ![Star](https://img.shields.io/github/stars/zoewys/ui2code.svg?style=social&label=Star)** — Codex plugin for selecting DOM elements, describing changes, capturing screenshots and iterating with visual comparison.
- **[Sketch-n-Sketch](https://github.com/ravichugh/sketch-n-sketch) ![Star](https://img.shields.io/github/stars/ravichugh/sketch-n-sketch.svg?style=social&label=Star)** — Bidirectional programming environment where direct-manipulation edits can update the generating source for SVG and HTML.
- **[Code Shaping](https://arxiv.org/abs/2502.03719)** — Research on direct visual manipulation and source-code changes for editable web artifacts.
- **[Code2UML](https://arxiv.org/abs/2605.24453)** — Multi-agent planner/analyzer/diagram/corrector workflow that generates UML views from code and dependency evidence.
- **[CodeLens](https://arxiv.org/abs/2307.14902)** — Visualizes code representations such as tokens, ASTs, data-flow graphs and control-flow graphs to support code understanding.

## 🧬 Graphics, SVG and Diagram Program Synthesis

- **[StarVector](https://arxiv.org/abs/2312.11556)** — Generates SVG code from images and text; introduces SVG-Bench across image-to-SVG, text-to-SVG and diagram generation.
- **[VCode / VCoder](https://arxiv.org/abs/2511.02778)** — Image-to-SVG benchmark and agentic framework using revision and visual tools for symbolic visual reasoning.
- **[TikZero](https://arxiv.org/abs/2503.11509)** — Zero-shot text-to-TikZ program synthesis using an image intermediate representation.
- **[Program Synthesis from Visual Specification](https://arxiv.org/abs/1806.00938)** — Synthesizes programs from user-drawn output specifications, optionally combined with an incomplete program.
- **[Visual Sketching](https://damorim.github.io/publications/damorim-etal-icsenier2020.pdf)** — Explores image-sketch-to-code synthesis in programming education.
- **[MaLiang-Harness](https://arxiv.org/abs/2609.34309)** — Revision-aware graphics generation around persistent executable programs, rendering and visual verification.
- **[PaperBanana](https://arxiv.org/abs/2601.23265)** · [code](https://github.com/dwzhu-pku/PaperBanana) ![Star](https://img.shields.io/github/stars/dwzhu-pku/PaperBanana.svg?style=social&label=Star) — Agentic pipeline for publication-ready methodology diagrams and statistical plots with retrieval, planning, rendering and self-critique.
- **[FigTree](https://arxiv.org/abs/2609.01006)** · [code](https://github.com/yepengliu/FigTree) ![Star](https://img.shields.io/github/stars/yepengliu/FigTree.svg?style=social&label=Star) — Recursively builds editable scientific figures as SVG programs and repairs rendered defects against their source statements.
- **[Hierarchical SVG Tokenization](https://arxiv.org/abs/2604.05072)** — Executable geometric-segment tokenization for scalable SVG generation that preserves structural validity.
- **[Symbolic Graphics Programming with LLMs](https://arxiv.org/abs/2509.05208)** — Reinforcement learning with verifiable and cross-modal rewards for SVG program synthesis.
- **[Awesome-Code2Video](https://github.com/zsyverse/awesome-code2video) ![Star](https://img.shields.io/github/stars/zsyverse/awesome-code2video.svg?style=social&label=Star)** — Cross-index of code-driven video and graphics systems, including image-to-renderable-code and diagram-generation benchmarks.

## 🗺️ Codebase Maps and Architecture Visualization

These tools turn source code, dependency data or a system description into navigable visual structure. They are useful for planning and review even when they do not generate application code.

- **[CodeGraph](https://github.com/longbowzz/CodeGraph) ![Star](https://img.shields.io/github/stars/longbowzz/CodeGraph.svg?style=social&label=Star)** — AI-agent-driven single-file HTML flowcharts, sequence diagrams and explainers with links back to source.
- **[SeeCode](https://github.com/Aryanutkarsh/seecode) ![Star](https://img.shields.io/github/stars/Aryanutkarsh/seecode.svg?style=social&label=Star)** — Generates animated, explorable architecture diagrams from JSON specs or repository scans; exports SVG/PNG/GIF/MP4.
- **[sketchi](https://github.com/shpitdev/sketchi) ![Star](https://img.shields.io/github/stars/shpitdev/sketchi.svg?style=social&label=Star)** — Excalidraw AI workflow that validates, lays out and renders typed diagrams such as flowcharts, architectures and wireframes.
- **[oxdraw](https://github.com/RohanAdwankar/oxdraw) ![Star](https://img.shields.io/github/stars/RohanAdwankar/oxdraw.svg?style=social&label=Star)** — Rust diagram-as-code tool with editable Mermaid-like documents and PNG/SVG export.
- **[StructoFox](https://github.com/StructoFox/StructoFox) ![Star](https://img.shields.io/github/stars/StructoFox/StructoFox.svg?style=social&label=Star)** — Converts flowcharts into Nassi–Shneiderman structures and code in multiple languages, with image/PDF export.
- **[Codesight](https://github.com/spirituslab/codesight) ![Star](https://img.shields.io/github/stars/spirituslab/codesight.svg?style=social&label=Star)** — Codebase visualization and navigation with a graph-oriented view of structure and relationships.
- **[dep-tree](https://github.com/gabotechs/dep-tree) ![Star](https://img.shields.io/github/stars/gabotechs/dep-tree.svg?style=social&label=Star)** — Generates dependency trees for repositories and packages.
- **[CodeCharta](https://github.com/MaibornWolff/codecharta) ![Star](https://img.shields.io/github/stars/MaibornWolff/codecharta.svg?style=social&label=Star)** — 3D software-architecture visualization using metrics such as size, complexity and hotspots.
- **[GraphMyCode](https://github.com/franciscovaleromartin/graphmycode) ![Star](https://img.shields.io/github/stars/franciscovaleromartin/graphmycode.svg?style=social&label=Star)** — Produces graph representations of code structure for exploration.
- **[CodeVerse](https://github.com/tedddby/CodeVerse) ![Star](https://img.shields.io/github/stars/tedddby/CodeVerse.svg?style=social&label=Star)** — Visualizes repositories as an interactive code landscape.
- **[CodeLandscapeViewer](https://github.com/glenwrhodes/CodeLandscapeViewer) ![Star](https://img.shields.io/github/stars/glenwrhodes/CodeLandscapeViewer.svg?style=social&label=Star)** — Interactive visual code-landscape viewer for exploring large source trees.
- **[codeGRAPH](https://github.com/kawish918/codeGRAPH) ![Star](https://img.shields.io/github/stars/kawish918/codeGRAPH.svg?style=social&label=Star)** — Graph-based code-relationship visualization.
- **[CodeMap](https://github.com/polprog-tech/CodeMap) ![Star](https://img.shields.io/github/stars/polprog-tech/CodeMap.svg?style=social&label=Star)** — Generates visual maps of project structure and dependencies.
- **[ProjectMind](https://github.com/Plaintext-Gmbh/projectmind) ![Star](https://img.shields.io/github/stars/Plaintext-Gmbh/projectmind.svg?style=social&label=Star)** — Creates project knowledge maps to help developers navigate unfamiliar codebases.
- **[RepoVerse](https://repoverse.online/)** — Hosted repository visualizer for browsing a GitHub project as an interactive graph.
- **[CodeLattice](https://github.com/aiulms/codelattice) ![Star](https://img.shields.io/github/stars/aiulms/codelattice.svg?style=social&label=Star)** — Rust code-graph analysis tool with a visual workspace and MCP integration for coding assistants.
- **[Astra Code Map](https://github.com/SourceAstra/astra-code-map) ![Star](https://img.shields.io/github/stars/SourceAstra/astra-code-map.svg?style=social&label=Star)** — SCIP/Tree-sitter-powered semantic code map and code-graph MCP server with a web dashboard.
- **[ArchViber](https://github.com/URaux/ArchViber) ![Star](https://img.shields.io/github/stars/URaux/ArchViber.svg?style=social&label=Star)** — Visual architecture editor with a canvas agent and build agent that generate code from architecture changes.
- **[archify](https://github.com/tt-a1i/archify) ![Star](https://img.shields.io/github/stars/tt-a1i/archify.svg?style=social&label=Star)** — Agent skill that turns a codebase, system description or plan into interactive architecture and workflow diagrams.
- **[drawio-skill](https://github.com/agents365-ai/drawio-skill) ![Star](https://img.shields.io/github/stars/agents365-ai/drawio-skill.svg?style=social&label=Star)** — Agent skill that converts code, infrastructure and API specifications into editable draw.io diagrams with incremental sync.
- **[SeeFlow](https://github.com/tuongaz/seeflow) ![Star](https://img.shields.io/github/stars/tuongaz/seeflow.svg?style=social&label=Star)** — Codebase and workflow visualization project for exploring system structure through generated diagrams.
- **[CodeBoarding](https://github.com/brianluby/codeboarding) ![Star](https://img.shields.io/github/stars/brianluby/codeboarding.svg?style=social&label=Star)** — Generates navigable architecture diagrams and component documentation from a codebase.
- **[arch-viewer](https://github.com/axumquant/arch-viewer) ![Star](https://img.shields.io/github/stars/axumquant/arch-viewer.svg?style=social&label=Star)** — Repository architecture viewer for inspecting relationships between modules and services.
- **[CodeAtlas](https://github.com/Time-Open-Source-Foundation/CodeAtlas) ![Star](https://img.shields.io/github/stars/Time-Open-Source-Foundation/CodeAtlas.svg?style=social&label=Star)** — Local codebase visualization and exploration workflow that can use Ollama-backed analysis.
- **[Gource](https://github.com/acaudwell/gource) ![Star](https://img.shields.io/github/stars/acaudwell/gource.svg?style=social&label=Star)** — Version-control history visualizer that renders repository activity as an animated tree.
- **[Sourcetrail](https://github.com/CoatiSoftware/Sourcetrail) ![Star](https://img.shields.io/github/stars/CoatiSoftware/Sourcetrail.svg?style=social&label=Star)** — Interactive source-code graph and symbol-navigation tool; the repository is archived but remains a useful reference implementation.
- **[CodeSee Maps](https://github.com/Codesee-io/docs-maps) ![Star](https://img.shields.io/github/stars/Codesee-io/docs-maps.svg?style=social&label=Star)** — Hosted codebase maps and dependency views for navigating software structure; this documentation repository is archived, so verify the current service before adoption.
- **[Arc](https://github.com/hudsonkit/arc) ![Star](https://img.shields.io/github/stars/hudsonkit/arc.svg?style=social&label=Star)** — Typed architecture diagrams with validation, layout, structural diffs, rendering, an editor and an MCP server.
- **[Diago](https://github.com/amirtaherkhani/diago) ![Star](https://img.shields.io/github/stars/amirtaherkhani/diago.svg?style=social&label=Star)** — Evidence-grounded architecture diagrams for Codex and Claude Code with deterministic renderers and standalone HTML.
- **[RepoMap](https://github.com/samkitk/repomap) ![Star](https://img.shields.io/github/stars/samkitk/repomap.svg?style=social&label=Star)** — Claude Code skill that turns a repository into a four-lane interactive HTML architecture map with provenance labels.
- **[project-map](https://github.com/perweum/project-map) ![Star](https://img.shields.io/github/stars/perweum/project-map.svg?style=social&label=Star)** — Interactive repository architecture map linking scripts, services, agents, people and outputs to source files.
- **[CodeFlow](https://github.com/braedonsaunders/codeflow) ![Star](https://img.shields.io/github/stars/braedonsaunders/codeflow.svg?style=social&label=Star)** — Interactive architecture map with dependency graphs, blast radius, ownership and security scans.
- **[CodeGraphContext](https://github.com/CodeGraphContext/CodeGraphContext) ![Star](https://img.shields.io/github/stars/CodeGraphContext/CodeGraphContext.svg?style=social&label=Star)** — MCP server that turns source code into a queryable graph of functions, classes, calls and imports.
- **[GitDiagram](https://github.com/CALEBKASENDA/Gitdiagram) ![Star](https://img.shields.io/github/stars/CALEBKASENDA/Gitdiagram.svg?style=social&label=Star)** — Generates interactive architecture diagrams for GitHub repositories with Mermaid export and clickable code links.
- **[Helix](https://github.com/mightbeanshuu/helix) ![Star](https://img.shields.io/github/stars/mightbeanshuu/helix.svg?style=social&label=Star)** — Interactive repository map covering architecture, dependencies, hotspots, contributors, evolution and AI tours.
- **[Code Compass](https://github.com/Gracy769/code_compass) ![Star](https://img.shields.io/github/stars/Gracy769/code_compass.svg?style=social&label=Star)** — AST/Tree-sitter analysis engine that emits self-contained HTML, SVG/Mermaid architecture maps and call graphs.
- **[Codebase Visualizer](https://github.com/1avishek/codebase-visualizer) ![Star](https://img.shields.io/github/stars/1avishek/codebase-visualizer.svg?style=social&label=Star)** — Local-first skill for evidence-backed HTML, Mermaid and JSON maps across application and infrastructure code.
- **[architecture-from-codebase](https://github.com/super-wisdom/architecture-from-codebase) ![Star](https://img.shields.io/github/stars/super-wisdom/architecture-from-codebase.svg?style=social&label=Star)** — Claude Code/Cowork skill that generates offline HTML with annotated SVG, sequence, ER and flow diagrams.
- **[repo-cartographer](https://github.com/builditwithgk/repo-cartographer) ![Star](https://img.shields.io/github/stars/builditwithgk/repo-cartographer.svg?style=social&label=Star)** — MCP, CLI and GitHub Action for deterministic repository facts, Mermaid/Graphviz diagrams and architecture rules.
- **[Code System Graph](https://github.com/dertin/code-system-graph) ![Star](https://img.shields.io/github/stars/dertin/code-system-graph.svg?style=social&label=Star)** — Local cross-repository code intelligence graph covering APIs, events, schemas, packages, databases and ownership.
- **[arch-diagram](https://github.com/noam812/arch-diagram) ![Star](https://img.shields.io/github/stars/noam812/arch-diagram.svg?style=social&label=Star)** — Interactive architecture diagram with drill-down to functions and workflow traces.
- **[repo-architecture-skill](https://github.com/JatinBhargava/repo-architecture-skill) ![Star](https://img.shields.io/github/stars/JatinBhargava/repo-architecture-skill.svg?style=social&label=Star)** — Agent skill that produces a one-file interactive system design page with source-linked flows, endpoints and tables.
- **[floorplan](https://github.com/haydenschmitty/floorplan) ![Star](https://img.shields.io/github/stars/haydenschmitty/floorplan.svg?style=social&label=Star)** — Claude/Codex workflow for interactive codebase maps across parts, files, endpoints, screens and requests.
- **[codebase-architect](https://github.com/schmalaa/codebase-architect) ![Star](https://img.shields.io/github/stars/schmalaa/codebase-architect.svg?style=social&label=Star)** — AI-explained draggable node-graph architecture pages from repositories.
- **[CodeScene](https://codescene.com/)** — Commercial behavioral-code analysis platform with visual views of hotspots, dependencies and knowledge distribution.

## 🧰 Open-Source Tools and Agent Skills

### Screenshot/design-to-code implementations

- **[screenshot-to-code](https://github.com/abi/screenshot-to-code) ![Star](https://img.shields.io/github/stars/abi/screenshot-to-code.svg?style=social&label=Star)** — Converts screenshots, mockups, Figma designs and recordings into HTML/Tailwind/React/Vue and supports browser preview.
- **[shot2code](https://github.com/ArasaniRohithReddy/shot2code) ![Star](https://img.shields.io/github/stars/ArasaniRohithReddy/shot2code.svg?style=social&label=Star)** — Local-first desktop app that accepts screenshots, recordings, public sites, Figma frames and repositories, then opens an editable project.
- **[s2c](https://github.com/7shep/screenshot-to-code) ![Star](https://img.shields.io/github/stars/7shep/screenshot-to-code.svg?style=social&label=Star)** — CLI implementation with analysis, component generation and visual-refinement passes.
- **[PixKoda/sketch-to-code](https://github.com/PixKoda/sketch-to-code) ![Star](https://img.shields.io/github/stars/PixKoda/sketch-to-code.svg?style=social&label=Star)** — Local-browser screenshot, sketch, Figma and recording to HTML/React/Vue workflow.
- **[Frameflow AI](https://github.com/Aaravkhanal/Frameflow-ai) ![Star](https://img.shields.io/github/stars/Aaravkhanal/Frameflow-ai.svg?style=social&label=Star)** — Screenshot-to-code prototype with a visual generation workflow.
- **[Image-to-code](https://github.com/lenixeduardo/Image-to-code) ![Star](https://img.shields.io/github/stars/lenixeduardo/Image-to-code.svg?style=social&label=Star)** — Agent skill for turning image references into frontend source.
- **[AfterPrompt](https://github.com/YTdou/AfterPrompt) ![Star](https://img.shields.io/github/stars/YTdou/AfterPrompt.svg?style=social&label=Star)** — Visual editor for iterating on AI-generated HTML/SVG artifacts.
- **[magebase/image-to-code-skill](https://github.com/magebase/image-to-code-skill) ![Star](https://img.shields.io/github/stars/magebase/image-to-code-skill.svg?style=social&label=Star)** — Image-to-code skill packaging for coding agents.
- **[OneWave screenshot-to-code skill](https://github.com/OneWave-AI/claude-skills/tree/main/screenshot-to-code) ![Star](https://img.shields.io/github/stars/OneWave-AI/claude-skills.svg?style=social&label=Star)** — Claude skill for screenshot-based frontend generation.
- **[draw-ui](https://github.com/oil-oil/draw-ui) ![Star](https://img.shields.io/github/stars/oil-oil/draw-ui.svg?style=social&label=Star)** — Codex/Claude skill that creates UI mockups from screenshots and reconstructs them as webpages.
- **[ScreenCoder implementation](https://github.com/leigest519/ScreenCoder) ![Star](https://img.shields.io/github/stars/leigest519/ScreenCoder.svg?style=social&label=Star)** — Screenshot-to-editable-HTML/CSS system with the ScreenBench dataset.
- **[OpenKombai](https://github.com/gojodennis/OpenKombai) ![Star](https://img.shields.io/github/stars/gojodennis/OpenKombai.svg?style=social&label=Star)** — Local screenshot/design-to-React and Tailwind workflow using Ollama-backed vision models.
- **[ai-app-cloner](https://github.com/Birkenpapier/ai-app-cloner) ![Star](https://img.shields.io/github/stars/Birkenpapier/ai-app-cloner.svg?style=social&label=Star)** — Screenshot-folder-to-Expo/React Native app workflow with navigation, design-system extraction and render-diff checks.
- **[Specra plugin](https://github.com/specra-tech/plugin) ![Star](https://img.shields.io/github/stars/specra-tech/plugin.svg?style=social&label=Star)** — Design-handoff plugin for UI implementation and refinement with local screenshot evaluation and source mapping.
- **[VibeAnnotator](https://github.com/IrMaho/vibe-annotator) ![Star](https://img.shields.io/github/stars/IrMaho/vibe-annotator.svg?style=social&label=Star)** — Screenshot annotation studio that exports labeled regions and spatial prompts for coding agents.
- **[Design Mode](https://github.com/SandeepBaskaran/design-mode) ![Star](https://img.shields.io/github/stars/SandeepBaskaran/design-mode.svg?style=social&label=Star)** — Browser extension that records visual DOM edits and sends source-mapped context to a coding agent.
- **[Buildev](https://github.com/bryfar/Buildev) ![Star](https://img.shields.io/github/stars/bryfar/Buildev.svg?style=social&label=Star)** — AI-native visual design-to-code workspace with a canvas, IDE, bidirectional code sync and framework exports.
- **[Open Design](https://github.com/RenderCoder/open-design-canvas) ![Star](https://img.shields.io/github/stars/RenderCoder/open-design-canvas.svg?style=social&label=Star)** — Local-first design canvas for agent-authored artifacts, rendering and visual self-critique.

### Render, inspect and visual feedback infrastructure

- **[Playwright MCP](https://github.com/microsoft/playwright-mcp) ![Star](https://img.shields.io/github/stars/microsoft/playwright-mcp.svg?style=social&label=Star)** — Browser interaction, accessibility snapshots and screenshots for agent workflows.
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp) ![Star](https://img.shields.io/github/stars/ChromeDevTools/chrome-devtools-mcp.svg?style=social&label=Star)** — Live Chrome screenshots, console/network/performance evidence and debugging actions.
- **[VibeVideoAgent](https://github.com/Kling-Keye/VibeVideoAgent) ![Star](https://img.shields.io/github/stars/Kling-Keye/VibeVideoAgent.svg?style=social&label=Star)** — MCP server that lets Claude Code and Codex inspect video drafts, check visual/audio requirements, compare revisions and run local media probes.
- **[AgentVision](https://github.com/amitpatole/agent-vision) ![Star](https://img.shields.io/github/stars/amitpatole/agent-vision.svg?style=social&label=Star)** — Render → see → report → fix → re-render → diff loop for coding agents.
- **[visualise](https://github.com/bentossell/visualise) ![Star](https://img.shields.io/github/stars/bentossell/visualise.svg?style=social&label=Star)** — Agent skill for rendering inline SVG diagrams, HTML widgets, charts and explainers.
- **[diagram-design-skill](https://github.com/luffy666code/diagram-design-skill) ![Star](https://img.shields.io/github/stars/luffy666code/diagram-design-skill.svg?style=social&label=Star)** — Agent skill that writes self-contained accessible HTML/SVG diagrams with optional validation.
- **[flow-diagram-skill](https://github.com/yokingma/flow-diagram-skill) ![Star](https://img.shields.io/github/stars/yokingma/flow-diagram-skill.svg?style=social&label=Star)** — Reusable agent skill for editable static or animated system/process diagrams with export.
- **[OpenGenerativeUI](https://github.com/choyunsung/OpenGenerativeUI) ![Star](https://img.shields.io/github/stars/choyunsung/OpenGenerativeUI.svg?style=social&label=Star)** — Live sandboxed visual outputs for agents using CopilotKit and LangGraph.
- **[AIPris/code-to-diagram](https://github.com/AIPris/code-to-diagram) ![Star](https://img.shields.io/github/stars/AIPris/code-to-diagram.svg?style=social&label=Star)** — Converts code or Mermaid descriptions into editable draw.io diagrams and PNG output.
- **[swark](https://github.com/swark-io/swark) ![Star](https://img.shields.io/github/stars/swark-io/swark.svg?style=social&label=Star)** — VS Code extension that uses an LLM to generate architecture diagrams from a codebase.
- **[Builder visual-plan skill](https://github.com/BuilderIO/skills/tree/main/skills/visual-plan) ![Star](https://img.shields.io/github/stars/BuilderIO/skills.svg?style=social&label=Star)** — Agent skill for producing a visual plan before implementation, keeping architecture decisions inspectable.
- **[Design Diagrams](https://github.com/FlyAIBox/design-diagrams) ![Star](https://img.shields.io/github/stars/FlyAIBox/design-diagrams.svg?style=social&label=Star)** — Evidence-grounded agent skill that emits editable SVG plus high-resolution PNG diagrams from code, documents or screenshots.
- **[herdr-diagrams](https://github.com/jellespijker/herdr-diagrams) ![Star](https://img.shields.io/github/stars/jellespijker/herdr-diagrams.svg?style=social&label=Star)** — Agent diagram viewer that renders Mermaid, PlantUML, Structurizr, D2 and Graphviz beside the coding session.
- **[AgentDraw](https://github.com/agentdraw/agentdraw) ![Star](https://img.shields.io/github/stars/agentdraw/agentdraw.svg?style=social&label=Star)** — Local-first editable whiteboard that converts agent-authored SVG or Mermaid into themed boards and exports.
- **[cc-blender-skill](https://github.com/RobLe3/cc-blender-skill) ![Star](https://img.shields.io/github/stars/RobLe3/cc-blender-skill.svg?style=social&label=Star)** — Portable coding-agent skills for Blender modeling, materials, lighting, cameras, rendering and export.
- **[Echarts-AI-Skill](https://github.com/davaded/Echarts-AI-Skill) ![Star](https://img.shields.io/github/stars/davaded/Echarts-AI-Skill.svg?style=social&label=Star)** — Deterministic chart recommendation and ECharts HTML/SVG export workflow for agents.
- **[mcp-visual-chart](https://github.com/standby/mcp-visual-chart) ![Star](https://img.shields.io/github/stars/standby/mcp-visual-chart.svg?style=social&label=Star)** — MCP server that renders Chart.js charts to PNG or SVG without a browser.
- **[Shotback](https://github.com/DCCA/shotback) ![Star](https://img.shields.io/github/stars/DCCA/shotback.svg?style=social&label=Star)** — Screenshot review and annotation extension that packages structured visual feedback for coding agents.
- **[screenshot-feedback-hook-mcp](https://github.com/lkh081231/screenshot-feedback-hook-mcp) ![Star](https://img.shields.io/github/stars/lkh081231/screenshot-feedback-hook-mcp.svg?style=social&label=Star)** — MCP server and Claude Code hook for screenshot-based visual feedback.
- **[visual-annotator](https://github.com/wernerstrauch/visual-annotator) ![Star](https://img.shields.io/github/stars/wernerstrauch/visual-annotator.svg?style=social&label=Star)** — Chrome extension for annotating pages, capturing screenshots and copying structured feedback for agents.
- **[visual-inspector-mcp](https://github.com/MatinMHF/visual-inspector-mcp) ![Star](https://img.shields.io/github/stars/MatinMHF/visual-inspector-mcp.svg?style=social&label=Star)** — Persistent headless Chromium MCP server for navigation, interaction, screenshots and console inspection.
- **[agent-browser](https://github.com/MoritzV42/agent-browser) ![Star](https://img.shields.io/github/stars/MoritzV42/agent-browser.svg?style=social&label=Star)** — Browser-control bridge for coding agents that need real Chrome interaction and visual evidence.

## 📏 Benchmarks, Datasets and Evaluation

- **[DesignBench](https://arxiv.org/abs/2506.06251)** — Generation, instruction-driven editing and visual-issue repair across React, Vue, Angular and HTML/CSS.
- **[1D-Bench](https://arxiv.org/abs/2602.18548)** — Multi-round React component editing with reference renders, potentially defective design intermediates and execution feedback.
- **[LiveWorkspace](https://arxiv.org/abs/2611.12112)** — Persistent shared visual state and structured diffs for screenshot-conditioned code repair.
- **[ScreenBench](https://huggingface.co/datasets/Leigest/ScreenCoder)** — Screenshot/HTML pairs used by the ScreenCoder implementation for visual-to-code evaluation.
- **[VisPlotBench](https://tiger-ai-lab.github.io/VisCoder2/)** — Multi-language visualization-coding benchmark spanning Python, SVG, Vega-Lite, LaTeX, LilyPond, Asymptote, Mermaid and HTML.
- **[vTikZ](https://arxiv.org/abs/2505.04670)** — Benchmark for visual understanding and program generation in TikZ.
- **[VisCodeBench](https://arxiv.org/abs/2611.02353)** — Text-to-visualization coding benchmark with executable rendering as part of evaluation.
- **[VectorGym](https://arxiv.org/abs/2603.29852)** · [dataset](https://huggingface.co/datasets/ServiceNow/VectorGym) — Expert-authored benchmark for Sketch2SVG, SVG editing, Text2SVG and SVG captioning.
- **[InteractGUI Bench](https://github.com/leozhilin/VF_Coder) ![Star](https://img.shields.io/github/stars/leozhilin/VF_Coder.svg?style=social&label=Star)** — 984 desktop GUI tasks pairing screenshots with instructions and executable interaction and visual assertions.
- **[3DCodeBench](https://arxiv.org/abs/2606.01057)** — Benchmark and agent arena for procedural 3D generation through executable code.
- **[LEGO-Anything](https://arxiv.org/abs/2609.36380)** — Image-to-code Blender scene reconstruction with iterative execution, rendering and visual inspection.
- **[Code4Scene](https://arxiv.org/abs/2609.36777)** — Benchmark for coding agents that construct and edit Unreal Engine scenes with executable 3D artifacts.
- **[Frontier3DBench](https://arxiv.org/abs/2611.09017)** — 3D generation benchmark spanning objects, scenes and interactive worlds with appearance, structure and behavior evaluation.
- **[IChart2Code](https://arxiv.org/abs/2609.32413)** — Interactive chart code benchmark with browser execution and visual, data and interaction scores.
- **[VegaChat](https://arxiv.org/abs/2601.15385)** · [artifacts](https://zenodo.org/records/17062309) — NL2VIS framework with deterministic specification scores and image-based visual scores.
- **[VibeVideoBench](https://arxiv.org/abs/2610.35864)** · [project](https://vibevideobench.github.io/) · [dataset](https://huggingface.co/datasets/diaomuxi/vibevideobench) · [code](https://github.com/vibevideobench/vibevideobench) ![Star](https://img.shields.io/github/stars/vibevideobench/vibevideobench.svg?style=social&label=Star) — 239-task code-driven video benchmark with requirement-linked checks and multimodal quality rubrics; evaluation code is Apache-2.0 and task data CC BY-NC-SA 4.0.
- **[RealChart2Code](https://github.com/Speakn0w/RealChart2Code) ![Star](https://img.shields.io/github/stars/Speakn0w/RealChart2Code.svg?style=social&label=Star)** — Real-world chart replication, reproduction and refinement benchmark across seven chart categories and five libraries.
- **[Chart2Code-Benchmark](https://github.com/CSU-JPG/Chart2Code) ![Star](https://img.shields.io/github/stars/CSU-JPG/Chart2Code.svg?style=social&label=Star)** — Hierarchical benchmark for chart reproduction, editing and long-table-to-chart generation.
- **[UIBenchKit](https://github.com/chinh02/UIBenchKit) ![Star](https://img.shields.io/github/stars/chinh02/UIBenchKit.svg?style=social&label=Star)** · [project](https://uibenchkit.com/) — Design-to-code evaluation toolkit with Playwright rendering, CLIP, code similarity and block-level visual metrics.
- **[WebUIBench](https://aclanthology.org/2025.findings-acl.815.pdf)** · [project](https://mail-tele-ai.github.io/projects/WebUIBench/index.html) — WebUI perception, HTML programming and screenshot-to-code benchmark with open webpage, image and QA data.
- **[screenshotbench](https://github.com/Dan-Cleary/screenshotbench) ![Star](https://img.shields.io/github/stars/Dan-Cleary/screenshotbench.svg?style=social&label=Star)** — Cursor SDK benchmark for screenshot-to-React generation with sandbox rendering and rubric-based visual judging.
- **[LIDA](https://aclanthology.org/2023.acl-demo.11/)** — Automated visualization generation from data using natural-language goals, code generation and visual recommendation.
- **[Plots Made Quickly / NL2VIS](https://aclanthology.org/2024.lrec-main.1119/)** — Natural-language-to-visualization generation and evaluation with executable plotting code.

### Embodied visual coding and simulation

- **[RoboUniverse-10K](https://arxiv.org/abs/2611.31002)** · [project](https://lab.einsia.ai/) · [evaluation code](https://github.com/Einsia/RoboUniverse-10K) ![Star](https://img.shields.io/github/stars/Einsia/RoboUniverse-10K.svg?style=social&label=Star) · [dataset](https://huggingface.co/datasets/Einsia/RoboUniverse-10K) · [model](https://huggingface.co/Einsia/RoboUniverse-35B-A3B) — Real-to-sim benchmark with 10,807 resettable physics environments for coding agents that control robots through executable programs; includes a 500-task held-out evaluation. The evaluation code is Apache-2.0.

### Generative rendering and world-model benchmarks

- **[PROWBench](https://arxiv.org/abs/2610.02205)** — Tests whether video models render what an upstream program specifies, separating specification adherence from visual quality.
- **[WorldDraft](https://arxiv.org/abs/2611.16217)** — Evaluates whether code-built world drafts can be faithfully rendered by video models across a set of simulated worlds.
- **[VibePrevisBench](https://arxiv.org/abs/2611.15789)** — Benchmarks coding agents that construct executable 4D Blender scenes from briefs, references and opening frames.
- **[Code2Video-Compass](https://arxiv.org/abs/2610.28416)** — Comprehensive benchmark for code-based video generation across text-to-video, image-to-video and video-to-video settings.
- **[4DCodeBench](https://arxiv.org/abs/2610.03715)** — Evaluates agents on inverse graphics and dynamic-scene reconstruction through executable code.
- **[BVB](https://arxiv.org/abs/2609.15478)** — Benchmarks agentic video understanding through programmatic reconstruction in Blender.
- **[BlenderWorld](https://arxiv.org/abs/2610.23986)** — Evaluates visual agents that create 3D Blender scenes from real-world references.
- **[PhySimCode](https://arxiv.org/abs/2610.15722)** — Benchmark and evaluation method for physics video-to-code generation.
- **[CodeActionBench](https://arxiv.org/abs/2609.33807)** — Evaluates agentic code-as-policy for embodied manipulation.
- **[ProxyGenBench](https://arxiv.org/abs/2611.34457)** — Measures proxy-guided video rendering through structured inputs and stage-specific checklists.

## 📰 Articles, Surveys and Cross-lists

- **[GenRender Hub](https://genrender-hub.github.io/)** · [survey repository](https://github.com/GenRender-Hub/Awesome-Generative-Renderers) ![Star](https://img.shields.io/github/stars/GenRender-Hub/Awesome-Generative-Renderers.svg?style=social&label=Star) — Living survey of video models as generative renderers, with 347 cited works, 72 systems and a machine-readable catalog.
- **[Agentic Visual Generation](https://arxiv.org/abs/2609.06758)** — Frames visual generation as agentic control over planning, tools, rendering and iterative verification.
- **[Video Generation Meets Agent Harness](https://arxiv.org/abs/2610.40191)** — Surveys agentic video generation, agentic world modeling and recursive self-improvement loops.
- **[Agentic World Modeling](https://arxiv.org/abs/2604.22748)** — Organizes world modeling around foundations, capabilities, laws, tool use and agentic interaction.
- **[World Action Models: A Survey](https://arxiv.org/abs/2606.20781)** — Surveys action-conditioned world models that connect visual simulation with executable decisions.
- **[3D and 4D World Modeling: A Survey](https://arxiv.org/abs/2509.07996)** — Reviews explicit 3D/4D representations, dynamics, rendering and interactive world generation.
- **[From Pixels to States](https://arxiv.org/abs/2607.14076)** — Reframes interactive world models as game engines with explicit state, rules and controllable transitions.
- **[Code as Worlds](https://arxiv.org/abs/2608.27549)** — Studies agentic discovery of executable world representations for physical reasoning.
- **[NEWTON](https://arxiv.org/abs/2605.18396)** — Agentic planning for physically grounded video generation with executable simulation and visual feedback.
- **[VOL-Agent](https://arxiv.org/abs/2611.23950)** — Programs films through a video orchestration language and an agentic production system.
- **[Coda-DaVinci](https://arxiv.org/abs/2611.26595)** — Reimagines video generation around code-to-video planning and rendering.
- **[PhysOPSD](https://arxiv.org/abs/2611.12411)** — Uses code as privileged structure for physically plausible video generation.
- **[MeshAxiom](https://arxiv.org/abs/2611.36484)** — Agent-native 3D foundation stack for programmable worlds and structured scene control.
- **[ChronoAgentic](https://arxiv.org/abs/2605.14398)** — Code-based multi-agent world simulator for constructing physically grounded simulations.
- **[A Survey of Image-to-Code Generation for Software Engineering](https://arxiv.org/abs/2611.18575)** — Broad survey covering UI/front-end code, diagram-to-code, visual repair and visual testing code.
- **[Beyond NL2Code](https://arxiv.org/abs/2606.15932)** — Multimodal code-intelligence survey with sections on UI generation, scientific visualization and structured graphics.
- **[Awesome Visual Coding](https://github.com/kissshhot/Awesome-Visual-Coding) ![Star](https://img.shields.io/github/stars/kissshhot/Awesome-Visual-Coding.svg?style=social&label=Star)** — Source-audited research catalog focused on visual inputs, UI reconstruction, visual editing and render feedback.
- **[Awesome-Code2Video](https://github.com/zsyverse/awesome-code2video) ![Star](https://img.shields.io/github/stars/zsyverse/awesome-code2video.svg?style=social&label=Star)** — Cross-list for code-driven video, rendering programs and visual-generation benchmarks.
- **[Hugging Face WebSight article](https://huggingface.co/blog/websight)** — First-party overview of the WebSight screenshot/HTML dataset and Sightseer training setup.
- **[VS Code Copilot visual context](https://code.visualstudio.com/docs/chat/copilot-chat-context)** — Official documentation for using screenshots, sketches and browser context when asking Copilot to modify code.
- **[GitHub Copilot MCP documentation](https://docs.github.com/en/copilot/concepts/customizations/mcp)** — Official documentation for Playwright-backed browser interaction, page inspection and screenshots in Copilot agent workflows.
- **[Figma2Code (Chinese-language paper)](https://www.jcad.cn/cn/article/pdf/preview/10.3724/SP.J.1089.2023-00336.pdf)** — Research article describing metadata cleanup, component recognition and template-based code generation from Figma designs.
- **[image2code (Chinese-language paper)](https://xblk.ecnu.edu.cn/CN/10.3969/j.issn.1000-5641.2023.05.009)** — UI-image-to-web-frontend-code generation using a Swin Transformer encoder–decoder.

## Reading routes

- **Screenshot → page:** pix2code → WebSight/WebCode2M → Design2Code → DCGen → ScreenCoder → UI2Code^N → UniCoder / UI2App / VisRefiner.
- **Design workflow:** Figma2Code → DesignCoder → Widget2Code → Figma Make / Stitch / Builder / Anima.
- **Planning and architecture:** Mermaid / D2 / Graphviz → diagram-design / Arc / Diago → RepoMap / CodeLattice / Astra Code Map / ArchViber.
- **Code → visual artifact:** Vega-Lite / ECharts → Manim / Motion Canvas / Remotion → GenClaw / MaLiang-Harness.
- **Build a render loop:** Playwright MCP or Chrome DevTools MCP → AgentVision / Shotback / VF-Coder → RefCraft / Vision2Web / WebGen-V Bench.
- **Study the field:** start with the [Image-to-Code survey](https://arxiv.org/abs/2611.18575), then read the primary paper and implementation for the task you care about.

## Scope Boundaries

This list separates seven roles: Products are usable systems; Code → Visual Rendering starts from source or a declarative spec; Visual → Code starts from an image, design, video or visual widget; Single Image → 3D produces object assets or scene representations; Planning, Editing and Feedback closes the render-and-revise loop; Codebase Maps explain source structure; Benchmarks and datasets evaluate one or more of these roles. A project may appear in a product shortlist and one topical section when those entries answer different discovery questions.

This list does not claim to cover every visualization library, no-code builder, GUI agent, CAD system, game engine, or text-only coding assistant. A project is included when the visual artifact is part of the code-generation, code-editing, code-planning, rendering, inspection or evaluation loop. Product descriptions reflect official documentation and may lag current releases.
