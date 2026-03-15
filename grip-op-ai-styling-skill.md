---
name: grip-op-ai-styling
description: Create markdown, HTML, and visual content styled in GRIP-OP-AI's distinctive mathematical aesthetic. Use this skill whenever the user wants to design educational content, mathematical visualizations, explanatory graphics, or any visual material inspired by GRIP-OP-AI's signature bright theme with CMU Serif typography, dark text on mathematical grid backgrounds, smooth animations, and clean mathematical layouts. Useful for creating slides, diagrams, documentation, interactive explainers, or style guides in the GRIP-OP-AI visual language.
compatibility: Requires visualize:show_widget for interactive demos; optional Manim Python library for advanced animations
---

# GRIP-OP-AI Styling Guide

This skill enables you to create content styled in GRIP-OP-AI's iconic visual language—bright, mathematical, and elegant. Perfect for educational materials, mathematical explanations, and animated visualizations with a paper-and-ink aesthetic.

## Quick Reference: GRIP-OP-AI Style Essentials

| Element            | Value                      | Details                                           |
| ------------------ | -------------------------- | ------------------------------------------------- |
| **Font**           | CMU Serif                  | Primary serif font for mathematical elegance      |
| **Background**     | Grid Pattern               | Mathematical paper grid (broken white with lines) |
| **Grid Color**     | #f5f5f5 with #d0d0d0 lines | Subtle, professional mathematical paper           |
| **Text Alignment** | CENTER                     | Mathematical clarity and balance                  |
| **Text Color**     | #1a1a1a (Dark Gray/Black)  | High contrast on bright backgrounds               |
| **Saturation**     | 1.2x boost                 | Vibrant but professional colors                   |
| **Resolution**     | 4K (3840×2160)             | Crisp, professional output                        |
| **FPS**            | 30                         | Smooth animation standard                         |
| **Color Approach** | Vibrant on light           | Distinct, mathematically-chosen palette           |

---

## Color Palette

Use these hex values for GRIP-OP-AI-style content. All colors are optimized for readability on light grid backgrounds.

### Primary Colors

- **BLUE**: `#0052cc` or `#0066ff` – Primary highlight color (GRIP-OP-AI blue, darker on light)
- **RED**: `#cc0000` or `#e63946` – Errors, warnings, contrasts
- **YELLOW**: `#d4a500` or `#f4a460` – Attention, highlights (darker for legibility)
- **GREEN**: `#00aa44` or `#2ecc71` – Positive, solutions

### Accent Colors

- **PURPLE**: `#6a1b9a` – Secondary highlights
- **CYAN**: `#0088cc` – Modern accents
- **ORANGE**: `#ff7700` – Warmth, emphasis

### Background & Text

- **Primary Background**: `#fafaf9` (Off-white, warm)
- **Grid Lines**: `#d0d0d0` (Light gray)
- **Primary Text**: `#1a1a1a` (Dark gray/black)
- **Secondary Text**: `#444444` (Medium gray)
- **Light Accent**: `#f0f0f0` (For subtle boxes)

**Rule**: All content should have high contrast against light backgrounds. Grid provides visual structure without overwhelming content.

---

## Grid Background

### CSS Grid Pattern (Recommended)

```css
background-image:
  linear-gradient(
    0deg,
    transparent 24%,
    rgba(208, 208, 208, 0.3) 25%,
    rgba(208, 208, 208, 0.3) 26%,
    transparent 27%,
    transparent 74%,
    rgba(208, 208, 208, 0.3) 75%,
    rgba(208, 208, 208, 0.3) 76%,
    transparent 77%,
    transparent
  ),
  linear-gradient(
    90deg,
    transparent 24%,
    rgba(208, 208, 208, 0.3) 25%,
    rgba(208, 208, 208, 0.3) 26%,
    transparent 27%,
    transparent 74%,
    rgba(208, 208, 208, 0.3) 75%,
    rgba(208, 208, 208, 0.3) 76%,
    transparent 77%,
    transparent
  );
background-size: 50px 50px;
background-color: #fafaf9;
```

### SVG Grid Pattern (For Precise Control)

```html
<defs>
  <pattern id="smallGrid" width="10" height="10" patternUnits="userSpaceOnUse">
    <path d="M 10 0 L 0 0 0 10" fill="none" stroke="#e8e8e8" stroke-width="0.5" />
  </pattern>
  <pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">
    <rect width="50" height="50" fill="url(#smallGrid)" />
    <path d="M 50 0 L 0 0 0 50" fill="none" stroke="#d0d0d0" stroke-width="1" />
  </pattern>
</defs>
<rect width="100%" height="100%" fill="url(#grid)" />
```

