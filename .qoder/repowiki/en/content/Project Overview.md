# Project Overview

<cite>
**Referenced Files in This Document**
- [package.json](file://client/package.json)
- [vite.config.js](file://client/vite.config.js)
- [index.html](file://client/index.html)
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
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
EcoShop is a modern, frontend-only sustainable e-commerce platform designed to showcase eco-friendly products and promote environmentally responsible consumer choices. Its core mission is to make sustainable shopping accessible, engaging, and rewarding by combining intuitive user experience design with responsive web development practices. The platform targets eco-conscious consumers who want to discover, compare, and purchase green products while tracking their personal environmental impact.

Key goals:
- Promote sustainability through e-commerce by highlighting eco-friendly products and transparent impact metrics.
- Deliver a seamless user experience with modern UI/UX principles, including smooth animations, dark mode, and mobile-first responsiveness.
- Provide a scalable frontend foundation ready for future backend integration points.

## Project Structure
The project follows a clean, modular React 18 application structure organized by feature and layer:
- Entry point initializes the app with strict mode and global authentication provider.
- Routing is handled via React Router with public and protected routes.
- Authentication state is managed centrally using a React Context provider.
- Styling leverages CSS variables, utility classes, and component/page-specific stylesheets.
- Tooling is powered by Vite 5.0.0 for fast builds, hot module replacement, and optimized production bundles.

```mermaid
graph TB
subgraph "Entry Point"
HTML["index.html"]
MAIN["main.jsx"]
end
subgraph "Routing Layer"
APP["App.jsx"]
ROUTES["React Router"]
end
subgraph "Global State"
AUTHCTX["AuthContext.jsx"]
end
subgraph "UI Shell"
NAV["Navbar.jsx"]
FOOTER["Footer.jsx"]
end
subgraph "Pages"
LANDING["Landing.jsx"]
LOGIN["Login.jsx"]
SIGNUP["Signup.jsx"]
DASHBOARD["Dashboard.jsx"]
end
subgraph "Components"
PROTECTED["ProtectedRoute.jsx"]
PRODUCTCARD["ProductCard.jsx"]
end
subgraph "Styling"
INDEXCSS["index.css"]
COMPONENTSCSS["components.css"]
PAGECSS["pages.css"]
end
HTML --> MAIN
MAIN --> APP
APP --> ROUTES
APP --> NAV
APP --> FOOTER
APP --> LANDING
APP --> LOGIN
APP --> SIGNUP
APP --> DASHBOARD
APP --> PROTECTED
DASHBOARD --> PRODUCTCARD
AUTHCTX --> APP
INDEXCSS --> MAIN
COMPONENTSCSS --> NAV
COMPONENTSCSS --> FOOTER
COMPONENTSCSS --> PROTECTED
PAGECSS --> LANDING
PAGECSS --> LOGIN
PAGECSS --> SIGNUP
PAGECSS --> DASHBOARD
```

**Diagram sources**
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [package.json:1-25](file://client/package.json#L1-L25)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

## Core Components
- Application shell: Provides global layout, navigation, and footer across all pages.
- Authentication system: Centralized context managing user state, login/signup flows, and logout.
- Protected routing: Guards dashboard and other authenticated areas.
- Product browsing: Curated landing page with hero, features, categories, and product grids.
- User dashboard: Personalized overview with stats, recent orders, achievements, and impact metrics.
- Styling framework: CSS variables, glassmorphism effects, and responsive breakpoints.

Technology stack highlights:
- React 18.2.0 for component model and concurrent features.
- Vite 5.0.0 for fast dev server and optimized builds.
- React Router DOM 6.x for declarative routing.
- Framer Motion for page transitions and micro-interactions.
- Lucide React for consistent, lightweight icons.

**Section sources**
- [package.json:11-22](file://client/package.json#L11-L22)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)

## Architecture Overview
EcoShop is a frontend-only React application structured around a central App component that orchestrates routing, layout, and global state. The authentication context encapsulates user lifecycle operations and persists minimal session data in local storage. Protected routes enforce access control to authenticated views. Styling is modular and theme-aware, supporting light/dark modes and responsive layouts.

```mermaid
graph TB
CLIENT["Browser Client"]
VITECFG["Vite Config<br/>plugins: react()"]
REACT["React Runtime<br/>18.2.0"]
ROUTER["React Router<br/>DOM v6"]
CONTEXT["AuthContext<br/>localStorage-backed"]
LAYOUT["App Shell<br/>Navbar/Footer"]
PAGES["Pages<br/>Landing/Login/Signup/Dashboard"]
PROD["ProductCard<br/>Grid Items"]
CLIENT --> VITECFG
VITECFG --> REACT
REACT --> ROUTER
REACT --> CONTEXT
REACT --> LAYOUT
LAYOUT --> PAGES
PAGES --> PROD
CONTEXT --> PAGES
```

**Diagram sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:11-22](file://client/package.json#L11-L22)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)

## Detailed Component Analysis

### Authentication and Session Management
The authentication system uses a React Context provider to manage user state and expose login/signup/logout functions. It simulates API calls with mock responses and stores tokens and user data in local storage for persistence across sessions. The ProtectedRoute component enforces authentication for the dashboard route and displays a loading state while checking session validity.

```mermaid
sequenceDiagram
participant U as "User"
participant L as "Login.jsx"
participant C as "AuthContext.jsx"
participant LS as "localStorage"
participant R as "ProtectedRoute.jsx"
participant D as "Dashboard.jsx"
U->>L : "Submit credentials"
L->>C : "login(email, password)"
C->>C : "Validate input"
C->>LS : "Store authToken + userData"
C-->>L : "Resolve user"
L-->>U : "Redirect to /dashboard"
U->>R : "Navigate to /dashboard"
R->>C : "Read user/loading"
alt "loading"
R-->>U : "Show loading screen"
else "authenticated"
R-->>D : "Render dashboard"
end
```

**Diagram sources**
- [Login.jsx:75-94](file://client/src/pages/Login.jsx#L75-L94)
- [AuthContext.jsx:22-44](file://client/src/context/AuthContext.jsx#L22-L44)
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)

### Navigation and Layout
The Navbar adapts to user state, offering different links for guests versus authenticated users. It supports dark mode toggling persisted in local storage and integrates with Framer Motion for smooth entrance and hover effects. The Footer provides brand information, navigation links, and social media presence.

```mermaid
flowchart TD
Start(["Navbar Mount"]) --> CheckUser["Check user in AuthContext"]
CheckUser --> Guest{"User present?"}
Guest --> |No| NavGuest["Render Home/Login/Signup"]
Guest --> |Yes| NavAuth["Render Home/Dashboard + Logout"]
NavGuest --> ThemeInit["Initialize theme from localStorage"]
NavAuth --> ThemeInit
ThemeInit --> DarkMode{"Dark mode enabled?"}
DarkMode --> |Yes| ApplyDark["Apply data-theme='dark'"]
DarkMode --> |No| ApplyLight["Remove data-theme"]
ApplyDark --> End(["Ready"])
ApplyLight --> End
```

**Diagram sources**
- [Navbar.jsx:17-52](file://client/src/components/Navbar.jsx#L17-L52)
- [AuthContext.jsx:7-20](file://client/src/context/AuthContext.jsx#L7-L20)

**Section sources**
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)

### Product Browsing and Dashboard
The Landing page presents a hero section, features, categories, and a featured products grid composed of ProductCard components. The Dashboard consolidates user-centric insights: stats cards, recent orders, achievements, and eco impact metrics. Both pages leverage Framer Motion for staggered animations and responsive design patterns.

```mermaid
classDiagram
class Landing {
+featuredProducts[]
+features[]
+categories[]
+renderHero()
+renderFeatures()
+renderCategories()
+renderProducts()
}
class ProductCard {
+product
+index
+renderImage()
+renderInfo()
+renderRating()
+renderPrice()
}
class Dashboard {
+stats[]
+recentOrders[]
+achievements[]
+renderSidebar()
+renderStats()
+renderOrders()
+renderAchievements()
+renderImpact()
}
Landing --> ProductCard : "renders"
Dashboard --> ProductCard : "reference images"
```

**Diagram sources**
- [Landing.jsx:16-81](file://client/src/pages/Landing.jsx#L16-L81)
- [ProductCard.jsx:5-18](file://client/src/components/ProductCard.jsx#L5-L18)
- [Dashboard.jsx:25-103](file://client/src/pages/Dashboard.jsx#L25-L103)

**Section sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)

### Styling and Theming
The styling system uses CSS variables for primary/secondary colors, shadows, radii, and transitions. Dark mode is applied via a data attribute on the root element and persisted in local storage. Component and page styles are split into modular CSS files for maintainability and performance.

```mermaid
flowchart LR
Root[":root variables"] --> Light["Light theme defaults"]
Root --> Dark["[data-theme='dark'] overrides"]
LocalStorage["localStorage theme preference"] --> Apply["Apply data-theme attribute"]
Apply --> CSSVars["CSS variables update"]
CSSVars --> Components["Components re-render with new colors"]
```

**Diagram sources**
- [index.css:4-58](file://client/src/styles/index.css#L4-L58)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [components.css:47-58](file://client/src/styles/components.css#L47-L58)

**Section sources**
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

## Dependency Analysis
The application’s runtime dependencies include React, React DOM, React Router DOM, Framer Motion, and Lucide React. Build-time dependencies include Vite and the React plugin. The project is configured to use ES modules and JSX transformation via the Vite React plugin.

```mermaid
graph TB
P["package.json"]
D1["react@^18.2.0"]
D2["react-dom@^18.2.0"]
D3["react-router-dom@^6.20.0"]
D4["framer-motion@^10.16.0"]
D5["lucide-react@^0.294.0"]
DEV1["@vitejs/plugin-react@^4.2.0"]
DEV2["vite@^5.0.0"]
P --> D1
P --> D2
P --> D3
P --> D4
P --> D5
P --> DEV1
P --> DEV2
```

**Diagram sources**
- [package.json:11-23](file://client/package.json#L11-L23)

**Section sources**
- [package.json:1-25](file://client/package.json#L1-L25)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Performance Considerations
- Lazy loading and virtualization: Consider implementing virtualized lists for large product catalogs to minimize DOM nodes.
- Asset optimization: Leverage Vite’s built-in image optimization and code splitting for chunks.
- CSS delivery: Keep critical CSS above the fold and defer non-essential styles.
- Local storage usage: Avoid storing large payloads in localStorage; keep tokens and small user preferences only.
- Animations: Use transform/opacity for animations and disable heavy effects on lower-end devices.

## Troubleshooting Guide
Common issues and resolutions:
- Authentication redirects loop: Verify AuthContext initialization and ProtectedRoute loading state handling.
- Theme not persisting: Ensure data-theme attribute is applied on mount and localStorage keys exist.
- Styling conflicts: Check CSS specificity and avoid overriding global resets unintentionally.
- Routing issues: Confirm route paths match between App.jsx and ProtectedRoute usage.

**Section sources**
- [ProtectedRoute.jsx:17-30](file://client/src/components/ProtectedRoute.jsx#L17-L30)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:60-116](file://client/src/styles/index.css#L60-L116)

## Conclusion
EcoShop establishes a robust, frontend-first foundation for a sustainable e-commerce experience. Its modern tech stack, thoughtful UX, and modular architecture enable rapid iteration and future backend integration. The platform’s focus on eco-consciousness, accessibility, and performance positions it well to grow into a comprehensive marketplace for green products.