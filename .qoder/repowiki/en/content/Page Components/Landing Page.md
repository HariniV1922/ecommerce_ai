# Landing Page

<cite>
**Referenced Files in This Document**
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [pages.css](file://client/src/styles/pages.css)
- [components.css](file://client/src/styles/components.css)
- [package.json](file://client/package.json)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Project Structure](#project-structure)
3. [Core Components](#core-components)
4. [Architecture Overview](#architecture-overview)
5. [Detailed Component Analysis](#detailed-component-analysis)
6. [Dependency Analysis](#dependency-analysis)
7. [Performance Considerations](#performance-considerations)
8. [Troubleshooting Guide](#troubleshooting-guide)
9. [Conclusion](#conclusion)

## Introduction
This document provides comprehensive documentation for the Landing page component. It covers the hero section with animated text elements, gradient backgrounds, and floating cards; the features section showcasing four eco-friendly benefits with Lucide React icons; the categories section with grid layout and overlay effects; the featured products section including ProductCard integration and responsive product grid; and the call-to-action sections with animated entrance effects using Framer Motion. It also documents component structure, state management for animations, responsive design patterns, and performance considerations for image loading, along with examples of motion configurations, viewport-based animations, and scroll-triggered effects.

## Project Structure
The Landing page is implemented as a single-page React component that composes reusable UI elements and integrates with shared styles. The primary dependencies are React, Framer Motion for animations, and Lucide React for icons.

```mermaid
graph TB
subgraph "Client Application"
A["Landing.jsx<br/>Main landing page component"]
B["ProductCard.jsx<br/>Reusable product card"]
C["pages.css<br/>Landing and page-specific styles"]
D["components.css<br/>Shared component styles"]
E["package.json<br/>Dependencies: react, framer-motion, lucide-react"]
end
A --> B
A --> C
B --> D
A --> E
B --> E
```

**Diagram sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [pages.css:1-1285](file://client/src/styles/pages.css#L1-L1285)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [package.json:1-25](file://client/package.json#L1-L25)

**Section sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [package.json:11-16](file://client/package.json#L11-L16)

## Core Components
- Landing page container with hero, features, categories, products, and CTA sections.
- ProductCard component for rendering individual products with hover states, quick view, and wishlist interactions.
- Shared styles for responsive grids, gradients, overlays, and glassmorphism effects.

Key responsibilities:
- Landing.jsx orchestrates animations, data-driven sections, and responsive layouts.
- ProductCard.jsx encapsulates product rendering, state for likes and hover, and motion-driven interactions.

**Section sources**
- [Landing.jsx:16-344](file://client/src/pages/Landing.jsx#L16-L344)
- [ProductCard.jsx:5-139](file://client/src/components/ProductCard.jsx#L5-L139)

## Architecture Overview
The Landing page uses a composition-first approach:
- Sections are rendered as semantic HTML elements with motion wrappers for entrance animations.
- ProductCard is embedded inside the products grid, inheriting shared styles and motion behavior.
- CSS modules define responsive grids and visual themes (gradients, overlays, glassmorphism).

```mermaid
graph TB
L["Landing.jsx"]
H["Hero Section<br/>Animated text + floating cards"]
F["Features Section<br/>Icons + viewport animations"]
Cat["Categories Section<br/>Grid + overlay effects"]
P["Products Section<br/>Grid + ProductCard"]
CTA["CTA Section<br/>Gradient + entrance animation"]
L --> H
L --> F
L --> Cat
L --> P
L --> CTA
P --> PC["ProductCard.jsx"]
```

**Diagram sources**
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)
- [ProductCard.jsx:24-135](file://client/src/components/ProductCard.jsx#L24-L135)

## Detailed Component Analysis

### Hero Section
The hero section combines gradient backgrounds, pattern overlays, animated text, and floating cards.

- Background:
  - Gradient overlay and radial pattern background for depth.
- Content:
  - Animated hero text with staggered entrance (badge, headline, description, buttons, stats).
  - Hero image with floating cards positioned absolutely for a layered effect.
- Animations:
  - Initial and animate states with duration and delays.
  - Scale and opacity transitions for the hero image.

```mermaid
sequenceDiagram
participant V as "Viewport"
participant Hero as "Hero Section"
participant Text as "Text Elements"
participant Img as "Hero Image"
participant Cards as "Floating Cards"
V->>Hero : "Render section"
Hero->>Text : "Initial opacity/y : 0"
Hero->>Img : "Initial opacity/scale : 0"
Hero->>Cards : "Initial opacity : 0"
Note over Text : "Staggered animations with delays"
Text->>Text : "Animate opacity/y to 1"
Img->>Img : "Animate opacity/scale to 1"
Cards->>Cards : "Animate opacity to 1"
```

**Diagram sources**
- [Landing.jsx:118-224](file://client/src/pages/Landing.jsx#L118-L224)

Key motion configurations:
- Staggered entrance for hero text elements using transition delays.
- Scale and opacity for hero image with a longer duration.
- Floating cards with opacity fade-in.

Responsive patterns:
- On small screens, hero content stacks vertically, and floating cards are hidden to preserve readability.

**Section sources**
- [Landing.jsx:118-224](file://client/src/pages/Landing.jsx#L118-L224)
- [pages.css:18-166](file://client/src/styles/pages.css#L18-L166)

### Features Section
The features section displays four benefit cards with Lucide React icons and viewport-triggered animations.

- Data-driven features array defines icon, title, and description.
- Each card animates into view when scrolled into viewport, with a staggered delay.
- Hover effects enhance interactivity.

```mermaid
flowchart TD
Start(["Render Features"]) --> Map["Map features array"]
Map --> ForEach["For each feature"]
ForEach --> Init["Initial: opacity/y 0"]
Init --> Viewport["whileInView: opacity/y 1"]
Viewport --> Delay["Delay: index * 0.1s"]
Delay --> Icon["Render icon component"]
Icon --> End(["Card visible"])
```

**Diagram sources**
- [Landing.jsx:227-248](file://client/src/pages/Landing.jsx#L227-L248)

Motion configuration highlights:
- Initial and whileInView states for entrance.
- viewport once flag to prevent repeated animations.
- Staggered delays for a cascading effect.

**Section sources**
- [Landing.jsx:84-105](file://client/src/pages/Landing.jsx#L84-L105)
- [Landing.jsx:230-245](file://client/src/pages/Landing.jsx#L230-L245)
- [pages.css:169-217](file://client/src/styles/pages.css#L169-L217)

### Categories Section
The categories section presents a grid of category cards with overlay effects and hover scaling.

- Grid layout with four columns on larger screens.
- Each card contains an image with a top-to-bottom gradient overlay and centered label.
- Hover scaling transforms the underlying image for subtle engagement.

```mermaid
flowchart TD
StartCat(["Render Categories"]) --> Header["Section header with viewport animation"]
Header --> Grid["Categories grid"]
Grid --> ForEachCat["For each category"]
ForEachCat --> CardInit["Initial: opacity/scale 0"]
CardInit --> CardView["whileInView: opacity/scale 1"]
CardView --> Overlay["Image with overlay"]
Overlay --> Label["Centered label"]
Label --> EndCat(["Card visible"])
```

**Diagram sources**
- [Landing.jsx:250-282](file://client/src/pages/Landing.jsx#L250-L282)

Responsive behavior:
- Columns reduce to two on medium screens and single column on small screens.

**Section sources**
- [Landing.jsx:107-114](file://client/src/pages/Landing.jsx#L107-L114)
- [Landing.jsx:264-279](file://client/src/pages/Landing.jsx#L264-L279)
- [pages.css:219-284](file://client/src/styles/pages.css#L219-L284)

### Featured Products Section
The products section renders a responsive grid of ProductCard components and a secondary call-to-action.

- Section header with a badge and viewport animation.
- Products grid with three columns on large screens, reduced on smaller screens.
- Each ProductCard receives an index for staggered entrance.

```mermaid
sequenceDiagram
participant ProdSec as "Products Section"
participant Header as "Section Header"
participant Grid as "Products Grid"
participant Card as "ProductCard"
ProdSec->>Header : "Viewport animation"
ProdSec->>Grid : "Render grid"
Grid->>Card : "Map products with index"
Card->>Card : "Initial : opacity/y 0"
Card->>Card : "whileInView : opacity/y 1"
Card->>Card : "Transition delay : index * 0.1"
```

**Diagram sources**
- [Landing.jsx:284-316](file://client/src/pages/Landing.jsx#L284-L316)
- [ProductCard.jsx:24-34](file://client/src/components/ProductCard.jsx#L24-L34)

ProductCard internals:
- State for liked and hovered states.
- Motion-driven badge, quick view overlay, and hover interactions.
- Lazy-loading images for performance.

**Section sources**
- [Landing.jsx:298-302](file://client/src/pages/Landing.jsx#L298-L302)
- [ProductCard.jsx:5-139](file://client/src/components/ProductCard.jsx#L5-L139)
- [components.css:451-661](file://client/src/styles/components.css#L451-L661)

### Call-to-Action Sections
Two CTA sections use viewport-triggered entrance animations and gradient backgrounds.

- First CTA: Centered content with gradient background and SVG pattern.
- Second CTA: Secondary action button styled with elevated shadow and hover lift.

```mermaid
flowchart TD
StartCTA(["Render CTA"]) --> HeaderCTA["Section header with viewport animation"]
HeaderCTA --> Content["Centered content"]
Content --> Button["Primary CTA button"]
Button --> EndCTA(["CTA visible"])
```

**Diagram sources**
- [Landing.jsx:318-338](file://client/src/pages/Landing.jsx#L318-L338)
- [pages.css:314-359](file://client/src/styles/pages.css#L314-L359)

**Section sources**
- [Landing.jsx:318-338](file://client/src/pages/Landing.jsx#L318-L338)
- [pages.css:314-359](file://client/src/styles/pages.css#L314-L359)

## Dependency Analysis
External dependencies and their roles:
- React: Core framework for component rendering.
- Framer Motion: Animation library enabling motion primitives and viewport-based triggers.
- Lucide React: Icons used in hero badges, features, and product actions.

```mermaid
graph LR
R["React"] --> LComp["Landing.jsx"]
FM["Framer Motion"] --> LComp
FM --> PC["ProductCard.jsx"]
LR["Lucide React"] --> LComp
LR --> PC
```

**Diagram sources**
- [package.json:11-16](file://client/package.json#L11-L16)
- [Landing.jsx:1-14](file://client/src/pages/Landing.jsx#L1-L14)
- [ProductCard.jsx:1-4](file://client/src/components/ProductCard.jsx#L1-L4)

**Section sources**
- [package.json:11-16](file://client/package.json#L11-L16)

## Performance Considerations
- Lazy loading: Product images use lazy loading to defer offscreen resources.
- Staggered animations: Controlled via index-based delays to avoid heavy layout thrashing.
- Viewport animations: Using whileInView with once prevents re-triggering on scroll.
- CSS transitions: Prefer CSS transforms and opacity for GPU-accelerated animations.
- Image optimization: Images are served via Unsplash with crop and dimension parameters; consider native lazy loading and modern formats for improved performance.

**Section sources**
- [ProductCard.jsx:69](file://client/src/components/ProductCard.jsx#L69)
- [Landing.jsx:234-236](file://client/src/pages/Landing.jsx#L234-L236)
- [Landing.jsx:268-270](file://client/src/pages/Landing.jsx#L268-L270)
- [Landing.jsx:28-33](file://client/src/pages/Landing.jsx#L28-L33)

## Troubleshooting Guide
Common issues and resolutions:
- Animations not triggering:
  - Verify viewport configuration and ensure the element enters the viewport.
  - Confirm once flag is set appropriately to avoid repeated triggers.
- Staggered animations feel too fast or slow:
  - Adjust delay increments and transition durations.
- Hover interactions not smooth:
  - Ensure transforms and opacity are used for motion to leverage GPU acceleration.
- Floating cards not visible on small screens:
  - Floating cards are intentionally hidden on small screens via media queries to maintain readability.

**Section sources**
- [Landing.jsx:234-236](file://client/src/pages/Landing.jsx#L234-L236)
- [Landing.jsx:268-270](file://client/src/pages/Landing.jsx#L268-L270)
- [pages.css:415-417](file://client/src/styles/pages.css#L415-L417)

## Conclusion
The Landing page component demonstrates a cohesive blend of motion-driven UX, responsive design, and modular composition. It leverages Framer Motion for entrance animations and viewport triggers, Lucide React for consistent iconography, and shared CSS modules for theme and responsiveness. The ProductCard component encapsulates interactive product rendering, while the landing sections showcase gradient backgrounds, overlays, and staggered animations to create an engaging user experience across devices.