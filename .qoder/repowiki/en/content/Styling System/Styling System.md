# Styling System

<cite>
**Referenced Files in This Document**
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
- [App.jsx](file://client/src/App.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [vite.config.js](file://client/vite.config.js)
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
This document describes the styling system used in the client application. It covers the modular CSS architecture (index.css, components.css, pages.css), the CSS custom properties system for theme management, responsive design with a mobile-first approach, component-specific styling patterns, utility classes, animations, and the theme switching mechanism. It also provides guidelines for maintaining consistent styling, naming conventions, and performance optimization.

## Project Structure
The styling system is organized into three modular CSS files and consumed by the application’s components and pages. The CSS files are imported in the main application component to ensure global styles are available across the app.

```mermaid
graph TB
subgraph "Styles"
A["index.css<br/>Global variables, resets, utilities, base components"]
B["components.css<br/>Reusable UI components"]
C["pages.css<br/>Page-specific layouts and sections"]
end
subgraph "Application"
D["App.jsx<br/>Imports styles and renders routes"]
E["Navbar.jsx<br/>Navigation bar with theme toggle"]
F["Footer.jsx<br/>Footer with responsive grid"]
G["ProductCard.jsx<br/>Product card with badges and hover effects"]
H["Landing.jsx<br/>Hero, features, categories, products, CTA"]
I["Login.jsx<br/>Auth form with inputs and validation states"]
J["Dashboard.jsx<br/>Sidebar, stats, orders, achievements"]
end
D --> A
D --> B
D --> C
E --> B
F --> B
G --> B
H --> C
I --> C
J --> C
```

**Diagram sources**
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Core Components
The styling system is built around three pillars:
- Global design tokens and theme variables
- Reusable component styles
- Page-specific layouts

Key characteristics:
- CSS custom properties define primary colors, neutral palette, shadows, radii, transitions, spacing, and container widths.
- A data attribute theme system switches between light and dark modes by updating CSS variables.
- Utility classes provide consistent spacing, alignment, and typography helpers.
- Component styles encapsulate reusable UI elements like buttons, forms, cards, and navigation.
- Page styles define grid layouts, hero sections, and responsive breakpoints.

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [index.css:127-140](file://client/src/styles/index.css#L127-L140)
- [components.css:4-160](file://client/src/styles/components.css#L4-L160)
- [pages.css:4-121](file://client/src/styles/pages.css#L4-L121)

## Architecture Overview
The styling architecture follows a modular approach:
- index.css: Defines CSS variables, resets, base utilities, button variants, form controls, scrollbar styling, and global animations.
- components.css: Encapsulates component-level styles for navbar, footer, product cards, loading screens, and main layout.
- pages.css: Contains page-specific styles for landing, auth, and dashboard, including responsive grids and media queries.

```mermaid
graph LR
Root["CSS Variables (:root)"] --> Theme["Theme Switching<br/>[data-theme='dark']"]
Root --> Resets["Base Resets & Globals"]
Resets --> Utilities["Utility Classes"]
Resets --> Buttons["Button Variants"]
Resets --> Forms["Form Controls"]
Components["Components.css"] --> Navbar["Navbar"]
Components --> Footer["Footer"]
Components --> Cards["Product Cards"]
Pages["pages.css"] --> Landing["Landing Page"]
Pages --> Auth["Auth Pages"]
Pages --> Dashboard["Dashboard"]
Theme --- Navbar
Theme --- Footer
Theme --- Cards
```

**Diagram sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:4-160](file://client/src/styles/components.css#L4-L160)
- [pages.css:4-121](file://client/src/styles/pages.css#L4-L121)

## Detailed Component Analysis

### CSS Custom Properties and Theme Management
- Design tokens: Primary, secondary, neutral colors, glassmorphism backgrounds, shadows, border radius, transitions, and spacing tokens.
- Light/dark theme: A dedicated selector applies dark-mode overrides to text, backgrounds, and glass effects.
- Transition behavior: Body and links transition smoothly when theme changes.

Implementation highlights:
- CSS variables are declared in the root scope and overridden under a data attribute for dark mode.
- Theme toggling is implemented in the Navbar component by setting/removing the data attribute on the document element and persisting the preference in local storage.

**Section sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [index.css:73-80](file://client/src/styles/index.css#L73-L80)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

### Responsive Design and Breakpoints
- Mobile-first approach: Base styles target small screens; media queries progressively enhance layouts for larger viewports.
- Breakpoints: 768px and 992px are used to adjust navigation, hero layout, grid columns, and footer structure.
- Container width: A global token defines the maximum content width, ensuring consistent horizontal spacing.

Responsive examples:
- Navbar: Desktop navigation hides below 768px; mobile menu appears with a hamburger button.
- Footer: Grid columns adapt from four to two to one depending on screen size.
- Landing page: Hero content stacks vertically on smaller screens; feature, category, and product grids reduce columns.

**Section sources**
- [index.css:362-368](file://client/src/styles/index.css#L362-L368)
- [components.css:218-231](file://client/src/styles/components.css#L218-L231)
- [components.css:418-448](file://client/src/styles/components.css#L418-L448)
- [pages.css:361-428](file://client/src/styles/pages.css#L361-L428)
- [pages.css:757-786](file://client/src/styles/pages.css#L757-L786)

### Component-Specific Styling Patterns
- Navbar: Fixed position with backdrop blur, gradient accents, and theme toggle. Desktop and mobile navigation are separated with responsive visibility rules.
- Footer: Multi-column grid with brand, links, newsletter, and social icons; responsive adjustments for tablet and phone.
- Product Card: Hover effects, badges, quick view overlay, and pricing display with discount calculation.
- Loading Screen: Spinner animation and centered layout.
- Main Layout: App container with sticky navbar offset and flexible content area.

**Section sources**
- [components.css:4-160](file://client/src/styles/components.css#L4-L160)
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- [components.css:453-696](file://client/src/styles/components.css#L453-L696)
- [components.css:665-696](file://client/src/styles/components.css#L665-L696)

### Utility Classes and Animation CSS
- Utility classes: Container, text alignment, and primary color helpers.
- Buttons: Primary, secondary, outline variants with hover and active states; loading state with a spinner animation.
- Forms: Input wrappers, icons, focus states, and error/success messaging.
- Animations: Fade-in, slide-in, and pulse keyframes; spinner animation for loading states.

**Section sources**
- [index.css:127-140](file://client/src/styles/index.css#L127-L140)
- [index.css:145-217](file://client/src/styles/index.css#L145-L217)
- [index.css:222-288](file://client/src/styles/index.css#L222-L288)
- [index.css:330-360](file://client/src/styles/index.css#L330-L360)

### Theme Switching Mechanism
- Toggle logic: The Navbar component reads a saved theme from local storage, sets the data attribute on mount, and toggles it on click.
- Persistence: The selected theme is stored in local storage to persist across sessions.
- Visual feedback: The toggle icon flips between sun and moon based on current mode.

```mermaid
sequenceDiagram
participant U as "User"
participant N as "Navbar"
participant D as "Document Element"
participant LS as "Local Storage"
U->>N : Click theme toggle
N->>N : Compute new mode
alt Switch to dark
N->>D : Set attribute "data-theme" to "dark"
N->>LS : Save "theme" = "dark"
else Switch to light
N->>D : Remove "data-theme" attribute
N->>LS : Save "theme" = "light"
end
D-->>U : CSS variables update automatically
```

**Diagram sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)

**Section sources**
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:48-58](file://client/src/styles/index.css#L48-L58)

### Naming Conventions and Best Practices
- BEM-like naming: Use dot-prefixed class names (e.g., .navbar, .btn-primary) to keep selectors scoped and predictable.
- Component scoping: Component styles are grouped by feature (e.g., Navbar, Footer, Product Card) to improve maintainability.
- Utility-first: Prefer utility classes for common patterns (alignment, color, spacing) to reduce duplication.
- CSS custom properties: Centralize design tokens to enable easy theme customization and consistency.
- Media queries: Place responsive rules close to the relevant component or page section for readability.

**Section sources**
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)

## Dependency Analysis
The application imports the modular styles in the main App component, ensuring global availability. Components and pages consume these styles through class names.

```mermaid
graph TB
App["App.jsx"] --> Styles["Import styles<br/>index.css, components.css, pages.css"]
Styles --> Index["index.css"]
Styles --> Components["components.css"]
Styles --> Pages["pages.css"]
Navbar["Navbar.jsx"] --> Components
Footer["Footer.jsx"] --> Components
ProductCard["ProductCard.jsx"] --> Components
Landing["Landing.jsx"] --> Pages
Login["Login.jsx"] --> Pages
Dashboard["Dashboard.jsx"] --> Pages
```

**Diagram sources**
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)

## Performance Considerations
- CSS delivery: The project uses Vite with React plugin; CSS is bundled and served as part of the build output. There is no explicit CSS splitting configuration in the provided Vite config.
- Bundle size: Keep styles modular to avoid unnecessary bloat. Only import styles that are used by the rendered components.
- Critical rendering: Base styles and utilities are essential for above-the-fold content; defer heavy page-specific styles until needed.
- Animations: Use hardware-accelerated properties (transform, opacity) for smoother animations; limit expensive effects on low-end devices.
- Media queries: Prefer logical breakpoints and avoid excessive reflows by minimizing DOM changes during resize events.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Theme not applying: Ensure the data attribute is set on the document element and that the dark mode variables are defined in the root scope.
- Styles not loading: Verify that the main App component imports the styles and that the build process includes the CSS files.
- Responsive layout glitches: Confirm media queries are placed after the base styles and that container widths are respected.
- Button or form states: Check for proper class combinations (e.g., loading state) and that focus/active states are defined.

**Section sources**
- [index.css:48-58](file://client/src/styles/index.css#L48-L58)
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)
- [components.css:218-231](file://client/src/styles/components.css#L218-L231)

## Conclusion
The styling system employs a modular, theme-aware architecture with CSS custom properties, utility classes, and component/page-specific styles. It adheres to a mobile-first responsive design and integrates seamlessly with the React application through class-based component composition. Following the documented conventions and best practices will help maintain consistency, performance, and scalability across the project.