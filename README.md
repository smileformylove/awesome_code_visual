<a name="readme-top"></a>

<h1 align="center">🎨 Awesome Code Visual</h1>

<p align="center">
    A curated map of code ↔ visual systems: rendering, visual-to-code generation, visual planning, code maps, render-and-refine loops, and the products around them.
</p>

<p align="center">
   👀 <b>Open-source</b> resources are marked in bold and linked to their source repositories.
</p>

<p align="center">
   <a href="https://github.com/sindresorhus/awesome"><img src="https://awesome.re/badge.svg" alt="Awesome"></a>
   <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen.svg" alt="PRs Welcome"></a>
   <a href="https://github.com/smileformylove/awesome_code_visual"><img src="https://img.shields.io/github/last-commit/smileformylove/awesome_code_visual" alt="Last Commit"></a>
   <a href="docs/VALIDATION.md"><img src="https://img.shields.io/badge/links-241%20checked-blue.svg" alt="Links checked"></a>
</p>

---

### 🧭 Start Here

| If you want to… | Jump to |
|---|---|
| Turn a screenshot or mockup into frontend code | [🖼️ Visual → Code Research](#-visual--code-research) · [💿 Products](#-products) |
| Plan a UI generation or architecture workflow | [🧩 Visual Planning](#-visual-planning-editing-and-feedback) · [🗺️ Codebase Maps](#-codebase-maps-and-architecture-visualization) |
| Render code as diagrams, charts, animation or 3D | [🎨 Code → Visual Rendering](#-code--visual-rendering) · [🧬 Graphics Synthesis](#-graphics-svg-and-diagram-program-synthesis) |
| Build a render-and-refine coding loop | [🧪 Visual Planning](#-visual-planning-editing-and-feedback) · [📏 Benchmarks](#-benchmarks-datasets-and-evaluation) |
| Compare open-source and hosted tools | [💿 Products](#-products) |
| Get oriented in the research | [📚 Surveys and Articles](#-articles-surveys-and-cross-lists) · [📏 Benchmarks](#-benchmarks-datasets-and-evaluation) |

<details>
  <summary>📋 <b>How this list is curated</b></summary>

  - Open-source Products are ordered by current GitHub star count. The live star badge is the current signal; ordering is not a quality ranking or endorsement.
  - Projects with fewer than 100 stars are placed in a collapsed <b>Emerging projects</b> section. The Products block is a curated shortlist; topical sections contain additional tools and references.
  - <b>Bold</b> marks open-source resources with a public repository.
  - Descriptions are factual and concise; primary paper, repository, documentation or first-party product sources are preferred.
  - Visual fidelity, rendering success, interaction correctness and code quality are separate outcomes.
  - Archived projects are moved to <a href="#archival">Archival</a> with a neutral status label.
  - Links were checked with <code>python scripts/check_links.py README.md</code> on 2026-11-28; see the <a href="docs/VALIDATION.md">validation report</a>.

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

4. **[archify](https://github.com/tt-a1i/archify)**
     ![Star](https://img.shields.io/github/stars/tt-a1i/archify.svg?style=social&label=Star)
     [[code](https://github.com/tt-a1i/archify)]
     _Agent skill that turns a codebase, system description or plan into interactive architecture and workflow diagrams._

5. **[Mermaid](https://mermaid.js.org/)**
     ![Star](https://img.shields.io/github/stars/mermaid-js/mermaid.svg?style=social&label=Star)
     [[code](https://github.com/mermaid-js/mermaid)] [[docs](https://mermaid.js.org/intro/)]
     _Text-based diagram language for flowcharts, sequence diagrams, state diagrams and architecture views._

6. **[screenshot-to-code](https://github.com/abi/screenshot-to-code)**
     ![Star](https://img.shields.io/github/stars/abi/screenshot-to-code.svg?style=social&label=Star)
     [[code](https://github.com/abi/screenshot-to-code)]
     _Converts screenshots, mockups, Figma designs and recordings into frontend code with browser preview._

7. **[Remotion](https://www.remotion.dev/)**
     ![Star](https://img.shields.io/github/stars/remotion-dev/remotion.svg?style=social&label=Star)
     [[code](https://github.com/remotion-dev/remotion)] [[docs](https://www.remotion.dev/docs)]
     _React-based video framework that renders compositions from code and data._

8. **[Apache ECharts](https://echarts.apache.org/)**
     ![Star](https://img.shields.io/github/stars/apache/echarts.svg?style=social&label=Star)
     [[code](https://github.com/apache/echarts)] [[docs](https://echarts.apache.org/en/index.html)]
     _Declarative browser charting library with interactive SVG and Canvas rendering._

9. **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)**
     ![Star](https://img.shields.io/github/stars/ChromeDevTools/chrome-devtools-mcp.svg?style=social&label=Star)
     [[code](https://github.com/ChromeDevTools/chrome-devtools-mcp)]
     _Live Chrome screenshots, console/network/performance evidence and debugging actions for coding agents._

10. **[tldraw](https://tldraw.dev/)**
      ![Star](https://img.shields.io/github/stars/tldraw/tldraw.svg?style=social&label=Star)
      [[code](https://github.com/tldraw/tldraw)] [[docs](https://tldraw.dev/docs)]
      _Infinite-canvas SDK for collaborative, programmable whiteboards and diagram editors._

11. **[PixiJS](https://pixijs.com/)**
      ![Star](https://img.shields.io/github/stars/pixijs/pixijs.svg?style=social&label=Star)
      [[code](https://github.com/pixijs/pixijs)] [[docs](https://pixijs.com/8.x/guides)]
      _High-performance 2D rendering engine for interactive graphics._

12. **[Manim Community](https://www.manim.community/)**
      ![Star](https://img.shields.io/github/stars/ManimCommunity/manim.svg?style=social&label=Star)
      [[code](https://github.com/ManimCommunity/manim)] [[docs](https://docs.manim.community/)]
      _Python engine for programmatic mathematical animations and explanatory scenes._

13. **[Playwright MCP](https://github.com/microsoft/playwright-mcp)**
      ![Star](https://img.shields.io/github/stars/microsoft/playwright-mcp.svg?style=social&label=Star)
      [[code](https://github.com/microsoft/playwright-mcp)]
      _Browser interaction, accessibility snapshots and screenshots for coding-agent render loops._

14. **[React Flow](https://reactflow.dev/)**
      ![Star](https://img.shields.io/github/stars/xyflow/xyflow.svg?style=social&label=Star)
      [[code](https://github.com/xyflow/xyflow)] [[docs](https://reactflow.dev/learn)]
      _React component library for node-based editors, workflow builders and interactive diagrams._

15. **[CopilotKit](https://github.com/CopilotKit/CopilotKit)**
      ![Star](https://img.shields.io/github/stars/CopilotKit/CopilotKit.svg?style=social&label=Star)
      [[code](https://github.com/CopilotKit/CopilotKit)]
      _React framework for agentic and generative UI, including components that render model-produced UI states._

16. **[Onlook](https://github.com/onlook-dev/onlook)**
      ![Star](https://img.shields.io/github/stars/onlook-dev/onlook.svg?style=social&label=Star)
      [[code](https://github.com/onlook-dev/onlook)]
      _Visual React/Tailwind editor that writes rendered DOM edits back to source code._

17. **[D2](https://d2lang.com/)**
      ![Star](https://img.shields.io/github/stars/terrastruct/d2.svg?style=social&label=Star)
      [[code](https://github.com/terrastruct/d2)] [[docs](https://d2lang.com/tour/intro/)]
      _Diagram scripting language with layout engines, themes, animation and SVG/PNG output._

18. **[p5.js](https://p5js.org/)**
      ![Star](https://img.shields.io/github/stars/processing/p5.js.svg?style=social&label=Star)
      [[code](https://github.com/processing/p5.js)] [[docs](https://p5js.org/reference/)]
      _JavaScript creative-coding library for interactive graphics, animation and audiovisual sketches._

19. **[Node-RED](https://nodered.org/)**
      ![Star](https://img.shields.io/github/stars/node-red/node-red.svg?style=social&label=Star)
      [[code](https://github.com/node-red/node-red)] [[docs](https://nodered.org/docs/)]
      _Flow-based programming tool for wiring events, APIs and devices through a browser editor._

20. **[Rough.js](https://github.com/rough-stuff/rough)**
      ![Star](https://img.shields.io/github/stars/rough-stuff/rough.svg?style=social&label=Star)
      [[code](https://github.com/rough-stuff/rough)]
      _SVG and Canvas primitives rendered with a hand-drawn aesthetic._

21. **[Motion Canvas](https://motioncanvas.io/)**
      ![Star](https://img.shields.io/github/stars/motion-canvas/motion-canvas.svg?style=social&label=Star)
      [[code](https://github.com/motion-canvas/motion-canvas)] [[docs](https://motioncanvas.io/docs/)]
      _TypeScript library and editor for code-driven 2D animation with live preview._

22. **[Blockly](https://developers.google.com/blockly)**
      ![Star](https://img.shields.io/github/stars/google/blockly.svg?style=social&label=Star)
      [[code](https://github.com/google/blockly)] [[docs](https://developers.google.com/blockly)]
      _Toolkit for building block-based programming editors that generate source code._

23. **[PlantUML](https://plantuml.com/)**
      ![Star](https://img.shields.io/github/stars/plantuml/plantuml.svg?style=social&label=Star)
      [[code](https://github.com/plantuml/plantuml)] [[docs](https://plantuml.com/guide)]
      _Text-based UML and diagram language with command-line and server renderers._

24. **[Gource](https://github.com/acaudwell/gource)**
      ![Star](https://img.shields.io/github/stars/acaudwell/gource.svg?style=social&label=Star)
      [[code](https://github.com/acaudwell/gource)]
      _Version-control history visualizer that renders repository activity as an animated tree._

25. **[Vega](https://vega.github.io/vega/)**
      ![Star](https://img.shields.io/github/stars/vega/vega.svg?style=social&label=Star)
      [[code](https://github.com/vega/vega)] [[docs](https://vega.github.io/vega/)]
      _Declarative JSON grammar that compiles data and interaction specifications into visual scenes._

26. **[SVG.js](https://svgjs.dev/)**
      ![Star](https://img.shields.io/github/stars/svgdotjs/svg.js.svg?style=social&label=Star)
      [[code](https://github.com/svgdotjs/svg.js)]
      _JavaScript library for manipulating and animating SVG._

27. **[React Grab](https://github.com/aidenybai/react-grab)**
      ![Star](https://img.shields.io/github/stars/aidenybai/react-grab.svg?style=social&label=Star)
      [[code](https://github.com/aidenybai/react-grab)]
      _Selects a visible React element and returns source-location context to a coding agent._

28. **[stagewise](https://github.com/stagewise-io/stagewise)**
      ![Star](https://img.shields.io/github/stars/stagewise-io/stagewise.svg?style=social&label=Star)
      [[code](https://github.com/stagewise-io/stagewise)]
      _Browser-connected coding environment combining page inspection, debugging and source edits._

29. **[draw-ui](https://github.com/oil-oil/draw-ui)**
      ![Star](https://img.shields.io/github/stars/oil-oil/draw-ui.svg?style=social&label=Star)
      [[code](https://github.com/oil-oil/draw-ui)]
      _Codex/Claude skill for reconstructing webpages from UI references._

30. **[visualise](https://github.com/bentossell/visualise)**
      ![Star](https://img.shields.io/github/stars/bentossell/visualise.svg?style=social&label=Star)
      [[code](https://github.com/bentossell/visualise)]
      _Agent skill for rendering inline SVG diagrams, HTML widgets, charts and explainers._

<details>
  <summary>🌱 <b>Emerging projects</b> — smaller or newer open-source projects (click to expand)</summary>

31. **[AgentVision](https://github.com/amitpatole/agent-vision)**
      ![Star](https://img.shields.io/github/stars/amitpatole/agent-vision.svg?style=social&label=Star)
      [[code](https://github.com/amitpatole/agent-vision)]
      _Render → see → report → fix → re-render → diff loop for coding agents._

32. **[flow-diagram-skill](https://github.com/yokingma/flow-diagram-skill)**
      ![Star](https://img.shields.io/github/stars/yokingma/flow-diagram-skill.svg?style=social&label=Star)
      [[code](https://github.com/yokingma/flow-diagram-skill)]
      _Agent skill for editable static or animated system and process diagrams._

33. **[ui2code](https://github.com/zoewys/ui2code)**
      ![Star](https://img.shields.io/github/stars/zoewys/ui2code.svg?style=social&label=Star)
      [[code](https://github.com/zoewys/ui2code)]
      _Codex plugin for selecting DOM elements and iterating with screenshot comparison._

34. **[AfterPrompt](https://github.com/YTdou/AfterPrompt)**
      ![Star](https://img.shields.io/github/stars/YTdou/AfterPrompt.svg?style=social&label=Star)
      [[code](https://github.com/YTdou/AfterPrompt)]
      _Visual editor for iterating on AI-generated HTML/SVG artifacts._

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

### Archival

- **[Sourcetrail](https://github.com/CoatiSoftware/Sourcetrail)** — Archived interactive source-code graph and symbol-navigation tool.
- **[CodeSee Maps documentation](https://github.com/Codesee-io/docs-maps)** — Archived documentation repository for a hosted codebase-mapping service.

## 🎨 Code → Visual Rendering

These projects treat source code or a declarative specification as the visual source of truth.

### Diagram-as-code and structured graphics

- **[Mermaid](https://github.com/mermaid-js/mermaid)** **OSS** — Markdown-inspired syntax for flowcharts, sequence diagrams, state diagrams, architecture diagrams and more; renders in browsers and documentation systems.
- **[PlantUML](https://github.com/plantuml/plantuml)** **OSS** — Text-based UML and diagram language with command-line and server renderers.
- **[Graphviz](https://graphviz.org/)** **OSS** — Graph description language and layout/rendering tools for dependency, network and graph diagrams; source: [repository](https://gitlab.com/graphviz/graphviz).
- **[D2](https://github.com/terrastruct/d2)** **OSS** — Diagram scripting language with a compiler, layout engines, themes, animation and SVG/PNG output.
- **[Excalidraw](https://github.com/excalidraw/excalidraw)** **OSS** — Hand-drawn-style canvas with a serializable scene format and embeddable React components.
- **[tldraw](https://github.com/tldraw/tldraw)** **OSS** — Infinite canvas SDK for building collaborative, programmable whiteboards and diagram editors.
- **[React Flow](https://github.com/xyflow/xyflow)** **OSS** — React component library for node-based editors, workflow builders and interactive diagrams.
- **[Rough.js](https://github.com/rough-stuff/rough)** **OSS** — SVG and Canvas primitives rendered with a hand-drawn aesthetic, useful for explainers and sketch-style diagrams.
- **[SVG.js](https://github.com/svgdotjs/svg.js)** **OSS** — Lightweight JavaScript library for manipulating and animating SVG.
- **[Vega](https://github.com/vega/vega) / [Vega-Lite](https://github.com/vega/vega-lite)** **OSS** — Declarative JSON grammars that compile data and interaction specifications into SVG, Canvas or scene graphs.
- **[Observable Plot](https://github.com/observablehq/plot)** **OSS** — Concise JavaScript grammar for exploratory data visualizations rendered as SVG.
- **[Apache ECharts](https://github.com/apache/echarts)** **OSS** — Browser charting library with interactive SVG/Canvas rendering and a declarative option model.
- **[OpenPlotAgent](https://github.com/plll4zzx/open-plot-agent)** **OSS** — Conversational plotting workflow that generates scripts, renders SVG and lets users edit chart properties through the visual output.
- **[vivid-figures-skill](https://github.com/SillyRoot/vivid-figures-skill)** **OSS** — Agent skill for producing publication-oriented charts together with editable plotting source.

### Code-driven animation, video and 3D

- **[Manim Community](https://github.com/ManimCommunity/manim)** **OSS** — Python engine for programmatic mathematical animations and explanatory scenes.
- **[Motion Canvas](https://github.com/motion-canvas/motion-canvas)** **OSS** — TypeScript library and editor for code-driven 2D animations with live preview.
- **[Remotion](https://github.com/remotion-dev/remotion)** **OSS** — React-based video creation framework that renders compositions from code and data.
- **[p5.js](https://github.com/processing/p5.js)** **OSS** — JavaScript creative-coding library for interactive 2D graphics, animation and audiovisual sketches.
- **[Three.js](https://github.com/mrdoob/three.js)** **OSS** — JavaScript 3D engine for rendering scenes in WebGL/WebGPU and related browser APIs.
- **[PixiJS](https://github.com/pixijs/pixijs)** **OSS** — High-performance 2D rendering engine for interactive graphics and games.
- **[llm-programmatic-image-gen](https://github.com/vidanov/llm-programmatic-image-gen)** **OSS** — Examples and tooling for having an LLM write rendering programs and execute them through image-generation engines.
- **[GenClaw](https://github.com/yejy53/GenClaw)** **OSS** — Code-driven agentic image generation using executable SVG, HTML/CSS, Python and lightweight 3D sketches with render/verify/debug loops.

### Generative and executable UI

- **[CopilotKit](https://github.com/CopilotKit/CopilotKit)** **OSS** — React framework for agentic and generative UI, including components that render model-produced UI states.
- **[shadcn/ui](https://github.com/shadcn-ui/ui)** **OSS** — Copyable React/Tailwind components often used as the code target for visual UI generators; the project is a component source, not a screenshot-to-code model.

### Visual programming and workflow graphs

- **[Flyde](https://github.com/flydelabs/flyde)** **OSS** — Visual programming environment for building data flows that can be embedded in JavaScript/TypeScript applications.
- **[Node-RED](https://github.com/node-red/node-red)** **OSS** — Flow-based programming tool with a browser editor and deployable runtime for wiring events, APIs and devices.
- **[Blockly](https://github.com/google/blockly)** **OSS** — Toolkit for building block-based programming editors that generate source code in several target languages.
- **[Structurizr](https://structurizr.com/)** — “Diagrams as code” tooling based on the C4 model, with a workspace DSL and multiple diagram renderers.
- **[Diagrams](https://diagrams.mingrammer.com/)** **OSS** — Python code for cloud-system architecture diagrams using provider icons and Graphviz layout.

## 🖼️ Visual → Code Research

### Foundations and datasets

- **[pix2code](https://arxiv.org/abs/1705.07962)** · [code](https://github.com/tonybeltramelli/pix2code) — CNN/RNN pipeline that predicts a GUI-specific DSL from a screenshot and compiles it to platform code.
- **[ReDraw](https://arxiv.org/abs/1802.02312)** — Reconstructs Android GUI prototypes from mockups by detecting and classifying components, then assembling a hierarchy.
- **[WebSight](https://arxiv.org/abs/2403.09029)** · [dataset](https://huggingface.co/datasets/HuggingFaceM4/WebSight) — Synthetic screenshot–HTML pairs used to study vision-language fine-tuning for webpage generation.
- **[WebCode2M / WebCoder](https://arxiv.org/abs/2404.06369)** · [project](https://webcode2m.github.io/) — Real-web screenshot, code and layout collection with a structural TreeBLEU metric and WebCoder baseline.
- **[Web2Code](https://arxiv.org/abs/2406.20098)** — Webpage/code data with webpage-understanding questions and screenshot-to-HTML evaluation.
- **[Flame](https://arxiv.org/abs/2503.01619)** — Rendered component data synthesis and vision-language training for image-and-instruction-to-React generation.
- **[JanusCoder / JanusCoderV](https://arxiv.org/abs/2510.23538)** — Multimodal code-synthesis toolkit and corpus covering visual coding settings such as charts, web UI and code-driven animation.

### Screenshot, sketch and design to code

- **[Design2Code](https://arxiv.org/abs/2403.03163)** · [code](https://github.com/NoviScl/Design2Code) — Benchmark for reconstructing real webpages from screenshots with visual and element-level evaluation.
- **[DCGen](https://arxiv.org/abs/2406.16386)** · [code](https://github.com/WebPAI/DCGen) — Recursively divides screenshots into regions, generates code for subregions and assembles the result.
- **[UICoder](https://arxiv.org/abs/2406.07739)** — Compiles and renders SwiftUI candidates; uses visual scores for data selection and preference learning.
- **[Sketch2Code](https://arxiv.org/abs/2410.16232)** — Evaluates rough-sketch-to-webpage generation with simulated multi-turn user interaction.
- **[Interaction2Code](https://arxiv.org/abs/2411.03292)** — Studies interactive webpage generation from visual prototypes and interaction-specific failure modes.
- **[DesignCoder](https://arxiv.org/abs/2506.13663)** — Combines screenshots and design metadata for component grouping, hierarchy inference and React Native generation with localized visual repair.
- **[ScreenCoder](https://arxiv.org/abs/2507.22827)** — Separates screenshot-to-code into visual grounding, layout planning and code-generation agents.
- **[LaTCoder](https://arxiv.org/abs/2508.03560)** — Uses Layout-as-Thought and region decomposition to generate and assemble webpage code.
- **[WebMMU](https://arxiv.org/abs/2508.16763)** — Multilingual website understanding benchmark with mockup/sketch-to-HTML/CSS and screenshot-based editing tasks.
- **[WebVIA](https://arxiv.org/abs/2511.06251)** — Explores webpages through screenshots and DOM states, generates interactive frontend code and validates state transitions.
- **[UI2Code^N](https://arxiv.org/abs/2511.08195)** — Models drafting, polishing and local edits as code updates conditioned on visual execution feedback.
- **[Widget2Code](https://arxiv.org/abs/2512.19918)** · [project](https://djanghao.github.io/widget2code/) — Converts visual widgets into React/HTML/CSS through a widget-level multimodal pipeline.
- **[Figma2Code](https://arxiv.org/abs/2604.13648)** — Uses Figma metadata, assets and screenshots for multimodal design-to-code generation.
- **[Asset-Grounded Screenshot-to-Code](https://www.bmva.org/bmvc/2026/proceedings/papers/paper_00059.html)** — Studies screenshot reconstruction while grounding outputs in the assets visible in the reference image.

## 🧩 Visual Planning, Editing and Feedback

### Render-and-refine methods

- **[ReLook](https://arxiv.org/abs/2510.11498)** — Trains a coding agent with screenshot rewards and actionable multimodal-critic feedback; the paper distinguishes training-time feedback from its self-editing inference procedure.
- **[VisRefiner](https://arxiv.org/abs/2602.05998)** — Aligns target/rendered screenshot differences with corrective code and learns visual self-refinement.
- **[VISTA](https://arxiv.org/abs/2605.26144)** — Benchmarks agents building multi-page Web and Android applications from visual design handoffs, combining component localization and behavioral execution.
- **[WebGen-V Bench](https://arxiv.org/abs/2510.15306)** · [code](https://github.com/sony/web_gen_v_bench) — Section-level design instructions, multimodal visual assessment and targeted webpage refinement.
- **[WebUIProof](https://arxiv.org/abs/2610.02617)** · [code](https://github.com/yunyuntsai/webuiproof-benchmark) — UI-agent execution harness that tests generated websites through interaction, assertions, DOM observations and visual states.
- **[MT-Web2Code](https://arxiv.org/abs/2608.03474)** — Multi-turn regional reconstruction and localized modification benchmark with preservation checks for unaffected content.
- **[Pattern2Code](https://arxiv.org/abs/2608.03691)** — Tests whether visual evidence can override pattern-completion bias when recovering masked webpage style values.
- **[Vision-Guided Iterative Refinement](https://arxiv.org/abs/2604.05839)** — Generates code, obtains visual critique, translates it into code-level advice and keeps the best candidate through iterative revision.
- **[IR4RL](https://arxiv.org/abs/2609.34587)** — Converts changes in intermediate rendered code prefixes into localized RL rewards for image-to-SVG and image-to-TikZ.
- **[RefineSVG](https://arxiv.org/abs/2607.27699)** — Image-to-SVG generation with rendered visual self-feedback and refinement.
- **[Render-in-the-Loop](https://arxiv.org/abs/2604.20730)** — Uses intermediate rendering during visual program generation rather than waiting for a final program output.
- **[VinciCoder](https://arxiv.org/abs/2511.00391)** — Coarse-to-fine visual reinforcement learning for multimodal code generation where textual metrics can disagree with visual equivalence.

### Visual editing and source grounding

- **[Onlook](https://github.com/onlook-dev/onlook)** **OSS** — Visual React/Tailwind editor that selects rendered DOM elements and writes visual edits back to source code.
- **[React Grab](https://github.com/aidenybai/react-grab)** **OSS** — Selects a visible React element and returns component-stack and source-location context to a coding agent.
- **[stagewise](https://github.com/stagewise-io/stagewise)** **OSS** — Browser-connected coding environment that combines page inspection, console/debugger access and source edits.
- **[ui2code](https://github.com/zoewys/ui2code)** **OSS** — Codex plugin for selecting DOM elements, describing changes, capturing screenshots and iterating with visual comparison.
- **[Sketch-n-Sketch](https://github.com/ravichugh/sketch-n-sketch)** **OSS** — Bidirectional programming environment where direct-manipulation edits can update the generating source for SVG and HTML.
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
- **[Awesome-Code2Video](https://github.com/zsyverse/awesome-code2video)** — Cross-index of code-driven video and graphics systems, including image-to-renderable-code and diagram-generation benchmarks.

## 🗺️ Codebase Maps and Architecture Visualization

These tools turn source code, dependency data or a system description into navigable visual structure. They are useful for planning and review even when they do not generate application code.

- **[CodeGraph](https://github.com/longbowzz/CodeGraph)** **OSS** — AI-agent-driven single-file HTML flowcharts, sequence diagrams and explainers with links back to source.
- **[SeeCode](https://github.com/Aryanutkarsh/seecode)** **OSS** — Generates animated, explorable architecture diagrams from JSON specs or repository scans; exports SVG/PNG/GIF/MP4.
- **[sketchi](https://github.com/shpitdev/sketchi)** **OSS** — Excalidraw AI workflow that validates, lays out and renders typed diagrams such as flowcharts, architectures and wireframes.
- **[oxdraw](https://github.com/RohanAdwankar/oxdraw)** **OSS** — Rust diagram-as-code tool with editable Mermaid-like documents and PNG/SVG export.
- **[StructoFox](https://github.com/StructoFox/StructoFox)** **OSS** — Converts flowcharts into Nassi–Shneiderman structures and code in multiple languages, with image/PDF export.
- **[Codesight](https://github.com/spirituslab/codesight)** **OSS** — Codebase visualization and navigation with a graph-oriented view of structure and relationships.
- **[dep-tree](https://github.com/gabotechs/dep-tree)** **OSS** — Generates dependency trees for repositories and packages.
- **[CodeCharta](https://github.com/MaibornWolff/codecharta)** **OSS** — 3D software-architecture visualization using metrics such as size, complexity and hotspots.
- **[GraphMyCode](https://github.com/franciscovaleromartin/graphmycode)** **OSS** — Produces graph representations of code structure for exploration.
- **[CodeVerse](https://github.com/tedddby/CodeVerse)** **OSS** — Visualizes repositories as an interactive code landscape.
- **[CodeLandscapeViewer](https://github.com/glenwrhodes/CodeLandscapeViewer)** **OSS** — Interactive visual code-landscape viewer for exploring large source trees.
- **[codeGRAPH](https://github.com/kawish918/codeGRAPH)** **OSS** — Graph-based code-relationship visualization.
- **[CodeMap](https://github.com/polprog-tech/CodeMap)** **OSS** — Generates visual maps of project structure and dependencies.
- **[ProjectMind](https://github.com/Plaintext-Gmbh/projectmind)** **OSS** — Creates project knowledge maps to help developers navigate unfamiliar codebases.
- **[RepoVerse](https://repoverse.online/)** — Hosted repository visualizer for browsing a GitHub project as an interactive graph.
- **[CodeLattice](https://github.com/aiulms/codelattice)** **OSS** — Rust code-graph analysis tool with a visual workspace and MCP integration for coding assistants.
- **[Astra Code Map](https://github.com/SourceAstra/astra-code-map)** **OSS** — SCIP/Tree-sitter-powered semantic code map and code-graph MCP server with a web dashboard.
- **[ArchViber](https://github.com/URaux/ArchViber)** **OSS** — Visual architecture editor with a canvas agent and build agent that generate code from architecture changes.
- **[archify](https://github.com/tt-a1i/archify)** **OSS** — Agent skill that turns a codebase, system description or plan into interactive architecture and workflow diagrams.
- **[SeeFlow](https://github.com/tuongaz/seeflow)** **OSS** — Codebase and workflow visualization project for exploring system structure through generated diagrams.
- **[CodeBoarding](https://github.com/brianluby/codeboarding)** **OSS** — Generates navigable architecture diagrams and component documentation from a codebase.
- **[arch-viewer](https://github.com/axumquant/arch-viewer)** **OSS** — Repository architecture viewer for inspecting relationships between modules and services.
- **[CodeAtlas](https://github.com/Time-Open-Source-Foundation/CodeAtlas)** **OSS** — Local codebase visualization and exploration workflow that can use Ollama-backed analysis.
- **[Gource](https://github.com/acaudwell/gource)** **OSS** — Version-control history visualizer that renders repository activity as an animated tree.
- **[Sourcetrail](https://github.com/CoatiSoftware/Sourcetrail)** **OSS** — Interactive source-code graph and symbol-navigation tool; the repository is archived but remains a useful reference implementation.
- **[CodeSee Maps](https://github.com/Codesee-io/docs-maps)** — Hosted codebase maps and dependency views for navigating software structure; this documentation repository is archived, so verify the current service before adoption.
- **[CodeScene](https://codescene.com/)** — Commercial behavioral-code analysis platform with visual views of hotspots, dependencies and knowledge distribution.

## 🧰 Open-Source Tools and Agent Skills

### Screenshot/design-to-code implementations

- **[screenshot-to-code](https://github.com/abi/screenshot-to-code)** **OSS** — Converts screenshots, mockups, Figma designs and recordings into HTML/Tailwind/React/Vue and supports browser preview.
- **[shot2code](https://github.com/ArasaniRohithReddy/shot2code)** **OSS** — Local-first desktop app that accepts screenshots, recordings, public sites, Figma frames and repositories, then opens an editable project.
- **[s2c](https://github.com/7shep/screenshot-to-code)** **OSS** — CLI implementation with analysis, component generation and visual-refinement passes.
- **[PixKoda/sketch-to-code](https://github.com/PixKoda/sketch-to-code)** **OSS** — Local-browser screenshot, sketch, Figma and recording to HTML/React/Vue workflow.
- **[Frameflow AI](https://github.com/Aaravkhanal/Frameflow-ai)** **OSS** — Screenshot-to-code prototype with a visual generation workflow.
- **[Image-to-code](https://github.com/lenixeduardo/Image-to-code)** **OSS** — Agent skill for turning image references into frontend source.
- **[AfterPrompt](https://github.com/YTdou/AfterPrompt)** **OSS** — Visual editor for iterating on AI-generated HTML/SVG artifacts.
- **[magebase/image-to-code-skill](https://github.com/magebase/image-to-code-skill)** **OSS** — Image-to-code skill packaging for coding agents.
- **[OneWave screenshot-to-code skill](https://github.com/OneWave-AI/claude-skills/tree/main/screenshot-to-code)** **OSS** — Claude skill for screenshot-based frontend generation.
- **[draw-ui](https://github.com/oil-oil/draw-ui)** **OSS** — Codex/Claude skill that creates UI mockups from screenshots and reconstructs them as webpages.
- **[ScreenCoder implementation](https://github.com/leigest519/ScreenCoder)** **OSS** — Screenshot-to-editable-HTML/CSS system with the ScreenBench dataset.

### Render, inspect and visual feedback infrastructure

- **[Playwright MCP](https://github.com/microsoft/playwright-mcp)** **OSS** — Browser interaction, accessibility snapshots and screenshots for agent workflows.
- **[Chrome DevTools MCP](https://github.com/ChromeDevTools/chrome-devtools-mcp)** **OSS** — Live Chrome screenshots, console/network/performance evidence and debugging actions.
- **[AgentVision](https://github.com/amitpatole/agent-vision)** **OSS** — Render → see → report → fix → re-render → diff loop for coding agents.
- **[visualise](https://github.com/bentossell/visualise)** **OSS** — Agent skill for rendering inline SVG diagrams, HTML widgets, charts and explainers.
- **[diagram-design-skill](https://github.com/luffy666code/diagram-design-skill)** **OSS** — Agent skill that writes self-contained accessible HTML/SVG diagrams with optional validation.
- **[flow-diagram-skill](https://github.com/yokingma/flow-diagram-skill)** **OSS** — Reusable agent skill for editable static or animated system/process diagrams with export.
- **[OpenGenerativeUI](https://github.com/choyunsung/OpenGenerativeUI)** **OSS** — Live sandboxed visual outputs for agents using CopilotKit and LangGraph.
- **[AIPris/code-to-diagram](https://github.com/AIPris/code-to-diagram)** **OSS** — Converts code or Mermaid descriptions into editable draw.io diagrams and PNG output.
- **[swark](https://github.com/swark-io/swark)** **OSS** — VS Code extension that uses an LLM to generate architecture diagrams from a codebase.
- **[Builder visual-plan skill](https://github.com/BuilderIO/skills/tree/main/skills/visual-plan)** **OSS** — Agent skill for producing a visual plan before implementation, keeping architecture decisions inspectable.

## 📏 Benchmarks, Datasets and Evaluation

- **[DesignBench](https://arxiv.org/abs/2506.06251)** — Generation, instruction-driven editing and visual-issue repair across React, Vue, Angular and HTML/CSS.
- **[1D-Bench](https://arxiv.org/abs/2602.18548)** — Multi-round React component editing with reference renders, potentially defective design intermediates and execution feedback.
- **[LiveWorkspace](https://arxiv.org/abs/2611.12112)** — Persistent shared visual state and structured diffs for screenshot-conditioned code repair.
- **[ScreenBench](https://huggingface.co/datasets/Leigest/ScreenCoder)** — Screenshot/HTML pairs used by the ScreenCoder implementation for visual-to-code evaluation.
- **[VisPlotBench](https://tiger-ai-lab.github.io/VisCoder2/)** — Multi-language visualization-coding benchmark spanning Python, SVG, Vega-Lite, LaTeX, LilyPond, Asymptote, Mermaid and HTML.
- **[vTikZ](https://arxiv.org/abs/2505.04670)** — Benchmark for visual understanding and program generation in TikZ.
- **[VisCodeBench](https://arxiv.org/abs/2611.02353)** — Text-to-visualization coding benchmark with executable rendering as part of evaluation.
- **[screenshotbench](https://github.com/Dan-Cleary/screenshotbench)** **OSS** — Cursor SDK benchmark for screenshot-to-React generation with sandbox rendering and rubric-based visual judging.
- **[LIDA](https://aclanthology.org/2023.acl-demo.11/)** — Automated visualization generation from data using natural-language goals, code generation and visual recommendation.
- **[Plots Made Quickly / NL2VIS](https://aclanthology.org/2024.lrec-main.1119/)** — Natural-language-to-visualization generation and evaluation with executable plotting code.

## 📰 Articles, Surveys and Cross-lists

- **[A Survey of Image-to-Code Generation for Software Engineering](https://arxiv.org/abs/2611.18575)** — Broad survey covering UI/front-end code, diagram-to-code, visual repair and visual testing code.
- **[Beyond NL2Code](https://arxiv.org/abs/2606.15932)** — Multimodal code-intelligence survey with sections on UI generation, scientific visualization and structured graphics.
- **[Awesome Visual Coding](https://github.com/kissshhot/Awesome-Visual-Coding)** — Source-audited research catalog focused on visual inputs, UI reconstruction, visual editing and render feedback.
- **[Awesome-Code2Video](https://github.com/zsyverse/awesome-code2video)** — Cross-list for code-driven video, rendering programs and visual-generation benchmarks.
- **[Hugging Face WebSight article](https://huggingface.co/blog/websight)** — First-party overview of the WebSight screenshot/HTML dataset and Sightseer training setup.
- **[VS Code Copilot visual context](https://code.visualstudio.com/docs/chat/copilot-chat-context)** — Official documentation for using screenshots, sketches and browser context when asking Copilot to modify code.
- **[GitHub Copilot MCP documentation](https://docs.github.com/en/copilot/concepts/customizations/mcp)** — Official documentation for Playwright-backed browser interaction, page inspection and screenshots in Copilot agent workflows.
- **[Figma2Code (Chinese-language paper)](https://www.jcad.cn/cn/article/pdf/preview/10.3724/SP.J.1089.2023-00336.pdf)** — Research article describing metadata cleanup, component recognition and template-based code generation from Figma designs.
- **[image2code (Chinese-language paper)](https://xblk.ecnu.edu.cn/CN/10.3969/j.issn.1000-5641.2023.05.009)** — UI-image-to-web-frontend-code generation using a Swin Transformer encoder–decoder.

## Reading routes

- **Screenshot → page:** pix2code → WebSight/WebCode2M → Design2Code → DCGen → ScreenCoder → UI2Code^N → VisRefiner.
- **Design workflow:** Figma2Code → DesignCoder → Widget2Code → Figma Make / Stitch / Builder / Anima.
- **Planning and architecture:** Mermaid / D2 / Graphviz → SeeCode / CodeGraph → CodeLattice / Astra Code Map / ArchViber.
- **Code → visual artifact:** Vega-Lite / ECharts → Manim / Motion Canvas / Remotion → GenClaw / MaLiang-Harness.
- **Build a render loop:** Playwright MCP or Chrome DevTools MCP → AgentVision → a task-specific visual evaluator such as WebGen-V Bench or WebUIProof.
- **Study the field:** start with the [Image-to-Code survey](https://arxiv.org/abs/2611.18575), then read the primary paper and implementation for the task you care about.

## Scope Boundaries

This list does not claim to cover every visualization library, no-code builder, GUI agent, CAD system, game engine, or text-only coding assistant. A project is included when the visual artifact is part of the code-generation, code-editing, code-planning, rendering, inspection or evaluation loop. Product descriptions reflect official documentation and may lag current releases.
