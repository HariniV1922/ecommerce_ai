# UI Components

<cite>
**Referenced Files in This Document**
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [components.css](file://client/src/styles/components.css)
- [index.css](file://client/src/styles/index.css)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [App.jsx](file://client/src/App.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [package.json](file://client/package.json)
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
10. [Appendices](#appendices)

## Introduction
This document provides comprehensive documentation for reusable UI components, with a focus on the ProductCard component. It explains the component’s implementation, including product display logic, interactive elements, pricing information, and state management. It also covers visual design using CSS custom properties, hover effects, responsive layout, integration patterns with product data sources, image optimization, and external CDN usage. Theming support, accessibility features, usage examples, performance optimization techniques, and component composition patterns are included to help developers integrate and customize the component effectively.

## Project Structure
The client-side application is organized around a small set of components and pages, with a clear separation of concerns:
- Components: shared UI building blocks such as ProductCard, Navbar, Footer, and ProtectedRoute
- Pages: route-level views such as Landing, Dashboard, Login, and Signup
- Context: global state management for authentication
- Styles: modular CSS with a central design system using CSS custom properties

```mermaid
graph TB
subgraph "Application Shell"
APP["App.jsx"]
NAV["Navbar.jsx"]
FOOTER["Footer.jsx"]
end
subgraph "Pages"
LANDING["Landing.jsx"]
DASHBOARD["Dashboard.jsx"]
LOGIN["Login.jsx"]
SIGNUP["Signup.jsx"]
end
subgraph "Components"
PRODUCT_CARD["ProductCard.jsx"]
end
subgraph "Context"
AUTH_CTX["AuthContext.jsx"]
end
subgraph "Styles"
INDEX_CSS["index.css"]
COMPONENTS_CSS["components.css"]
end
APP --> NAV
APP --> LANDING
APP --> DASHBOARD
APP --> LOGIN
APP --> SIGNUP
APP --> FOOTER
LANDING --> PRODUCT_CARD
DASHBOARD --> AUTH_CTX
PRODUCT_CARD --> COMPONENTS_CSS
LANDING --> INDEX_CSS
DASHBOARD --> INDEX_CSS
APP --> INDEX_CSS
APP --> COMPONENTS_CSS
```

**Diagram sources**
- [App.jsx:19-61](file://client/src/App.jsx#L19-L61)
- [Landing.jsx:14-14](file://client/src/pages/Landing.jsx#L14-L14)
- [Dashboard.jsx:21-304](file://client/src/pages/Dashboard.jsx#L21-L304)
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

**Section sources**
- [App.jsx:19-61](file://client/src/App.jsx#L19-L61)
- [Landing.jsx:14-14](file://client/src/pages/Landing.jsx#L14-L14)
- [Dashboard.jsx:21-304](file://client/src/pages/Dashboard.jsx#L21-L304)
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

## Core Components
This section focuses on the ProductCard component, which renders a single product with image, pricing, ratings, badges, and interactive actions.

Key responsibilities:
- Render product image with lazy loading and quick view overlay
- Display category, title, rating stars, review count, and pricing (current/original/discount)
- Provide wishlist toggle with animated feedback
- Add to cart action with hover/tap animations
- Support badge rendering for “Sale” or “New”
- Apply staggered entrance animations with viewport-based triggers

Props interface:
- product: object containing image, title, price, originalPrice, rating, reviews, badge, category
- index: number used for staggered animations (default 0)

State management:
- isLiked: local state toggled by the wishlist button
- isHovered: local state toggled by mouse enter/leave for overlay visibility

Event handlers:
- onMouseEnter/onMouseLeave: update hover state for overlay
- onClick on wishlist button: toggle liked state

Pricing calculation:
- Discount percentage computed from originalPrice and price when present

Accessibility:
- aria-label on wishlist button reflects current state (“Add to wishlist” or “Remove from wishlist”)

Integration patterns:
- Consumed by Landing page to render a grid of products
- Uses Lucide icons and Framer Motion for animations

**Section sources**
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)
- [Landing.jsx:284-316](file://client/src/pages/Landing.jsx#L284-L316)

## Architecture Overview
The ProductCard participates in a broader component hierarchy:
- App.jsx orchestrates routing and layout
- Landing.jsx composes multiple ProductCard instances with sample product data
- Dashboard.jsx uses AuthContext for user state and integrates with other UI components
- Styles are centralized via index.css (design tokens) and components.css (component-specific styles)

```mermaid
sequenceDiagram
participant User as "User"
participant Landing as "Landing.jsx"
participant ProductCard as "ProductCard.jsx"
participant Styles as "components.css"
participant Icons as "Lucide Icons"
participant Motion as "Framer Motion"
User->>Landing : "Navigate to landing"
Landing->>ProductCard : "Render list of products"
ProductCard->>Motion : "Entrance animation (viewport)"
ProductCard->>Icons : "Render Star, Heart, Eye, ShoppingCart"
ProductCard->>Styles : "Apply product-card styles"
User->>ProductCard : "Hover over product"
ProductCard->>ProductCard : "Set isHovered=true"
ProductCard->>Styles : "Show quick-view overlay"
User->>ProductCard : "Click wishlist"
ProductCard->>ProductCard : "Toggle isLiked"
ProductCard->>Icons : "Update Heart fill/color"
```

**Diagram sources**
- [Landing.jsx:284-316](file://client/src/pages/Landing.jsx#L284-L316)
- [ProductCard.jsx:24-134](file://client/src/components/ProductCard.jsx#L24-L134)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

**Section sources**
- [App.jsx:19-61](file://client/src/App.jsx#L19-L61)
- [Landing.jsx:284-316](file://client/src/pages/Landing.jsx#L284-L316)
- [ProductCard.jsx:24-134](file://client/src/components/ProductCard.jsx#L24-L134)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

## Detailed Component Analysis

### ProductCard Implementation
The ProductCard component encapsulates product presentation and interactions. It uses:
- Framer Motion for entrance and hover animations
- Lucide icons for visual affordances
- Local state for wishlist and hover interactions
- CSS custom properties for theming and responsive behavior

```mermaid
classDiagram
class ProductCard {
+props product
+props index
+state isLiked
+state isHovered
+renderImage()
+renderBadge()
+renderWishlist()
+renderQuickViewOverlay()
+renderStars()
+renderPrice()
+renderAddToCart()
}
class Styles {
+product-card
+product-image-wrapper
+product-badge
+wishlist-btn
+quick-view-overlay
+product-info
+product-category
+product-title
+product-rating
+stars
+reviews
+product-price
+current-price
+original-price
+discount
+add-to-cart-btn
}
class Icons {
+ShoppingCart
+Heart
+Star
+Eye
}
ProductCard --> Styles : "applies"
ProductCard --> Icons : "renders"
```

**Diagram sources**
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

**Section sources**
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

### Props Interface and Event Handlers
Props:
- product: object with keys image, title, price, originalPrice, rating, reviews, badge, category
- index: number for staggered animations

Event handlers:
- onMouseEnter/onMouseLeave: manage overlay visibility
- onClick on wishlist button: toggle liked state
- Add to cart button: placeholder for future cart integration

State management:
- isLiked: toggles heart icon fill and button style
- isHovered: controls quick view overlay opacity and transform

Pricing logic:
- Discount computed only when originalPrice is provided

Accessibility:
- aria-label on wishlist button reflects current state

**Section sources**
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)

### Visual Design and Theming
The component leverages a design system defined in index.css:
- CSS custom properties for colors, shadows, radii, transitions, and spacing
- Dark mode support via [data-theme="dark"] selectors
- Component-specific styles in components.css targeting product-card and related elements

Styling highlights:
- Product card hover transforms and shadow transitions
- Image scaling on hover
- Quick view overlay fade and slide-in effect
- Star ratings rendered with fill thresholds
- Pricing display with strikethrough and discount badge
- Add to cart button hover effects

Responsive layout:
- Aspect ratio maintained for product images
- Grid layouts in parent pages (e.g., Landing) drive responsive product grids

**Section sources**
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

### Integration Patterns and Data Sources
Integration with product data:
- Landing page constructs a sample product dataset and passes each product to ProductCard
- Each product includes image URLs pointing to an external CDN (Unsplash)

Image optimization:
- Lazy loading via loading="lazy" on img elements
- CDN-hosted images with explicit dimensions in URLs for efficient loading

External CDN usage:
- Product images are served from Unsplash URLs with width, height, and fit parameters

Composition patterns:
- ProductCard is composed inside a grid container in Landing
- Parent pages orchestrate animations and layout, while ProductCard handles individual item rendering

**Section sources**
- [Landing.jsx:18-81](file://client/src/pages/Landing.jsx#L18-L81)
- [Landing.jsx:284-316](file://client/src/pages/Landing.jsx#L284-L316)
- [ProductCard.jsx:68-69](file://client/src/components/ProductCard.jsx#L68-L69)

### Accessibility Features
- aria-label on the wishlist button communicates current state to assistive technologies
- Semantic HTML structure with headings and spans for product metadata
- Focus-friendly button styles and hover states

**Section sources**
- [ProductCard.jsx:57-59](file://client/src/components/ProductCard.jsx#L57-L59)

### Usage Examples and State Variations
Example configurations:
- Product with discount badge and original price
- Product with “New” badge and no discount
- Product with sale badge and percentage discount
- Product without badge or original price

State variations:
- Liked/unliked wishlist state
- Hovered/unhovered quick view overlay
- Staggered entrance animations based on index

These examples are demonstrated in the Landing page’s featuredProducts array.

**Section sources**
- [Landing.jsx:18-81](file://client/src/pages/Landing.jsx#L18-L81)
- [ProductCard.jsx:24-134](file://client/src/components/ProductCard.jsx#L24-L134)

## Dependency Analysis
External dependencies:
- React and React DOM for component rendering
- React Router for navigation
- Framer Motion for animations
- Lucide React for icons

Build tooling:
- Vite with React plugin for development and bundling

```mermaid
graph TB
PC["ProductCard.jsx"]
LC["Landing.jsx"]
ICSS["index.css"]
CCSS["components.css"]
FM["framer-motion"]
LR["lucide-react"]
LC --> PC
PC --> FM
PC --> LR
PC --> CCSS
LC --> ICSS
CCSS --> ICSS
```

**Diagram sources**
- [ProductCard.jsx:1-3](file://client/src/components/ProductCard.jsx#L1-L3)
- [Landing.jsx:14-14](file://client/src/pages/Landing.jsx#L14-L14)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)
- [package.json:11-23](file://client/package.json#L11-L23)
- [vite.config.js:1-7](file://client/vite.config.js#L1-L7)

**Section sources**
- [package.json:11-23](file://client/package.json#L11-L23)
- [vite.config.js:1-7](file://client/vite.config.js#L1-L7)
- [ProductCard.jsx:1-3](file://client/src/components/ProductCard.jsx#L1-L3)
- [Landing.jsx:14-14](file://client/src/pages/Landing.jsx#L14-L14)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

## Performance Considerations
- Lazy loading images: Use loading="lazy" to defer offscreen images until needed
- CDN optimization: External images are pre-sized for efficient loading
- Staggered animations: index-based delays prevent simultaneous heavy animations
- CSS transitions: Prefer CSS transforms and opacity for smooth animations
- Minimal re-renders: Local state is scoped to the component; no unnecessary prop drilling
- Bundle size: Keep icons and animations minimal; consider tree-shaking with Lucide React

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Missing product data: Ensure product object includes required fields (image, title, price, rating, reviews, category)
- Wishlist state not persisting: isLiked is local to ProductCard; for persistence, integrate with a global store or backend
- Hover overlay not appearing: Verify mouse events are not blocked by parent containers and overlay styles are applied
- Pricing display anomalies: Confirm originalPrice is numeric and greater than price when calculating discount
- Animation glitches: Check viewport configuration and ensure viewport.once is appropriate for static lists

**Section sources**
- [ProductCard.jsx:5-138](file://client/src/components/ProductCard.jsx#L5-L138)

## Conclusion
The ProductCard component demonstrates a clean, reusable pattern for displaying product information with interactive elements and polished animations. Its design leverages CSS custom properties for theming, integrates seamlessly with external CDNs for images, and follows accessibility best practices. By composing ProductCard within pages like Landing and Dashboard, developers can quickly assemble responsive, visually consistent product grids while maintaining flexibility for customization and extension.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Component Composition Patterns
- Compose ProductCard inside a grid container in pages such as Landing
- Pass index to enable staggered entrance animations
- Use badge objects to conditionally render “Sale” or “New” badges

**Section sources**
- [Landing.jsx:284-316](file://client/src/pages/Landing.jsx#L284-L316)
- [ProductCard.jsx:24-50](file://client/src/components/ProductCard.jsx#L24-L50)

### Theming and Customization Options
- Customize primary and neutral colors via CSS variables in index.css
- Adjust shadows, radii, and transitions to match brand guidelines
- Override component-specific styles in components.css for targeted customization

**Section sources**
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:450-696](file://client/src/styles/components.css#L450-L696)

### Accessibility Checklist
- Ensure all interactive elements have meaningful aria-labels
- Provide keyboard navigable focus states
- Use semantic HTML for headings and labels
- Maintain sufficient color contrast for text and icons

**Section sources**
- [ProductCard.jsx:57-59](file://client/src/components/ProductCard.jsx#L57-L59)