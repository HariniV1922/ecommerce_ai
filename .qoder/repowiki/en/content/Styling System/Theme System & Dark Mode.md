# Theme System & Dark Mode

<cite>
**Referenced Files in This Document**
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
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
This document explains the theme switching system and dark mode implementation across the client application. It covers how the data-theme attribute mechanism works, how [data-theme='dark'] selectors override CSS variables, the automatic theme switching logic, localStorage persistence, and CSS variable updates. It also details the color scheme differences between light and dark modes, including text colors, background colors, glassmorphism effects, and shadow variations. Finally, it provides implementation examples showing how components adapt to theme changes and guidelines for maintaining theme consistency across all UI elements.

## Project Structure
The theme system spans several layers:
- Global CSS variables and dark mode overrides
- Component-level styling that consumes CSS variables
- Application bootstrap and routing
- Theme toggle logic in the Navbar component
- Persistence via localStorage

```mermaid
graph TB
subgraph "Global Styles"
IC["index.css<br/>CSS variables + [data-theme='dark']"]
CC["components.css<br/>component styles using CSS vars"]
end
subgraph "Runtime"
M["main.jsx<br/>App bootstrap"]
APP["App.jsx<br/>routing + layout"]
NB["Navbar.jsx<br/>theme toggle + localStorage"]
FD["Footer.jsx<br/>uses CSS vars"]
PC["ProductCard.jsx<br/>uses CSS vars"]
LG["Landing.jsx<br/>uses CSS vars"]
DB["Dashboard.jsx<br/>uses CSS vars"]
L["Login.jsx<br/>uses CSS vars"]
S["Signup.jsx<br/>uses CSS vars"]
AC["AuthContext.jsx<br/>auth state (not theme)"]
end
IC --> CC
CC --> NB
CC --> FD
CC --> PC
CC --> LG
CC --> DB
CC --> L
CC --> S
M --> APP
APP --> NB
APP --> FD
APP --> PC
APP --> LG
APP --> DB
APP --> L
APP --> S
NB --> IC
NB --> CC
```

**Diagram sources**
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)

## Core Components
- CSS variables in index.css define the base palette and glassmorphism/shadow tokens.
- [data-theme='dark'] in index.css overrides text/background/glass colors for dark mode.
- Navbar.jsx implements the theme toggle, persists the preference to localStorage, and applies the data-theme attribute to documentElement.
- Components.css consumes CSS variables for backgrounds, borders, shadows, and interactive states.
- Other components (Footer, ProductCard, Landing, Dashboard, Login, Signup) rely on CSS variables for consistent theming.

