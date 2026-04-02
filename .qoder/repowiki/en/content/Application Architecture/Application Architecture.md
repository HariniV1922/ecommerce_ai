# Application Architecture

<cite>
**Referenced Files in This Document**
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [index.css](file://client/src/styles/index.css)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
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
This document describes the architectural design of the EcoShop application, a frontend-only React 18 single-page application. It focuses on the component-based architecture using functional components and hooks, the Context API pattern for centralized state management (specifically the AuthContext provider system), React Router DOM 6.20.0 routing with protected routes and navigation patterns, and a styling strategy built on CSS custom properties, modular CSS architecture, and theme switching. It also covers component composition patterns, alternatives to prop drilling, and the Vite 5.0.0 build system with React plugin integration.

## Project Structure
The client-side application follows a feature-based structure under src/, with clear separation of concerns:
- Entry point initializes the app with strict mode, global styles, and the AuthProvider wrapper.
- App configures routing, layout, and page transitions.
- Components are organized by reusable UI building blocks.
- Pages represent routeable screens.
- Styles are split into global base styles, component-specific styles, and page-specific styles.
- Build configuration integrates Vite with the React plugin.

```mermaid
graph TB
subgraph "Entry"
M["main.jsx"]
end
subgraph "Routing Layer"
A["App.jsx"]
R["React Router DOM"]
end
subgraph "Layout"
N["Navbar.jsx"]
F["Footer.jsx"]
end
subgraph "Pages"
L["Landing.jsx"]
LG["Login.jsx"]
SG["Signup.jsx"]
D["Dashboard.jsx"]
end
subgraph "State Management"
AC["AuthContext.jsx"]
PR["ProtectedRoute.jsx"]
end
subgraph "UI Components"
PC["ProductCard.jsx"]
end
subgraph "Styling"
IC["index.css"]
CC["components.css"]
PSC["pages.css"]
end
subgraph "Build"
VC["vite.config.js"]
PJ["package.json"]
end
M --> A
A --> N
A --> F
A --> R
R --> L
R --> LG
R --> SG
R --> PR
PR --> D
A --> PC
A --> AC
M --> IC
A --> CC
A --> PSC
VC --> PJ
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:1-25](file://client/package.json#L1-L25)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [package.json:1-25](file://client/package.json#L1-L25)

## Core Components
- Entry and Provider Bootstrap
  - The application bootstraps inside React.StrictMode and wraps the root App with the AuthProvider so all components can consume authentication state via useAuth.
- Routing and Layout
  - App configures BrowserRouter, defines public and protected routes, and renders shared layout elements (Navbar and Footer) around the main content area.
- Authentication Context
  - AuthProvider manages user session state, loading state, and exposes login/signup/logout functions. It persists tokens and user data to localStorage and restores them on mount.
- Protected Route
  - ProtectedRoute enforces authentication by checking user presence and loading state, rendering a loading screen while initializing, and redirecting unauthenticated users to the login page.
- Navigation and Theme
  - Navbar displays responsive navigation links, user actions, and a theme toggle that switches between light and dark modes using CSS custom properties stored in the data attribute of the document element.
- Reusable UI Components
  - ProductCard encapsulates product presentation with hover effects, badges, ratings, pricing, and quick actions.
- Pages
  - Landing showcases hero, features, categories, and product grids with animations.
  - Login and Signup implement form validation, loading states, and social login placeholders.
  - Dashboard presents user profile, stats, orders, achievements, and eco impact metrics.

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)

## Architecture Overview
The application adheres to a component-based architecture with:
- Functional components and hooks for state and lifecycle.
- Centralized state via React Context (AuthContext) to avoid prop drilling.
- Declarative routing with React Router DOM for navigation and protected routes.
- Modular CSS with CSS custom properties enabling theme switching and consistent design tokens.
- Vite 5.0.0 for fast development and optimized builds.

```mermaid
graph TB
subgraph "Runtime"
RM["React Runtime"]
RR["React Router"]
FM["Framer Motion"]
end
subgraph "State Layer"
AP["AuthProvider<br/>AuthContext"]
end
subgraph "UI Layer"
NAV["Navbar"]
LYT["Layout Wrapper"]
PRC["ProtectedRoute"]
PGS["Pages"]
UIC["Reusable UI Components"]
end
subgraph "Styling"
CSSV["CSS Custom Properties"]
MOD["Modular CSS"]
end
subgraph "Build"
VCFG["Vite Config"]
PKG["package.json"]
end
RM --> NAV
RM --> PRC
RM --> PGS
RM --> UIC
RR --> PRC
RR --> PGS
FM --> PGS
AP --> NAV
AP --> PRC
NAV --> CSSV
PGS --> CSSV
UIC --> CSSV
CSSV --> MOD
VCFG --> PKG
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:1-25](file://client/package.json#L1-L25)

## Detailed Component Analysis

### AuthContext Provider System
The AuthContext provider centralizes authentication state and actions:
- State: user, loading.
- Initialization: On mount, reads authToken and userData from localStorage to restore session.
- Actions: login, signup, logout persist tokens and user data; login/signup simulate asynchronous operations.
- Consumption: Custom hook useAuth ensures consumers are within the provider and throws if misused.

```mermaid
classDiagram
class AuthProvider {
+user any
+loading boolean
+login(email, password) Promise
+signup(name, email, password) Promise
+logout() void
}
class AuthContext {
<<Context>>
}
class useAuth {
+returns : {user, login, signup, logout, loading}
}
AuthProvider --> AuthContext : "provides"
useAuth --> AuthContext : "consumes"
```

**Diagram sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

### Protected Routes and Navigation
ProtectedRoute enforces authentication:
- While loading, renders a loading screen using Framer Motion.
- If user is absent, redirects to /login.
- Otherwise, renders children (e.g., Dashboard).

```mermaid
sequenceDiagram
participant U as "User"
participant PR as "ProtectedRoute"
participant AC as "AuthContext"
participant RR as "React Router"
U->>PR : Navigate to protected route
PR->>AC : useAuth()
AC-->>PR : {user, loading}
alt loading
PR-->>U : Show loading screen
else authenticated
PR-->>RR : Render children
else unauthenticated
PR-->>RR : Redirect to /login
end
```

**Diagram sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [App.jsx:41-49](file://client/src/App.jsx#L41-L49)

### Routing Architecture with React Router DOM 6.20.0
- BrowserRouter wraps the app.
- Public routes: /, /login, /signup.
- Protected route: /dashboard rendered inside ProtectedRoute.
- Page transitions: AnimatePresence with Framer Motion coordinates route changes.

```mermaid
flowchart TD
Start(["App mounts"]) --> Setup["BrowserRouter setup"]
Setup --> Routes["Define Routes"]
Routes --> Public["Public: /, /login, /signup"]
Routes --> Protected["Protected: /dashboard"]
Protected --> Guard["ProtectedRoute checks auth"]
Guard --> |Loading| Loading["Show loading screen"]
Guard --> |Authenticated| Dashboard["Render Dashboard"]
Guard --> |Not Authenticated| Redirect["Redirect to /login"]
```

**Diagram sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

### Styling Strategy: CSS Custom Properties, Modular CSS, and Theme Switching
- Global variables: CSS custom properties in :root define primary colors, neutral palette, shadows, radii, transitions, and container sizes. Dark mode toggles the data-theme attribute on html.
- Component and page styles: Modular CSS files separate concerns (components.css, pages.css) and leverage variables for consistency.
- Theme switching: Navbar reads/writes theme preference to localStorage and applies the data-theme attribute to enable dark mode styles.

```mermaid
flowchart TD
Init["On Navbar mount"] --> LoadTheme["Read theme from localStorage"]
LoadTheme --> HasTheme{"Theme exists?"}
HasTheme --> |Yes| Apply["Apply data-theme to <html>"]
HasTheme --> |No| Default["Remain light theme"]
Apply --> Toggle["User toggles theme"]
Toggle --> Save["Write theme to localStorage"]
Save --> Update["Update data-theme attribute"]
```

**Diagram sources**
- [Navbar.jsx:35-52](file://client/src/components/Navbar.jsx#L35-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

**Section sources**
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)

### Component Composition Patterns and Prop Drilling Alternatives
- Composition via Higher-Order Components: ProtectedRoute composes children with authentication checks.
- Context-based prop drilling elimination: useAuth eliminates passing user and actions down multiple component layers.
- Shared layout: App composes Navbar, Footer, and page content without deep prop chains.

**Section sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:84-91](file://client/src/context/AuthContext.jsx#L84-L91)
- [App.jsx:25-59](file://client/src/App.jsx#L25-L59)

### Build System with Vite 5.0.0 and React Plugin
- Vite configuration enables React Fast Refresh and JSX transforms.
- Scripts: dev, build, preview.
- Dependencies: React 18, React Router DOM 6.20.0, Framer Motion, Lucide React.

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:1-25](file://client/package.json#L1-L25)

## Dependency Analysis
The application’s runtime dependencies and their roles:
- react, react-dom: UI framework and renderer.
- react-router-dom: Routing and navigation.
- framer-motion: Page transitions and micro-interactions.
- lucide-react: Icons used across components.

```mermaid
graph LR
PJ["package.json"] --> R["react"]
PJ --> RD["react-dom"]
PJ --> RRD["react-router-dom"]
PJ --> FM["framer-motion"]
PJ --> LR["lucide-react"]
VC["vite.config.js"] --> VR["@vitejs/plugin-react"]
PJ --> VR
```

**Diagram sources**
- [package.json:1-25](file://client/package.json#L1-L25)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

**Section sources**
- [package.json:1-25](file://client/package.json#L1-L25)

## Performance Considerations
- Lazy loading and code splitting: Consider lazy-loading heavy pages (e.g., Dashboard) to reduce initial bundle size.
- CSS-in-JS alternatives: Keep modular CSS for predictable caching; avoid dynamic class generation in hot loops.
- Image optimization: Use modern formats and lazy loading attributes on images.
- Minimize re-renders: Use memoization for expensive computations and stable callbacks in child components.
- Animations: Prefer hardware-accelerated properties (transform/opacity) and throttle scroll-driven animations.
- LocalStorage usage: Persist only essential data; avoid large payloads in storage.

## Troubleshooting Guide
- Authentication state not restored
  - Verify localStorage keys exist after login/signup and that AuthProvider reads them on mount.
- Protected route flicker or incorrect redirect
  - Ensure loading state is handled before checking user presence; confirm ProtectedRoute wraps the intended child.
- Theme not applying
  - Confirm data-theme attribute is set on html and dark mode selectors are present in index.css.
- Build errors
  - Ensure Vite and React plugin versions match package.json and run clean install if necessary.

**Section sources**
- [AuthContext.jsx:11-20](file://client/src/context/AuthContext.jsx#L11-L20)
- [ProtectedRoute.jsx:17-35](file://client/src/components/ProtectedRoute.jsx#L17-L35)
- [Navbar.jsx:35-52](file://client/src/components/Navbar.jsx#L35-L52)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Conclusion
EcoShop employs a clean, scalable frontend architecture centered on functional components, React Router for navigation, and a minimal yet powerful Context API for authentication. The styling system leverages CSS custom properties and modular CSS to support theme switching and maintain design consistency. With Vite 5.0.0, the build pipeline remains fast and developer-friendly. These choices enable straightforward extensibility, improved developer experience, and a solid foundation for future enhancements.