<p align="center">
  <img src="assets/banner.jpg" alt="Plasticity Bridge — Live CAD & Quad Refacet Bridge for Blender" width="560" />
</p>

<h1 align="center">Plasticity Bridge for Blender (Community Fork)</h1>

<p align="center">
  <a href="https://github.com/krisppy/plasticity-to-blender/releases/latest"><img src="https://img.shields.io/github/v/release/krisppy/plasticity-to-blender?style=flat-square&color=f97316" alt="Latest Release" /></a>
  <img src="https://img.shields.io/badge/Blender-4.2%2B%20%7C%205.x-EA7600?style=flat-square&logo=blender&logoColor=white" alt="Blender 4.2+ / 5.x" />
  <img src="https://img.shields.io/badge/Plasticity-WebSocket%20Bridge-06b6d4?style=flat-square" alt="Plasticity WebSocket Bridge" />
  <img src="https://img.shields.io/badge/License-MIT-blue?style=flat-square" alt="MIT License" />
</p>

An unofficial, community-maintained fork of the MIT-licensed `plasticity-blender-addon` bringing **Blender 4.2 LTS – 5.x native Extension support**, **native `Quad` refaceting**, **CAD-group-safe `Join Quads`**, and the **Cinema Slate Floating Viewport UI** to the live Plasticity ↔ Blender WebSocket bridge.

> **Support Development ($3+ on Gumroad):** This fork is open-source (MIT). If it saves you time in your pipeline, please consider picking it up for **$3+ on [Gumroad](https://pkrisppy.gumroad.com/l/gpvfx)** — every purchase directly helps support ongoing maintenance of this Cinema Slate edition and new free 3D tools.

> **Upstream Credit:** Originally created by **Nick Kallen / Plastic Software, LLC** (`v2.2.1`, MIT License). This fork is an independent community update and is not affiliated with or endorsed by Plastic Software, LLC.

## Cinema Slate Viewport UI
<p align="center">
  <img src="assets/plasticity-n-panel.png" alt="Plasticity Bridge Cinema Slate Floating Card UI" width="320" />
</p>

- **Floating Viewport Card (`gpu` + `blf`):** Modern top-lit Charcoal Slate, Electric Cyan, and Warm Amber interface directly in the 3D Viewport with 1-click `Tri / Quad / Ngon` refacet chips, logarithmic `Unit Scale` slider (`0.001x–1000x`), interactive tolerance sliders, and animated hover tooltips.
- **Instant Classic Panel Toggle:** Switch between the Cinema Slate floating card and Blender's native N-Panel in one click from the card footer or Add-on Preferences (with live Brightness, Corner Radius, and CTA Accent controls).

## What's New Over Upstream (`v2.2.1` → `v2.4.0`)
- **Blender 4.2 LTS & 5.x Native Extension:** Packaged with `blender_manifest.toml` (`plasticity_bridge`) and clean `unregister()` property cleanup.
- **Native `Quad` Refaceting (`max_sides = 4`):** Requests 4-sided quads directly from Plasticity's Parasolid faceter alongside `Tri` and `Ngon`.
- **CAD-Group-Safe `Join Quads`:** Post-processes remaining triangle pairs into quads while strictly preserving B-Rep face boundaries, custom split normals, `groups`, and `face_ids`.
- **Tuned Refacet Defaults:** Out-of-the-box Advanced Refacet settings tuned for clean quad topology across fillets, cylinders, and planar faces.
- **Zero External `pip` Dependencies:** Bundles `websockets` directly inside `plasticity_bridge/libs/`.

## Installation
1. Download `plasticity-blender-addon-v2.5.1.zip` from [Releases](https://github.com/krisppy/plasticity-to-blender/releases).
2. If you have the legacy `v2.2.1` Plasticity add-on installed, disable/uninstall it first to avoid conflicts.
3. In **Blender**, go to **Edit → Preferences → Add-ons** → **Install from Disk...** and select `plasticity-blender-addon-v2.5.1.zip`.
4. Enable **Object: Plasticity Bridge**.

> [!IMPORTANT]
> **Restart Blender once after installing or upgrading** so the new **Cinema Slate** floating viewport card initializes cleanly.

## Usage
1. Launch **Plasticity** and open a `.plasticity` document (the local WebSocket server runs on `localhost:8980`).
2. In **Blender**, open the 3D Viewport sidebar (`N`) → **Plasticity** tab.
3. Click **Connect to Plasticity**, then click **Refresh** or enable **Live Link**.
4. Select synced objects and click **Refacet Selected** (`Quad` mode is enabled by default).

## Support, Feedback & Discussions
- **Bug Reports & Feature Requests:** Open a structured report in **[Issues](https://github.com/krisppy/plasticity-to-blender/issues/new/choose)**.
- **Questions, Ideas & Show and Tell:** Join the community in **[Discussions](https://github.com/krisppy/plasticity-to-blender/discussions)**.

## License
Licensed under the **MIT License** — see [LICENSE](LICENSE). Original work Copyright 2023 Plastic Software, LLC; community updates Copyright 2026 Plasticity Bridge Contributors.
