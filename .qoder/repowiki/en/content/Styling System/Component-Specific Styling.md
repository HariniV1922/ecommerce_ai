# Component-Specific Styling

<cite>
**Referenced Files in This Document**
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [App.jsx](file://client/src/App.jsx)
- [main.jsx](file://client/src/main.jsx)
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
This document explains the component-specific styling patterns and utilities used across the client application. It covers reusable component styling for buttons, form elements, and interactive elements, along with the utility class system and glassmorphism styling approach. It also provides guidelines for maintaining consistent component styling, naming conventions, and best practices for component isolation and reusability.

## Project Structure
The styling system is organized into modular CSS files that are imported into the application entry points. The main styles are split into:
- Global base styles and variables
- Component-specific styles
- Page-specific styles
- Individual component implementations that apply these styles

```mermaid
graph TB
subgraph "Styles"
A["index.css<br/>Base variables, resets, utilities, buttons, forms"]
B["components.css<br/>Navbar, Footer, ProductCard, Loading"]
C["pages.css<br/>Landing, Auth, Dashboard"]
end
subgraph "Components"
D["Navbar.jsx"]
E["Footer.jsx"]
F["ProductCard.jsx"]
G["ProtectedRoute.jsx"]
end
subgraph "Pages"
H["Landing.jsx"]
I["Login.jsx"]
J["Signup.jsx"]
end
K["App.jsx"]
L["main.jsx"]
L --> K
K --> A
K --> B
K --> C
D --> B
E --> B
F --> B
G --> C
H --> C
I --> C
J --> C
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)

## Core Components
This section documents the reusable styling patterns for buttons, forms, and utility classes.

- Buttons
  - Base button class defines shared layout and transitions.
  - Variants include primary, secondary, outline, and loading states.
  - Hover, focus, and active states are standardized for consistent UX.

- Forms
  - Grouping, labels, and inputs follow a consistent structure.
  - Focus states include background and border transitions.
  - Icons inside inputs are positioned absolutely for visual cues.
  - Error and success states use dedicated classes with color-coded feedback.

- Utilities
  - Container centers content with max-width and horizontal padding.
  - Text alignment and color utilities provide quick styling.

**Section sources**
- [index.css:125-141](file://client/src/styles/index.css#L125-L141)
- [index.css:145-217](file://client/src/styles/index.css#L145-L217)
- [index.css:222-288](file://client/src/styles/index.css#L222-L288)

## Architecture Overview
The styling architecture follows a layered approach:
- Global variables and resets define theme tokens and normalize defaults.
- Component styles encapsulate reusable patterns for navigation, cards, and footers.
- Page styles build upon component styles to create cohesive layouts.
- Components apply class names to leverage shared styles and maintain consistency.

```mermaid
graph LR
V["CSS Variables<br/>colors, shadows, radii, transitions"]
U["Utilities<br/>.container, .text-center, .text-primary"]
B["Buttons<br/>.btn, .btn-primary, .btn-secondary, .btn-outline"]
F["Forms<br/>.form-group, .form-input, .form-label"]
NC["Navbar<br/>.navbar, .nav-link, .theme-toggle"]
PC["ProductCard<br/>.product-card, .add-to-cart-btn"]
FT["Footer<br/>.footer, .footer-links"]
V --> U
V --> B
V --> F
V --> NC
V --> PC
V --> FT
U --> NC
U --> PC
U --> FT
B --> NC
B --> PC
B --> FT
F --> NC
F --> PC
F --> FT
```

**Diagram sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [index.css:127-140](file://client/src/styles/index.css#L127-L140)
- [index.css:145-217](file://client/src/styles/index.css#L145-L217)
- [index.css:222-288](file://client/src/styles/index.css#L222-L288)
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- [components.css:453-661](file://client/src/styles/components.css#L453-L661)
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)

## Detailed Component Analysis

### Navbar Styling Pattern
The navbar demonstrates a cohesive component styling approach:
- Fixed positioning with z-index and height controlled by CSS variables.
- Glassmorphism background and backdrop blur for modern transparency.
- Dark mode variant adjusts background and shadow tokens.
- Responsive desktop/mobile navigation with media queries.
- Interactive elements (theme toggle, user actions) use hover/focus transitions.

```mermaid
classDiagram
class Navbar {
+scrolled state
+mobile menu state
+dark mode state
+toggleDarkMode()
+handleLogout()
}
class NavbarStyles {
+navbar
+navbar-scrolled
+navbar-container
+nav-links
+nav-link
+theme-toggle
+user-menu
+mobile-menu-btn
+mobile-menu
}
Navbar --> NavbarStyles : "applies classes"
```

**Diagram sources**
- [Navbar.jsx:17-222](file://client/src/components/Navbar.jsx#L17-L222)
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)

**Section sources**
- [components.css:4-230](file://client/src/styles/components.css#L4-L230)
- [Navbar.jsx:71-218](file://client/src/components/Navbar.jsx#L71-L218)

### Product Card Styling Pattern
The product card showcases interactive component styling:
- Card hover effects with elevation and shadow transitions.
- Badge system with dynamic classes for sale/new.
- Wishlist button with liked state and hover effects.
- Quick view overlay with fade-in/out transitions.
- Pricing display with discount badges using rgba backgrounds.

```mermaid
classDiagram
class ProductCard {
+product props
+isLiked state
+isHovered state
+calculateDiscount()
}
class ProductCardStyles {
+product-card
+product-image-wrapper
+product-badge
+badge-sale
+badge-new
+wishlist-btn
+quick-view-overlay
+quick-view-btn
+product-info
+product-price
+current-price
+original-price
+discount
+add-to-cart-btn
}
ProductCard --> ProductCardStyles : "applies classes"
```

**Diagram sources**
- [ProductCard.jsx:5-139](file://client/src/components/ProductCard.jsx#L5-L139)
- [components.css:453-661](file://client/src/styles/components.css#L453-L661)

**Section sources**
- [components.css:453-661](file://client/src/styles/components.css#L453-L661)
- [ProductCard.jsx:24-135](file://client/src/components/ProductCard.jsx#L24-L135)

### Footer Styling Pattern
The footer demonstrates grid-based layout and consistent typography:
- Grid layout for brand, links, and newsletter sections.
- Gradient logos and icons with consistent sizing.
- Newsletter form with responsive layout and button styling.
- Social links with hover animations and transitions.

```mermaid
classDiagram
class Footer {
+footerLinks data
+currentYear computed
}
class FooterStyles {
+footer
+footer-container
+footer-grid
+footer-brand
+footer-section
+footer-links
+footer-link
+newsletter-form
+newsletter-input
+newsletter-btn
+social-links
+social-link
}
Footer --> FooterStyles : "applies classes"
```

**Diagram sources**
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)

**Section sources**
- [components.css:235-448](file://client/src/styles/components.css#L235-L448)
- [Footer.jsx:39-168](file://client/src/components/Footer.jsx#L39-L168)

### Form Elements Styling Pattern
Form elements follow a consistent pattern:
- Group containers with spacing and layout.
- Labels with emphasis and color tokens.
- Inputs with focus states, icons, and placeholder styling.
- Error and success states with color-coded messages.
- Password visibility toggle with hover effects.

```mermaid
flowchart TD
Start(["Form Input"]) --> Wrapper["Wrapper with Icon"]
Wrapper --> Input["Input Field"]
Input --> Focus{"Focused?"}
Focus --> |Yes| FocusState["Focus State<br/>background/border/shadow"]
Focus --> |No| DefaultState["Default State"]
Input --> Error{"Has Error?"}
Error --> |Yes| ErrorState["Error State<br/>border/background"]
Error --> |No| NormalState["Normal State"]
Input --> Success{"Validation Success?"}
Success --> |Yes| SuccessState["Success State<br/>color feedback"]
Success --> |No| NormalState
FocusState --> End(["Rendered"])
DefaultState --> End
ErrorState --> End
SuccessState --> End
NormalState --> End
```

**Diagram sources**
- [index.css:222-288](file://client/src/styles/index.css#L222-L288)

**Section sources**
- [index.css:222-288](file://client/src/styles/index.css#L222-L288)

### Utility Class System
Utility classes provide quick, consistent styling:
- Container centers content with max-width and padding.
- Text utilities for alignment and color accents.
- These utilities are applied across components and pages for consistency.

**Section sources**
- [index.css:127-140](file://client/src/styles/index.css#L127-L140)

### Glassmorphism Styling Approach
Glassmorphism is implemented consistently across components:
- Background with rgba transparency.
- Backdrop blur for frosted effect.
- Subtle borders with semi-transparent colors.
- Shadow tokens for depth without heavy opacity.

```mermaid
flowchart TD
Start(["Glass Element"]) --> BG["rgba Background"]
BG --> Blur["backdrop-filter: blur()"]
Blur --> Border["Border with rgba"]
Border --> Shadow["Shadow Tokens"]
Shadow --> Effect["Final Glass Effect"]
```

**Diagram sources**
- [index.css:21-25](file://client/src/styles/index.css#L21-L25)
- [components.css:11-14](file://client/src/styles/components.css#L11-L14)
- [components.css:180-183](file://client/src/styles/components.css#L180-L183)
- [components.css:503-505](file://client/src/styles/components.css#L503-L505)
- [pages.css:147-154](file://client/src/styles/pages.css#L147-L154)

**Section sources**
- [index.css:21-25](file://client/src/styles/index.css#L21-L25)
- [components.css:11-14](file://client/src/styles/components.css#L11-L14)
- [components.css:180-183](file://client/src/styles/components.css#L180-L183)
- [components.css:503-505](file://client/src/styles/components.css#L503-L505)
- [pages.css:147-154](file://client/src/styles/pages.css#L147-L154)

## Dependency Analysis
The styling system depends on:
- CSS variables for theme tokens.
- Component styles for reusable patterns.
- Page styles for layout-specific overrides.
- Components that apply class names to leverage shared styles.

```mermaid
graph TB
V["index.css<br/>variables"]
C["components.css<br/>component styles"]
P["pages.css<br/>page layouts"]
N["Navbar.jsx"]
PC["ProductCard.jsx"]
F["Footer.jsx"]
PR["ProtectedRoute.jsx"]
L["Landing.jsx"]
LG["Login.jsx"]
S["Signup.jsx"]
V --> C
V --> P
C --> N
C --> PC
C --> F
P --> PR
P --> L
P --> LG
P --> S
```

**Diagram sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [Navbar.jsx:17-222](file://client/src/components/Navbar.jsx#L17-L222)
- [ProductCard.jsx:5-139](file://client/src/components/ProductCard.jsx#L5-L139)
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)
- [ProtectedRoute.jsx:14-42](file://client/src/components/ProtectedRoute.jsx#L14-L42)
- [Landing.jsx:16-344](file://client/src/pages/Landing.jsx#L16-L344)
- [Login.jsx:16-284](file://client/src/pages/Login.jsx#L16-L284)
- [Signup.jsx:18-419](file://client/src/pages/Signup.jsx#L18-L419)

**Section sources**
- [App.jsx:15-18](file://client/src/App.jsx#L15-L18)
- [main.jsx:4](file://client/src/main.jsx#L4)

## Performance Considerations
- CSS variables minimize repeated color and spacing values, improving maintainability and reducing bundle size.
- Backdrop filters and rgba backgrounds are efficient for glass effects; ensure minimal usage to avoid rendering overhead.
- Component-specific styles are scoped to reduce cascade complexity and improve specificity predictability.
- Utility classes enable rapid styling without custom CSS, reducing duplication.

## Troubleshooting Guide
Common styling issues and resolutions:
- Dark mode not applying: Verify the data-theme attribute is set on the root element and CSS selectors target the correct theme variant.
- Button hover states not visible: Ensure hover variants are defined and not overridden by page-specific styles.
- Form focus states missing: Confirm focus pseudo-class selectors are present and inputs are not styled with !important.
- Glass effect not visible: Check backdrop-filter support and ensure rgba backgrounds are used appropriately.
- Responsive breakpoints: Verify media queries align with component breakpoints and page layouts.

**Section sources**
- [components.css:18-25](file://client/src/styles/components.css#L18-L25)
- [index.css:145-217](file://client/src/styles/index.css#L145-L217)
- [index.css:222-288](file://client/src/styles/index.css#L222-L288)

## Conclusion
The styling system employs a modular, component-first approach with consistent utility classes and glassmorphism effects. By leveraging CSS variables, component-specific stylesheets, and disciplined class naming, the application achieves maintainable, scalable, and visually cohesive designs. Following the guidelines and best practices outlined here ensures consistent styling across components and pages.