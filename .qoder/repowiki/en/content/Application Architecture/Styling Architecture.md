# Styling Architecture

<cite>
**Referenced Files in This Document**
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [vite.config.js](file://client/vite.config.js)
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
This document describes the styling architecture and CSS strategy for the client application. It explains the modular CSS approach with separate files for components and pages, the CSS custom properties system for theme management, responsive design with a mobile-first approach, and styling patterns for dark/light theme switching, component-specific styling, and global styles. It also documents architecture principles, naming conventions, maintainability strategies, and performance considerations for CSS delivery.

## Project Structure
The styling system is organized into three primary CSS files:
- Global base styles and variables: index.css
- Component-specific styles: components.css
- Page-specific styles: pages.css

These are imported in the application entry point and App component to ensure consistent cascading and scoping.

```mermaid
graph TB
subgraph "Entry Point"
M["main.jsx"]
A["App.jsx"]
end
subgraph "Styles"
I["index.css"]
C["components.css"]
P["pages.css"]
end
M --> I
M --> A
A --> C
A --> P
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-17](file://client/src/App.jsx#L15-L17)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-17](file://client/src/App.jsx#L15-L17)

## Core Components
- CSS custom properties system: Centralized color tokens, shadows, radii, transitions, spacing, and container widths defined in the root scope and theme-aware variants under a data attribute selector.
- Global reset and utilities: Normalize margins/padding, typography defaults, button/input resets, and reusable utility classes.
- Component library: Reusable UI primitives (buttons, forms, loading states) with consistent variants and hover/focus states.
- Layout containers: App container, main content area, and responsive container utilities.
- Dark/light theme switching: A data attribute on the root element toggles theme-specific variables.

Key implementation references:
- Variables and dark mode: [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- Global reset and utilities: [index.css:60-132](file://client/src/styles/index.css#L60-L132)
- Buttons and form utilities: [index.css:145-288](file://client/src/styles/index.css#L145-L288)
- Component styles (Navbar): [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- Component styles (Footer): [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- Component styles (ProductCard): [components.css:453-696](file://client/src/styles/components.css#L453-L696)
- Page styles (Landing): [pages.css:4-428](file://client/src/styles/pages.css#L4-L428)
- Page styles (Auth): [pages.css:433-786](file://client/src/styles/pages.css#L433-L786)
- Page styles (Dashboard): [pages.css:789-1285](file://client/src/styles/pages.css#L789-L1285)

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [index.css:60-132](file://client/src/styles/index.css#L60-L132)
- [index.css:145-288](file://client/src/styles/index.css#L145-L288)
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- [components.css:453-696](file://client/src/styles/components.css#L453-L696)
- [pages.css:4-428](file://client/src/styles/pages.css#L4-L428)
- [pages.css:433-786](file://client/src/styles/pages.css#L433-L786)
- [pages.css:789-1285](file://client/src/styles/pages.css#L789-L1285)

## Architecture Overview
The styling architecture follows a modular, layered approach:
- Base layer: index.css defines CSS custom properties, global reset, and shared utilities.
- Component layer: components.css encapsulates reusable UI components with scoped selectors.
- Page layer: pages.css applies layout-specific styles and page-level animations/transitions.
- Theming: A data attribute on the root element switches theme variables for dark mode.

```mermaid
graph TB
Root["HTML Root<br/>data-theme='dark'"] --> Vars["CSS Variables<br/>index.css"]
Vars --> Body["Body & Elements<br/>index.css"]
Body --> Comp["Components<br/>components.css"]
Body --> Pages["Pages<br/>pages.css"]
Nav["Navbar<br/>Navbar.jsx"] --> Comp
Foot["Footer<br/>Footer.jsx"] --> Comp
Prod["ProductCard<br/>ProductCard.jsx"] --> Comp
Land["Landing<br/>Landing.jsx"] --> Pages
Auth["Login/Signup<br/>Login.jsx/Signup.jsx"] --> Pages
Dash["Dashboard<br/>Dashboard.jsx"] --> Pages
```

**Diagram sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [index.css:60-132](file://client/src/styles/index.css#L60-L132)
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- [components.css:453-696](file://client/src/styles/components.css#L453-L696)
- [pages.css:4-428](file://client/src/styles/pages.css#L4-L428)
- [pages.css:433-786](file://client/src/styles/pages.css#L433-L786)
- [pages.css:789-1285](file://client/src/styles/pages.css#L789-L1285)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

## Detailed Component Analysis

### CSS Custom Properties System
- Purpose: Centralize design tokens to enable consistent theming and easy maintenance.
- Structure:
  - Primary and neutral colors
  - Glassmorphism tokens
  - Shadow presets
  - Border radius presets
  - Transition timing presets
  - Spacing and container width
  - Navbar height
- Dark mode:
  - A dedicated selector targets the root element when a data attribute indicates dark mode, overriding color tokens.

Implementation highlights:
- Variable definitions: [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- Dark mode overrides: [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- Usage across components: [components.css:10-15](file://client/src/styles/components.css#L10-L15), [components.css:236-239](file://client/src/styles/components.css#L236-L239)

**Section sources**
- [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:10-15](file://client/src/styles/components.css#L10-L15)
- [components.css:236-239](file://client/src/styles/components.css#L236-L239)

### Dark/Light Theme Switching
- Mechanism: The Navbar component reads a saved preference from local storage and toggles a data attribute on the HTML root element. This triggers CSS variable overrides defined in the base stylesheet.
- Persistence: Local storage is used to remember the user’s choice across sessions.
- Visual feedback: The toggle icon flips between sun and moon depending on the current theme.

```mermaid
sequenceDiagram
participant U as "User"
participant N as "Navbar.jsx"
participant D as "DOM Root"
participant CSS as "index.css"
U->>N : Click theme toggle
N->>N : Update state and localStorage
N->>D : Set/remove data-theme attribute
D->>CSS : Apply dark-mode variable overrides
CSS-->>U : Visual theme change
```

**Diagram sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

### Component-Specific Styling Patterns
- Navbar:
  - Fixed positioning, glassmorphism backdrop, and responsive desktop/mobile menus.
  - Theme-aware scrolled state and hover effects.
  - Media queries for mobile responsiveness.
- Footer:
  - Multi-column grid layout, brand section, links, newsletter form, and social icons.
  - Responsive grid adjustments for tablet and mobile.
- ProductCard:
  - Image overlay with quick view, badge system, and wishlist toggle.
  - Hover animations and pricing badges.

```mermaid
flowchart TD
Start(["Component Mount"]) --> CheckTheme["Check saved theme in localStorage"]
CheckTheme --> ApplyAttr{"Has dark theme?"}
ApplyAttr --> |Yes| SetDark["Set data-theme='dark' on root"]
ApplyAttr --> |No| RemoveDark["Remove data-theme from root"]
SetDark --> UseVars["Use dark-mode CSS variables"]
RemoveDark --> UseVars
UseVars --> RenderUI["Render themed UI"]
RenderUI --> End(["Interactive UI"])
```

**Diagram sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

**Section sources**
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- [components.css:453-696](file://client/src/styles/components.css#L453-L696)

### Page-Level Styling and Layout
- Landing page:
  - Hero with gradient and floating cards, features grid, categories grid, products grid, and CTA section.
  - Responsive adjustments for tablets and phones.
- Authentication pages:
  - Two-column layout with brand side and form side, form validation states, password strength indicator, and social login options.
  - Responsive adjustments for smaller screens.
- Dashboard:
  - Sidebar navigation with profile and actions, main content grid with stats, recent orders, achievements, and eco impact section.

```mermaid
graph TB
L["Landing.jsx"] --> LP["pages.css: Landing styles"]
LG["Login.jsx"] --> AP["pages.css: Auth styles"]
SG["Signup.jsx"] --> AP
DB["Dashboard.jsx"] --> DP["pages.css: Dashboard styles"]
LP --> R1["Responsive: 992px, 576px"]
AP --> R2["Responsive: 992px, 576px"]
DP --> R3["Responsive: various grids"]
```

**Diagram sources**
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)
- [Login.jsx:96-280](file://client/src/pages/Login.jsx#L96-L280)
- [Signup.jsx:139-414](file://client/src/pages/Signup.jsx#L139-L414)
- [Dashboard.jsx:123-300](file://client/src/pages/Dashboard.jsx#L123-L300)
- [pages.css:4-428](file://client/src/styles/pages.css#L4-L428)
- [pages.css:433-786](file://client/src/styles/pages.css#L433-L786)
- [pages.css:789-1285](file://client/src/styles/pages.css#L789-L1285)

**Section sources**
- [pages.css:4-428](file://client/src/styles/pages.css#L4-L428)
- [pages.css:433-786](file://client/src/styles/pages.css#L433-L786)
- [pages.css:789-1285](file://client/src/styles/pages.css#L789-L1285)

### Responsive Design and Mobile-First Approach
- Breakpoints:
  - 992px: Adjusts hero, features, categories, products grids and auth layout.
  - 576px: Further refines hero, stats, floating cards, and grid layouts; auth form options stack vertically.
- Implementation:
  - Media queries in index.css target buttons and form elements.
  - Media queries in components.css and pages.css adjust component and page layouts respectively.
- Mobile-first:
  - Default styles assume mobile, with progressively larger layouts for wider screens.

**Section sources**
- [index.css:361-368](file://client/src/styles/index.css#L361-L368)
- [components.css:217-230](file://client/src/styles/components.css#L217-L230)
- [pages.css:360-428](file://client/src/styles/pages.css#L360-L428)
- [pages.css:756-786](file://client/src/styles/pages.css#L756-L786)

### Naming Conventions and Maintainability
- Modular organization:
  - index.css: globals, variables, utilities
  - components.css: reusable UI components
  - pages.css: page-specific layouts and sections
- Consistent class naming:
  - Component-level blocks (e.g., .navbar, .footer, .product-card)
  - Modifier variants (e.g., .btn-primary, .btn-secondary, .btn-outline)
  - Responsive modifiers via media queries
- Scoping:
  - Component classes avoid global conflicts; page classes apply to page containers.
- Extensibility:
  - New components add styles to components.css; new pages add styles to pages.css.

**Section sources**
- [index.css:127-140](file://client/src/styles/index.css#L127-L140)
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- [pages.css:4-428](file://client/src/styles/pages.css#L4-L428)

## Dependency Analysis
The application imports styles in a specific order to ensure proper cascade and scoping.

```mermaid
graph LR
I["index.css"] --> |imported by| M["main.jsx"]
M --> A["App.jsx"]
A --> C["components.css"]
A --> P["pages.css"]
```

**Diagram sources**
- [main.jsx:4](file://client/src/main.jsx#L4)
- [App.jsx:16-17](file://client/src/App.jsx#L16-L17)

**Section sources**
- [main.jsx:4](file://client/src/main.jsx#L4)
- [App.jsx:16-17](file://client/src/App.jsx#L16-L17)

## Performance Considerations
- CSS delivery:
  - Current build uses Vite with React plugin; CSS is bundled and served as part of the JavaScript bundle by default. There is no explicit critical CSS extraction configured.
- Recommendations:
  - Extract critical CSS for above-the-fold content and defer non-critical CSS to improve First Contentful Paint.
  - Consider CSS-in-JS or CSS modules for component-scoped styles to minimize global CSS and reduce specificity conflicts.
  - Use CSS custom property fallbacks and avoid excessive reflows by minimizing layout-affecting properties in theme toggles.
  - Optimize images and SVGs used in backgrounds and icons to reduce render-blocking resources.
- Build configuration:
  - Vite configuration is minimal; consider adding post-processing steps for minification and tree-shaking if needed.

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Troubleshooting Guide
- Theme not applying:
  - Verify the data attribute is set on the root element and that the dark mode variables are defined.
  - Check for conflicting styles that override theme variables.
- Responsive styles not triggering:
  - Ensure media queries are placed after base styles and that breakpoints match device widths.
  - Confirm that container classes are applied to parent elements.
- Component styles not loading:
  - Verify imports in main.jsx and App.jsx are present and correct.
  - Check for typos in class names and ensure components use the intended selectors.

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [index.css:361-368](file://client/src/styles/index.css#L361-L368)
- [main.jsx:4](file://client/src/main.jsx#L4)
- [App.jsx:16-17](file://client/src/App.jsx#L16-L17)

## Conclusion
The styling architecture employs a modular, theme-aware CSS strategy with a clear separation of concerns across base, component, and page layers. The CSS custom properties system enables consistent theming and easy customization. The mobile-first approach with targeted media queries ensures responsive experiences across devices. While the current build bundles CSS with JavaScript, adopting critical CSS extraction and component-scoped styles can further enhance performance and maintainability for larger applications.