### Grid Variants

- **Fine Grid** (10px squares): Dense, academic paper feel
- **Medium Grid** (25px squares): Balanced, readable
- **Large Grid** (50px squares): Bold, spacious (default)
- **No Grid**: Solid `#fafaf9` background (for minimal designs)

---

## Typography

### Font Stack for Web/Markdown

```
font-family: 'CMU Serif', 'Georgia', 'Times New Roman', serif;
```

### Sizing Guidelines

- **Titles/Headers**: 48-64px, bold, centered, dark gray
- **Body Text**: 24-32px, regular weight, dark gray
- **Captions**: 16-20px, light or italic, medium gray
- **Math/Equations**: TeX/LaTeX rendering for authentic feel

### Text Styling

- **Alignment**: Always CENTER for headers, mathematical content
- **Line Height**: 1.6 for readability on light backgrounds
- **Letter Spacing**: Slightly increased for elegance
- **Font Weight**: Bold for emphasis, regular for body
- **Color**: Always `#1a1a1a` for primary text, `#444444` for secondary

---

## Layout Principles

### 1. **Light-First Design**

- Start with `#fafaf9` background with subtle grid
- Grid provides structure without distraction
- All text elements clearly visible on light backgrounds

### 2. **Mathematical Spacing**

- Use "golden ratio" proportions (1.618:1) for element spacing
- Consistent padding: multiples of 8px or 16px units
- Center-aligned layouts for balance
- Respect grid alignment where possible

### 3. **Visual Hierarchy**

- **Large**: Key concepts (48-64px, bold)
- **Medium**: Supporting ideas (32-40px)
- **Small**: Details and captions (16-20px, lighter weight)

### 4. **Animation Principles**

- **Entrance**: Fade in, draw (0.3-0.5s)
- **Emphasis**: Pulse, glow, scale (0.2-0.3s)
- **Exit**: Fade out (0.2-0.4s)
- **Flow**: Easing (ease-in-out preferred)
- **Subtlety**: Keep animations light; grid is already busy visually

---

## HTML/CSS Template (Web Content)

```html
<!DOCTYPE html>
<html lang="en">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=device-width, initial-scale=1.0" />
    <title>GRIP-OP-AI Style Content</title>
    <style>
      * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
      }

      body {
        background-image:
          linear-gradient(
            0deg,
            transparent 24%,
            rgba(208, 208, 208, 0.3) 25%,
            rgba(208, 208, 208, 0.3) 26%,
            transparent 27%,
            transparent 74%,
            rgba(208, 208, 208, 0.3) 75%,
            rgba(208, 208, 208, 0.3) 76%,
            transparent 77%,
            transparent
          ),
          linear-gradient(
            90deg,
            transparent 24%,
            rgba(208, 208, 208, 0.3) 25%,
            rgba(208, 208, 208, 0.3) 26%,
            transparent 27%,
            transparent 74%,
            rgba(208, 208, 208, 0.3) 75%,
            rgba(208, 208, 208, 0.3) 76%,
            transparent 77%,
            transparent
          );
        background-size: 50px 50px;
        background-color: #fafaf9;
        color: #1a1a1a;
        font-family: 'CMU Serif', 'Georgia', 'Times New Roman', serif;
        font-size: 28px;
        line-height: 1.6;
        letter-spacing: 0.5px;
        padding: 60px 40px;
        text-align: center;
      }

      h1 {
        font-size: 64px;
        font-weight: bold;
        margin-bottom: 40px;
        letter-spacing: 2px;
        color: #1a1a1a;
        animation: fadeInScale 0.6s ease-out;
      }

      h2 {
        font-size: 48px;
        margin: 40px 0 30px 0;
        color: #1a1a1a;
      }

      p {
        font-size: 28px;
        margin-bottom: 24px;
        max-width: 900px;
        margin-left: auto;
        margin-right: auto;
        color: #1a1a1a;
      }

      .highlight-blue {
        color: #0052cc;
        font-weight: bold;
      }

      .highlight-yellow {
        color: #d4a500;
        font-weight: bold;
      }

      .highlight-red {
        color: #cc0000;
        font-weight: bold;
      }

      .highlight-green {
        color: #00aa44;
        font-weight: bold;
      }

      .equation {
        font-family: 'CMU Serif', serif;
        font-style: italic;
        color: #0052cc;
        font-size: 32px;
        margin: 30px 0;
        padding: 20px;
        background: rgba(0, 82, 204, 0.05);
        border-left: 4px solid #0052cc;
        border-radius: 2px;
      }

      .container {
        max-width: 1200px;
        margin: 0 auto;
      }

      /* GRIP-OP-AI-style animations */
      @keyframes fadeInScale {
        from {
          opacity: 0;
          transform: scale(0.95);
        }
        to {
          opacity: 1;
          transform: scale(1);
        }
      }

      @keyframes slideInUp {
        from {
          opacity: 0;
          transform: translateY(30px);
        }
        to {
          opacity: 1;
          transform: translateY(0);
        }
      }

      @keyframes pulse {
        0%,
        100% {
          opacity: 1;
        }
        50% {
          opacity: 0.7;
        }
      }

      @keyframes drawOnGrid {
        from {
          stroke-dashoffset: 1000;
        }
        to {
          stroke-dashoffset: 0;
        }
      }

      .animated {
        animation: slideInUp 0.5s ease-out;
      }

      .pulsing {
        animation: pulse 2s infinite;
      }

      .box-accent {
        background: #f5f5f5;
        border: 2px solid #d0d0d0;
        padding: 20px;
        border-radius: 2px;
        margin: 20px auto;
        max-width: 800px;
      }
    </style>
  </head>
  <body>
    <div class="container">
      <h1>Your Title Here</h1>
      <p>Your explanation with <span class="highlight-blue">colored</span> emphasis.</p>
      <div class="equation">f(x) = your equation here</div>
      <div class="box-accent">
        <p>Key insight or important concept</p>
      </div>
    </div>
  </body>
</html>
```

