# IncuBrix Batch 1 LinkedIn Campaign — Design System

## Overview
This design system governs all visual assets in `content/production/batch_1_linkedin/visuals/` for the IncuBrix Batch 1 LinkedIn campaign (`IB001`, `IB003`, `IB005`, `IB006`, `IB008`, `IB009`, `IB010`). It prioritizes clarity, mobile legibility, creator-focused structure, and strict factual integrity—using clean geometric diagrams and wordmark branding with zero fabricated product UI, screenshots, statistics, or testimonials.

## 1. Color Palette
- **Primary Deep Slate / Ink**: `#0F172A` (high-contrast headline and primary text color on light surfaces)
- **Secondary Slate / Body Copy**: `#334155` (supporting copy, labels, and explanatory text)
- **Muted Label Slate**: `#64748B` (metadata tags, slide counters, and secondary captions)
- **Canvas Background (Light)**: `#F8FAFC` (clean light background for carousels and graphics)
- **Surface Card Fill**: `#FFFFFF` (elevated content cards and diagram containers)
- **Subtle Accent Tint**: `#EEF2FF` / `#E0E7FF` (soft indigo tint for callout badges and active step highlights)
- **Brand Accent (IncuBrix Indigo/Blue)**: `#2563EB` (primary accent for key highlights, directional connectors, and CTA pills)
- **Secondary Accent (Teal/Emerald)**: `#0D9488` (used sparingly for step completion or system/workflow distinction)
- **Border / Divider Hairline**: `#CBD5E1` / `#E2E8F0`

## 2. Typography System
- **Primary Sans-Serif Family**: `Plus Jakarta Sans`, `Inter`, `system-ui`, `sans-serif` (clean geometric sans suited to modern creator and SaaS editorial design).
- **Editable Vector Text**: Every `.svg` file uses native `<text>` and `<tspan>` elements—never baked raster text—so designers can edit copy directly in vector editors.

## 3. Font Hierarchy
- **Eyebrow / Pillar Tag**: `20px–24px`, uppercase/semibold (`600`), letter-spacing `1.2px`, `#2563EB` or `#64748B`.
- **Main Headline / Slide Title**: `48px–64px` (graphics/slide 1) or `40px–48px` (inner slides), bold (`700`), line-height `1.15–1.2`, `#0F172A`.
- **Supporting Copy / Bullet Text**: `24px–30px`, regular/medium (`400–500`), line-height `1.35–1.45`, `#334155`.
- **Micro Labels / Footer / Wordmark**: `18px–22px`, medium/semibold, `#64748B` or `#0F172A`.

## 4. Background Styles
- **Primary Light Canvas**: Solid `#F8FAFC` background with subtle `48px` or `64px` structural grid lines (`#E2E8F0` at low opacity) on select slides/graphics—avoiding heavy gradients or busy stock photography.
- **Accent Closing / Highlight Block**: Clean `#0F172A` or `#EEF2FF` focal panel used selectively for hooks or final CTA slides.

## 5. Card Styles
- **Content & Diagram Cards**: `#FFFFFF` fill, `16px–24px` corner radius, `1.5px` `#E2E8F0` border, and a subtle soft shadow (`rgba(15, 23, 42, 0.06)`).
- **Highlighted Callout / Checklist Rows**: Left accent bar (`4px–6px` in `#2563EB` or `#0D9488`) inside a clean `#FFFFFF` or `#EEF2FF` card with generous internal padding.

## 6. Icon Style
- **Stroke Style**: Minimalist geometric vector icons (`2.5px–3px` stroke weight, rounded linecaps and joins) representing workflow stages, clips, slides, checklists, and timing—never ornate 3D illustrations or unverified product UI mockups.

## 7. Illustration Style
- **Conceptual Diagrams & Flowcharts**: Clean node-and-arrow diagrams and two-column comparisons illustrating ideas like *"one source → multiple formats"* or *"manual vs. structured workflow"* without inventing features or metrics. Where actual IncuBrix screens are needed, `design_system.md` and asset specs flag `[REQUIRES REAL INCUBRIX SCREEN RECORDING]`.

## 8. Spacing System
- **Canvas Dimensions**:
  - **Carousel Slides**: `1080 × 1350` px (`4:5` portrait aspect ratio for LinkedIn feeds)
  - **Standalone Graphics**: `1080 × 1080` px (`1:1` square aspect ratio)
- **Outer Margin**: `72px` minimum on all sides.
- **Card Padding**: `32px–40px` internal padding; `24px–32px` gap between cards or blocks.

## 9. Branding Placement
- **Wordmark Only (No Fabricated Logo)**: Since no official IncuBrix logo file is present in the project, branding uses a clean typographic wordmark **`IncuBrix`** (set in `Plus Jakarta Sans` Bold `#0F172A` with a `#2563EB` accent dot/rule), placed consistently in the top header or bottom-left footer bar without claiming it as a new official graphic logo.

## 10. CTA Design
- **CTA Pill / Action Bar**: Rounded pill or clean bar (`border-radius: 12px` or `999px`) in `#2563EB` with crisp `#FFFFFF` text (`24px–26px`, semi-bold/bold) paired with the exact CTA phrase from the corresponding Markdown content file (`Explore IncuBrix`, `Save this workflow`, `Save this guide`, `Follow for more tips`, `Save this tip`, `Learn more`).
