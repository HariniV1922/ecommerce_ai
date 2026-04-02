# Custom Properties & Design Tokens

<cite>
**Referenced Files in This Document**
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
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
10. [Appendices](#appendices)

## Introduction
This document explains the CSS custom properties system and design tokens used across the application. It details the color palette (including primary, secondary, and neutral colors with dark mode variants), typography scales, spacing system, border radius values, transition durations, and shadow configurations. It also demonstrates how design tokens are structured using CSS variables and how they enable consistent theming across components and pages. Finally, it provides guidelines for extending the design system with new tokens.

## Project Structure
The design system is centralized in the global stylesheet and consumed by components and pages through CSS class names and CSS variables.

```mermaid
graph TB
A["main.jsx<br/>Entry point"] --> B["App.jsx<br/>Routing & layout"]
B --> C["styles/index.css<br/>Design tokens & base styles"]
B --> D["styles/components.css<br/>Component styles"]
B --> E["styles/pages.css<br/>Page styles"]
D --> F["Navbar.jsx<br/>Uses design tokens"]
D --> G["Footer.jsx<br/>Uses design tokens"]
C --> H["CSS Variables<br/>:root & [data-theme='dark']"]
H --> I["Components & Pages<br/>via var(--token)"]
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-17](file://client/src/App.jsx#L15-L17)
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [Navbar.jsx:17-52](file://client/src/components/Navbar.jsx#L17-L52)
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-17](file://client/src/App.jsx#L15-L17)

## Core Components
This section documents the design tokens and how they are organized and applied.

- Color Palette
  - Primary colors: defined as CSS variables for light mode and used consistently across components and pages.
  - Secondary color: used for backgrounds and secondary actions.
  - Neutral colors: text colors, background colors, and muted accents.
  - Dark mode variants: applied via a selector targeting the root element’s theme attribute.

- Typography Scale
  - Base font family and body font size are set globally.
  - Headings and text sizes are defined in pages and components using relative units and clamp for responsiveness.

- Spacing System
  - Container width and navbar height are defined as tokens and used to compute responsive layouts.

- Border Radius Values
  - Small, medium, large, and extra-large radii are standardized for consistent rounded corners.

- Transition Durations
  - Fast, normal, and slow transitions are defined for interactive states.

- Shadow Configurations
  - Light, medium, and heavy shadows are defined for cards, buttons, and floating elements.

- Glassmorphism Tokens
  - Background, border, and shadow tokens for frosted-glass effects.

How tokens are used:
- Components and pages reference tokens using the var() function.
- Dark mode toggling switches the root theme attribute, which rebinds tokens to dark variants.

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

## Architecture Overview
The design system is a layered approach:
- Global tokens in the root stylesheet define the base palette and utilities.
- Components consume tokens to render consistent visuals.
- Pages apply tokens to layout and typography.
- Dark mode is toggled at the root level, affecting all tokens.

```mermaid
graph TB
subgraph "Global Layer"
R[":root<br/>CSS Variables"]
T["[data-theme='dark']<br/>Dark Overrides"]
end
subgraph "Consumption Layer"
N["Navbar.jsx<br/>var(--tokens)"]
F["Footer.jsx<br/>var(--tokens)"]
P["Pages<br/>var(--tokens)"]
end
R --> N
R --> F
R --> P
T --> N
T --> F
T --> P
```

**Diagram sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [Navbar.jsx:17-52](file://client/src/components/Navbar.jsx#L17-L52)
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)

## Detailed Component Analysis

### Color Palette and Dark Mode
- Primary colors
  - Light mode: primary color, lighter primary, darker primary.
  - Used for gradients, highlights, and interactive states.
- Secondary color
  - Used for secondary backgrounds and secondary actions.
- Neutral colors
  - Text colors, background colors, and muted accents.
- Dark mode
  - Dark variants override text, backgrounds, and glass tokens.

Implementation highlights:
- Tokens are declared in the root and overridden under the dark theme selector.
- Components reference tokens directly, so switching themes automatically applies dark variants.

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

### Typography Scale
- Body font family and base font size are defined globally.
- Headings and content sizes are defined in pages and components using relative units and clamp for responsive scaling.
- Links and form labels use text color tokens for consistent readability.

**Section sources**
- [index.css:73-80](file://client/src/styles/index.css#L73-L80)
- [pages.css:65-85](file://client/src/styles/pages.css#L65-L85)
- [components.css:222-231](file://client/src/styles/components.css#L222-L231)

### Spacing System
- Container width and navbar height are defined as tokens.
- Components and pages use these tokens to compute responsive layouts and paddings.

**Section sources**
- [index.css:43-45](file://client/src/styles/index.css#L43-L45)
- [pages.css:4-6](file://client/src/styles/pages.css#L4-L6)
- [components.css:10-11](file://client/src/styles/components.css#L10-L11)

### Border Radius Values
- Small, medium, large, and extra-large radii are defined and used across components for consistent rounded corners.

**Section sources**
- [index.css:31-36](file://client/src/styles/index.css#L31-L36)
- [components.css:454-460](file://client/src/styles/components.css#L454-L460)

### Transition Durations
- Fast, normal, and slow transitions are defined for consistent motion behavior across interactive elements.

**Section sources**
- [index.css:37-41](file://client/src/styles/index.css#L37-L41)
- [components.css:153-155](file://client/src/styles/components.css#L153-L155)

### Shadow Configurations
- Light, medium, and heavy shadows are defined and applied to cards, buttons, and floating elements.

**Section sources**
- [index.css:26-30](file://client/src/styles/index.css#L26-L30)
- [components.css:457-465](file://client/src/styles/components.css#L457-L465)

### Glassmorphism Tokens
- Glass background, border, and shadow tokens are defined and used for frosted-glass effects in navigation and cards.

**Section sources**
- [index.css:21-25](file://client/src/styles/index.css#L21-L25)
- [components.css:11-15](file://client/src/styles/components.css#L11-L15)

### Dark Mode Implementation
- The dark theme is toggled by setting/removing a theme attribute on the root element.
- Components and pages react to the theme change by consuming the dark-mode tokens.

```mermaid
sequenceDiagram
participant U as "User"
participant NB as "Navbar.jsx"
participant DOC as "documentElement"
participant CSS as "index.css"
U->>NB : Click theme toggle
NB->>DOC : setAttribute('data-theme','dark')
CSS-->>NB : Apply dark tokens
NB-->>U : UI updates with dark theme
```

**Diagram sources**
- [Navbar.jsx:43-52](file://client/src/components/Navbar.jsx#L43-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

### Example Usage in Components
- Buttons
  - Background gradients and hover states use primary color tokens.
  - Outline and secondary buttons use glass and neutral tokens.
- Forms
  - Inputs and icons switch colors on focus using primary and neutral tokens.
- Navigation and Footer
  - Backgrounds, borders, and text colors use tokens for consistent theming.
- Product Cards
  - Badges, pricing, and interactive states use tokens for cohesive visuals.

**Section sources**
- [components.css:145-195](file://client/src/styles/components.css#L145-L195)
- [components.css:222-289](file://client/src/styles/components.css#L222-L289)
- [components.css:453-661](file://client/src/styles/components.css#L453-L661)

### Example Usage in Pages
- Landing page hero, features, categories, and CTA sections use tokens for backgrounds, shadows, and typography.
- Auth pages use tokens for form containers, inputs, and interactive states.
- Dashboard page uses tokens for layout and grid spacing.

**Section sources**
- [pages.css:8-121](file://client/src/styles/pages.css#L8-L121)
- [pages.css:433-786](file://client/src/styles/pages.css#L433-L786)
- [pages.css:788-800](file://client/src/styles/pages.css#L788-L800)

## Dependency Analysis
- Entry point loads global styles and app layout.
- Components depend on global tokens for consistent visuals.
- Dark mode depends on the theme attribute on the root element.

```mermaid
graph LR
M["main.jsx"] --> A["App.jsx"]
A --> S1["styles/index.css"]
A --> S2["styles/components.css"]
A --> S3["styles/pages.css"]
S1 --> C1["Navbar.jsx"]
S1 --> C2["Footer.jsx"]
S2 --> C1
S2 --> C2
S3 --> P1["Landing Page"]
S3 --> P2["Auth Pages"]
S3 --> P3["Dashboard"]
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-17](file://client/src/App.jsx#L15-L17)
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [Navbar.jsx:17-52](file://client/src/components/Navbar.jsx#L17-L52)
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-17](file://client/src/App.jsx#L15-L17)
- [package.json:11-23](file://client/package.json#L11-L23)

## Performance Considerations
- CSS variables are evaluated at render time; keep the number of tokens manageable to avoid excessive recalculation.
- Prefer using tokens for colors, spacing, and radii to reduce duplication and improve maintenance.
- Minimize heavy animations and shadows for low-powered devices; adjust transition durations and shadow weights accordingly.

## Troubleshooting Guide
- Theme not applying
  - Ensure the theme attribute is set on the root element when toggling dark mode.
  - Verify the dark mode selector targets the correct root element.
- Tokens not updating
  - Confirm that components reference tokens via var() and not hardcoded values.
  - Check for specificity conflicts that override token-based styles.
- Inconsistent spacing
  - Use container width and navbar height tokens for layout calculations.
  - Avoid hardcoding margins and paddings where tokens are available.

**Section sources**
- [Navbar.jsx:43-52](file://client/src/components/Navbar.jsx#L43-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)
- [components.css:10-11](file://client/src/styles/components.css#L10-L11)

## Conclusion
The design system leverages CSS custom properties to centralize tokens for colors, typography, spacing, radii, transitions, and shadows. Components and pages consume these tokens consistently, enabling easy theming and maintenance. Dark mode is implemented cleanly by overriding tokens under a theme attribute, ensuring all visuals adapt seamlessly.

## Appendices

### How to Extend the Design System with New Tokens
- Define new tokens in the root stylesheet alongside existing ones.
- Use semantic names for tokens (e.g., brand-accent, surface-elevated).
- Reference tokens in components and pages using var().
- Add dark mode overrides under the theme selector when applicable.
- Document new tokens in this guide for team alignment.

[No sources needed since this section provides general guidance]