---

## Markdown Styling Rules

### Headers

```markdown
# Title (64px, bold, centered, dark)

## Section (48px, centered)

### Subsection (40px)

#### Details (32px)
```

### Emphasis

- **Bold**: `**concept**` – Key mathematical terms
- _Italic_: `*variable*` – Variables, subtle emphasis
- `Code`: Math variables or technical terms

### Color in Markdown (HTML fallback)

```markdown
For <span style="color: #0052cc">blue emphasis</span> in rendered HTML:
[Link styled in blue](#)

Use LaTeX for equations:
$$\int_{0}^{\infty} e^{-x^2} dx = \frac{\sqrt{\pi}}{2}$$
```

### Lists & Structure

```markdown
- Keep lists vertical, clear
- Each point 1-2 sentences max
- Use nested bullets sparingly

1. Sequential steps
2. Flow logically
3. Center key conclusions
```

---

## Animation Guidelines for Interactive Content

### Fade-In

```css
animation: fadeIn 0.4s ease-out;

@keyframes fadeIn {
  from {
    opacity: 0;
  }
  to {
    opacity: 1;
  }
}
```

### Draw Effect (SVG on Grid)

```html
<svg stroke="#0052cc" stroke-width="2" stroke-linecap="round">
  <line
    x1="0"
    y1="0"
    x2="100"
    y2="100"
    stroke-dasharray="500"
    stroke-dashoffset="500"
    style="animation: drawOnGrid 1s ease-out forwards;"
  ></line>
</svg>

@keyframes drawOnGrid { to { stroke-dashoffset: 0; } }
```

### Morph/Transform

```css
animation: transform 0.6s cubic-bezier(0.34, 1.56, 0.64, 1);
```

**Best easing**: `cubic-bezier(0.34, 1.56, 0.64, 1)` – Smooth with slight overshoot, elegant and light.

---

## Common Patterns

### Pattern 1: Title + Explanation

```html
<h1>The Key Insight</h1>
<p>Start with a <span class="highlight-blue">visual concept</span></p>
<div class="equation">Visual representation or equation</div>
<p>Then explain the deeper meaning.</p>
```

### Pattern 2: Step-by-Step Breakdown

```html
<h2>Step 1: Setup</h2>
<p>Define your problem...</p>

<h2>Step 2: Transform</h2>
<p>Apply a perspective shift...</p>

<h2>Step 3: Insight</h2>
<p>Reveal the elegant structure...</p>
```

### Pattern 3: Side-by-Side Comparison