Key implementation references:
- CSS variables and dark overrides: [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- Component styles consuming CSS variables: [components.css:4-696](file://client/src/styles/components.css#L4-L696)
- Theme toggle and localStorage: [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:4-696](file://client/src/styles/components.css#L4-L696)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

## Architecture Overview
The theme system follows a unidirectional data flow:
- On mount, Navbar reads localStorage to detect the preferred theme.
- When toggled, Navbar writes the new theme to localStorage and sets/removes the data-theme attribute on documentElement.
- index.css responds to the data-theme attribute by overriding CSS variables.
- All components update automatically because they consume CSS variables.

```mermaid
sequenceDiagram
participant U as "User"
participant NB as "Navbar.jsx"
participant LS as "localStorage"
participant DE as "documentElement"
participant CSS as "index.css"
U->>NB : Click theme toggle
NB->>LS : getItem("theme")
NB->>NB : Compute new isDarkMode
NB->>DE : setAttribute("data-theme","dark") or removeAttribute
NB->>LS : setItem("theme","dark"|"light")
CSS-->>NB : [data-theme="dark"] overrides CSS variables
NB-->>U : UI updates via CSS variable consumption
```

**Diagram sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

## Detailed Component Analysis

### CSS Variable System and Dark Mode Overrides
- index.css defines a comprehensive set of CSS variables under :root for primary colors, neutral text/backgrounds, glassmorphism, shadows, radii, transitions, and spacing.
- [data-theme='dark'] selector overrides text and background variables, plus glassmorphism colors and shadows to fit a dark palette.
- body and many components use var(--text-primary), var(--bg-primary), var(--glass-bg), var(--glass-border), var(--glass-shadow), and shadow variables to remain theme-aware.

Implementation highlights:
- Base variables: [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- Dark overrides: [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- Body and transitions: [index.css:73-80](file://client/src/styles/index.css#L73-L80)

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [index.css:73-80](file://client/src/styles/index.css#L73-L80)

### Navbar Theme Toggle
- On mount, Navbar checks localStorage for a saved theme and applies [data-theme='dark'] to documentElement accordingly.
- The toggle switches between dark and light modes, updating localStorage and the data-theme attribute.
- The toggle button icon reflects the current mode.

Implementation highlights:
- Mount effect and initial theme detection: [Navbar.jsx:34-41](file://client/src/components/Navbar.jsx#L34-L41)
- Toggle handler and localStorage persistence: [Navbar.jsx:43-52](file://client/src/components/Navbar.jsx#L43-L52)
- Theme toggle button rendering: [Navbar.jsx:107-116](file://client/src/components/Navbar.jsx#L107-L116)

```mermaid
flowchart TD
Start(["Mount Navbar"]) --> Load["Load 'theme' from localStorage"]
Load --> IsDark{"Is 'dark'?"}
IsDark --> |Yes| ApplyDark["Set data-theme='dark' on documentElement"]
IsDark --> |No| NoAction["No action"]
ApplyDark --> End(["Render"])
NoAction --> End
subgraph "User clicks toggle"
TStart(["Click theme toggle"]) --> UpdateState["Flip isDarkMode"]
UpdateState --> Persist{"isDarkMode ?"}
Persist --> |true| SetDark["Set data-theme='dark' and localStorage='dark'"]
Persist --> |false| RemoveAttr["Remove data-theme and localStorage='light'"]
SetDark --> TEnd(["UI updates"])
RemoveAttr --> TEnd
end
```

**Diagram sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

### Component Styling Consistency
Components consistently consume CSS variables for:
- Backgrounds: var(--bg-primary), var(--bg-secondary), var(--bg-tertiary)
- Text: var(--text-primary), var(--text-secondary), var(--text-muted)
- Glassmorphism: var(--glass-bg), var(--glass-border), var(--glass-shadow)
- Shadows: var(--shadow-sm), var(--shadow-md), var(--shadow-lg)
- Borders and radii: var(--radius-sm), var(--radius-md), var(--radius-lg), var(--radius-xl)

Examples across components:
- Navbar: [components.css:4-25](file://client/src/styles/components.css#L4-L25)
- Footer: [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- ProductCard: [components.css:453-661](file://client/src/styles/components.css#L453-L661)
- Buttons and forms: [components.css:145-288](file://client/src/styles/components.css#L145-L288)
- Body and transitions: [index.css:73-80](file://client/src/styles/index.css#L73-L80)

**Section sources**
- [components.css:4-696](file://client/src/styles/components.css#L4-L696)
- [index.css:73-80](file://client/src/styles/index.css#L73-L80)

### Automatic Theme Switching Logic
- Initial load: Navbar reads localStorage and applies the appropriate data-theme attribute.
- Runtime: Clicking the toggle updates localStorage and toggles the data-theme attribute.
- CSS reacts to the attribute change by overriding variables, causing immediate visual updates.

References:
- Initial detection and application: [Navbar.jsx:34-41](file://client/src/components/Navbar.jsx#L34-L41)
- Attribute manipulation and persistence: [Navbar.jsx:43-52](file://client/src/components/Navbar.jsx#L43-L52)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

### CSS Variable Updates and Selector Specificity
- index.css uses [data-theme='dark'] to override variables scoped to dark mode.
- Component selectors (e.g., .navbar-scrolled) also adapt to dark mode using the same attribute selector pattern.
- This ensures both global and component-specific dark-mode variants are applied consistently.

References:
- Dark mode variable overrides: [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- Component dark variant: [components.css:23-25](file://client/src/styles/components.css#L23-L25)

**Section sources**
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:23-25](file://client/src/styles/components.css#L23-L25)

### Color Scheme Differences Between Light and Dark Modes
- Text colors: Primary, secondary, and muted text adjust contrast for readability in dark mode.
- Background colors: Primary, secondary, and tertiary backgrounds invert to darker tones in dark mode.
- Glassmorphism: Background, border, and shadow of glass-like elements change to maintain translucency and depth.
- Shadows: Soft shadows become more opaque in dark mode to preserve definition.

References:
- Light defaults: [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- Dark overrides: [index.css:47-58](file://client/src/styles/index.css#L47-L58)

**Section sources**
- [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

### Component Adaptation to Theme Changes
- Navbar: Uses CSS variables for background, border, and hover states; adapts scrolled state with dark-specific background.
- Footer: Consumes CSS variables for background, links, and inputs; maintains consistent contrast.
- ProductCard: Relies on CSS variables for background, borders, and hover effects; badges and buttons adapt automatically.
- Forms and buttons: Use CSS variables for backgrounds, borders, and focus states; transitions are theme-aware.

References:
- Navbar: [components.css:4-25](file://client/src/styles/components.css#L4-L25)
- Footer: [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- ProductCard: [components.css:453-661](file://client/src/styles/components.css#L453-L661)
- Forms/buttons: [components.css:145-288](file://client/src/styles/components.css#L145-L288)

**Section sources**
- [components.css:4-696](file://client/src/styles/components.css#L4-L696)

### Guidelines for Maintaining Theme Consistency
- Always use CSS variables for colors, backgrounds, borders, shadows, and radii.
- Prefer component selectors that inherit from global variables rather than hardcoding colors.
- When adding new components, ensure they use CSS variables and avoid ad-hoc color literals.
- Test both light and dark modes after changes to verify contrast and readability.

References:
- Global variables: [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- Dark overrides: [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- Component usage: [components.css:4-696](file://client/src/styles/components.css#L4-L696)

**Section sources**
- [index.css:4-45](file://client/src/styles/index.css#L4-L45)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:4-696](file://client/src/styles/components.css#L4-L696)

## Dependency Analysis
- Navbar depends on localStorage and documentElement attributes to manage theme state.
- index.css depends on the presence of the data-theme attribute to apply dark-mode overrides.
- All components depend on CSS variables defined in index.css and styled in components.css.

```mermaid
graph LR
NB["Navbar.jsx"] --> LS["localStorage"]
NB --> DE["documentElement"]
DE --> IC["index.css"]
IC --> CC["components.css"]
CC --> NB
CC --> FD["Footer.jsx"]
CC --> PC["ProductCard.jsx"]
CC --> LG["Landing.jsx"]
CC --> DB["Dashboard.jsx"]
CC --> L["Login.jsx"]
CC --> S["Signup.jsx"]
```

**Diagram sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:4-696](file://client/src/styles/components.css#L4-L696)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:4-696](file://client/src/styles/components.css#L4-L696)

## Performance Considerations
- CSS variable updates are instantaneous and do not trigger heavy reflows.
- Using [data-theme='dark'] selectors avoids JavaScript-driven DOM mutations for colors.
- Glassmorphism and shadows are computed via CSS variables; keep values minimal to avoid unnecessary GPU work.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Theme does not persist across reloads
  - Ensure localStorage key is 'theme' and values are 'light' or 'dark'.
  - Verify Navbar effect runs on mount and writes to localStorage.
  - References: [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

- Dark mode not applying to all components
  - Confirm components use CSS variables instead of hardcoded colors.
  - Verify [data-theme='dark'] overrides are present in index.css.
  - References: [index.css:47-58](file://client/src/styles/index.css#L47-L58), [components.css:4-696](file://client/src/styles/components.css#L4-L696)

- Scroll behavior and navbar scrolled state
  - Navbar adjusts background on scroll; ensure .navbar-scrolled and dark variant are defined.
  - References: [components.css:18-25](file://client/src/styles/components.css#L18-L25)

- Auth context unrelated to theme
  - AuthContext manages user state and does not affect theme; ensure theme logic remains in Navbar.
  - References: [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:18-25](file://client/src/styles/components.css#L18-L25)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Conclusion
The theme system leverages CSS variables and the [data-theme='dark'] attribute to provide a seamless, consistent dark mode experience. Navbar.jsx orchestrates theme persistence and application, while index.css and components.css ensure all UI elements adapt automatically. Following the guidelines outlined here will help maintain visual coherence and accessibility across light and dark modes.