```html
<div style="display: flex; gap: 40px; justify-content: center;">
  <div class="box-accent">
    <h3>Approach A</h3>
    <p>Traditional method...</p>
  </div>
  <div class="box-accent">
    <h3 class="highlight-blue">Approach B</h3>
    <p>GRIP-OP-AI perspective...</p>
  </div>
</div>
```

### Pattern 4: Grid-Aligned Content (SVG Canvas)

```html
<svg width="100%" height="600" style="background: url(#grid)">
  <defs>
    <pattern id="grid" width="50" height="50" patternUnits="userSpaceOnUse">
      <path d="M 50 0 L 0 0 0 50" fill="none" stroke="#d0d0d0" stroke-width="1" />
    </pattern>
  </defs>
  <!-- Your mathematical drawings here -->
</svg>
```

---

## When NOT to Use GRIP-OP-AI Style

- Dark mode themes (designed for light backgrounds)
- Print materials requiring minimalism (grid can be busy)
- Corporate minimalist branding (too academic/playful)

**Instead, use GRIP-OP-AI style for:**

- Educational content ✓
- Math/science explanations ✓
- Mathematical visualizations ✓
- Grid-based diagrams ✓
- Tutorial visuals ✓
- Animated explainers ✓
- Academic presentations ✓
- Research notes ✓

---

## Implementation Checklist

When creating GRIP-OP-AI-styled content:

- [ ] Background is light `#fafaf9` with subtle grid pattern
- [ ] Grid uses `#d0d0d0` lines with 50px spacing
- [ ] Primary font is CMU Serif (or Georgia fallback)
- [ ] All text is dark `#1a1a1a` or medium gray `#444444`
- [ ] Headers are centered and bold
- [ ] Color highlights use the vibrant palette (blue, yellow, red, green)
- [ ] All colors have strong contrast on light backgrounds
- [ ] Animations are smooth (0.3-0.6s range) and subtle
- [ ] Spacing follows mathematical principles (multiples of 8px-16px)
- [ ] Content aligns with grid where possible
- [ ] SVG illustrations use dark strokes on light backgrounds
- [ ] No heavy shadows or dark overlays

---

## Tools & Libraries

### For Animations (Python)

```bash
pip install manim
# Official: https://github.com/3b1b/manim
# Community: https://github.com/ManimCommunity/manim
# Render with light backgrounds by customizing config
```

### For Web Visuals

- **SVG** with CSS animations – Lightweight, scalable, grid-friendly
- **Canvas/WebGL** – For interactive 3D scenes with light backgrounds
- **HTML5 + CSS Grid** – For static styled content
- **React** – Component-based GRIP-OP-AI designs

### For Documentation

- **Markdown** + HTML fallback
- **Reveal.js** – Presentation framework (customizable light theme)
- **MkDocs** – Documentation with light theme

---

## Reference Links

- **3Blue1Brown FAQ**: https://www.3blue1brown.com/faq
- **Manim Repository**: https://github.com/3b1b/manim
- **Manim Community Docs**: https://docs.manim.community
- **CMU Serif Font**: https://ctan.org/pkg/cm-unicode
- **Grid Pattern Inspiration**: https://en.wikipedia.org/wiki/Millimeter_paper
- **Color Science**: https://en.wikipedia.org/wiki/Color_science

---

## Example Output Files

When using this skill, outputs typically include:

1. **HTML files** – Styled interactive content with grid backgrounds
2. **Markdown + CSS** – Documented guides
3. **SVG diagrams** – Scalable vector graphics on mathematical grids
4. **Python scripts** – Manim animation code with light theme
5. **Style guide PDFs** – Reusable design specs

All should follow the GRIP-OP-AI aesthetic: bright grid backgrounds, vibrant dark text, serif typography, mathematical elegance, and clean paper-like presentation.

---

## Comparison: GRIP-OP-AI vs 3Blue1Brown

| Aspect        | GRIP-OP-AI                  | 3Blue1Brown               |
| ------------- | --------------------------- | ------------------------- |
| Background    | Bright grid (#fafaf9)       | Pure black (#000000)      |
| Text          | Dark (#1a1a1a)              | Light (#ffffff)           |
| Grid          | Visible, functional         | None (solid color)        |
| Vibe          | Mathematical paper          | High-contrast animations  |
| Use Case      | Educational, print-friendly | Video animations          |
| Accessibility | High contrast for light     | High contrast for dark    |
| Eye Strain    | Minimal (light backgrounds) | Reduced (less blue light) |
