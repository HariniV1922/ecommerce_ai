# Development Workflow

<cite>
**Referenced Files in This Document**
- [package.json](file://client/package.json)
- [vite.config.js](file://client/vite.config.js)
- [index.html](file://client/index.html)
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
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
10. [Appendices](#appendices)

## Introduction
This document describes the development workflow for the client application, focusing on the Vite 5.0.0 build configuration, development server, hot module replacement (HMR), asset optimization, and related scripts. It also covers React plugin integration, TypeScript support, development tools, debugging and profiling strategies, code quality practices, component lifecycle, testing integration, and deployment preparation.

## Project Structure
The client application follows a conventional React + Vite setup with a clear separation of concerns:
- Application entry point renders the root React tree and wraps the app with providers.
- Routing is configured via React Router with protected routes.
- Styling is organized into global base styles and feature-specific component/page styles.
- Development scripts are minimal and delegate to Vite.

```mermaid
graph TB
A["index.html<br/>Root container"] --> B["main.jsx<br/>Render root"]
B --> C["App.jsx<br/>Routing and layout"]
C --> D["Navbar.jsx<br/>Navigation and theme"]
C --> E["ProtectedRoute.jsx<br/>Auth gating"]
C --> F["Landing.jsx<br/>Public home"]
C --> G["Login.jsx<br/>Auth form"]
C --> H["Signup.jsx<br/>Auth form"]
C --> I["Dashboard.jsx<br/>User area"]
I --> J["ProductCard.jsx<br/>Reusable component"]
C --> K["AuthContext.jsx<br/>Global auth state"]
L["vite.config.js<br/>React plugin"] --> M["package.json<br/>Scripts and deps"]
N["index.css<br/>Base vars/reset"] --> O["components.css<br/>UI components"]
P["pages.css<br/>Page layouts"] --> C
```

**Diagram sources**
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:1-25](file://client/package.json#L1-L25)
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
- Vite configuration enables the React plugin for JSX/TSX transforms and fast refresh.
- The React application bootstraps the root DOM node and mounts the App inside StrictMode with an AuthProvider wrapper.
- App configures routing, layout, and integrates animations via Framer Motion.
- ProtectedRoute enforces authentication for the dashboard route.
- AuthContext manages user state, login/signup/logout, and persistence in localStorage.
- Styling leverages CSS variables, dark mode attributes, and modular component/page CSS.

Key implementation references:
- Vite config and scripts: [vite.config.js:1-8](file://client/vite.config.js#L1-L8), [package.json:6-10](file://client/package.json#L6-L10)
- App shell and routing: [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- Root render and provider: [main.jsx:1-14](file://client/src/main.jsx#L1-L14), [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- Protected route: [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- Styling foundation: [index.css:1-368](file://client/src/styles/index.css#L1-L368), [components.css:1-696](file://client/src/styles/components.css#L1-L696), [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:6-10](file://client/package.json#L6-L10)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

## Architecture Overview
The runtime architecture centers on React Router for navigation, Framer Motion for page transitions, and a simple AuthContext for state management. The Vite dev server serves the SPA with HMR enabled by the React plugin.

```mermaid
graph TB
subgraph "Browser Runtime"
R["React Router DOM"] --> A["App.jsx"]
A --> L["Landing.jsx"]
A --> LR["Login.jsx"]
A --> SU["Signup.jsx"]
A --> D["Dashboard.jsx"]
D --> PC["ProductCard.jsx"]
A --> PR["ProtectedRoute.jsx"]
PR --> AC["AuthContext.jsx"]
A --> NB["Navbar.jsx"]
end
subgraph "Build Tooling"
V["Vite Dev Server"] --> RC["@vitejs/plugin-react"]
RC --> JSX[".jsx files"]
JSX --> B["Bundle"]
B --> HMR["Fast Refresh (HMR)"]
end
subgraph "Styling"
ICSS["index.css"]
CCSS["components.css"]
PCSS["pages.css"]
end
A --- ICSS
NB --- CCSS
D --- PCSS
```

**Diagram sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Detailed Component Analysis

### Vite Build and Development Server
- Scripts:
  - dev: starts the Vite dev server.
  - build: produces optimized production assets.
  - preview: serves the built assets locally for verification.
- Plugin:
  - React plugin is enabled, enabling JSX transforms and Fast Refresh.

```mermaid
flowchart TD
Start(["Developer runs npm/yarn script"]) --> Dev{"Script?"}
Dev --> |dev| ViteDev["Vite Dev Server"]
Dev --> |build| ViteBuild["Vite Production Build"]
Dev --> |preview| VitePreview["Vite Preview Server"]
ViteDev --> Plugins["Load plugins (@vitejs/plugin-react)"]
Plugins --> HMR["Enable HMR for React"]
HMR --> Serve["Serve dev server on localhost"]
ViteBuild --> Optimize["Optimize assets and code"]
Optimize --> Output["Emit dist/"]
VitePreview --> Static["Serve dist/ statically"]
```

**Diagram sources**
- [package.json:6-10](file://client/package.json#L6-L10)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

**Section sources**
- [package.json:6-10](file://client/package.json#L6-L10)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

### React Plugin Integration and Fast Refresh
- The React plugin provides JSX/TSX transforms and Fast Refresh for instant feedback during development.
- No additional configuration is present in the Vite config; defaults apply.

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

### TypeScript Support
- The project declares @types/react and @types/react-dom as devDependencies, indicating type support is available for React components.
- No tsconfig is present in the repository; therefore, TypeScript usage relies on default Vite/React plugin behavior and ambient types.

**Section sources**
- [package.json:18-22](file://client/package.json#L18-L22)

### Development Tools and Browser DevTools
- Use the browser’s DevTools Network tab to inspect asset requests and HMR updates.
- Inspect the Elements panel to verify CSS variables and dark mode attributes applied to the document root.
- Use Performance and Memory panels to profile rendering and detect unnecessary re-renders.

[No sources needed since this section provides general guidance]

### Debugging Strategies
- StrictMode is enabled at the root, surfacing potential side effects and deprecated APIs early.
- ProtectedRoute displays a loading state while authentication resolves; monitor this during login/signup flows.
- Navbar toggles dark mode via a data attribute on the document element; verify attribute presence and CSS variable overrides.

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

### Performance Profiling Techniques
- Measure First Contentful Paint (FCP) and Largest Contentful Paint (LCP) using the Performance panel.
- Record long tasks and frame metrics to identify layout thrashing or heavy renders.
- Observe HMR update durations and network requests to optimize rebuild times.

[No sources needed since this section provides general guidance]

### Code Quality Tools and Formatting Standards
- No linter or formatter configuration files are present in the repository.
- Recommended practices:
  - Introduce ESLint and Prettier with React and JSX presets.
  - Enforce consistent formatting and basic React rules.
  - Run checks pre-commit and in CI.

[No sources needed since this section provides general guidance]

### Component Development Lifecycle
- Create or modify .jsx files under src/components and src/pages.
- Import styles from src/styles as needed.
- Wrap new pages in ProtectedRoute when requiring authentication.
- Test locally using the dev script and verify routing and state flows.

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)

### Testing Integration
- No test framework is configured in the repository.
- Recommended practices:
  - Add Vitest and React Testing Library for unit and component tests.
  - Configure test environment mirroring Vite’s JSX handling.
  - Run tests in CI and integrate coverage reporting.

[No sources needed since this section provides general guidance]

### Continuous Development Practices
- Keep dependencies updated and review changelogs for Vite and React plugin.
- Monitor HMR stability and rebuild times; split large components and avoid unnecessary re-renders.
- Use CSS custom properties and modular CSS to minimize style conflicts.

[No sources needed since this section provides general guidance]

### Build Optimization and Bundle Analysis
- Production builds are generated via the build script; analyze output using Vite’s built-in preview or external tools.
- Consider:
  - Code splitting for routes.
  - Asset optimization (images, fonts).
  - Minification and tree-shaking (handled by Vite/underlying bundler).

**Section sources**
- [package.json:8-8](file://client/package.json#L8-L8)

### Deployment Preparation Workflows
- After running the build script, serve the dist/ folder using the preview script to validate production behavior.
- Integrate with hosting platforms by pointing the static site root to the dist/ directory.

**Section sources**
- [package.json:8-9](file://client/package.json#L8-L9)

## Dependency Analysis
The application depends on React, React Router DOM, Framer Motion, and Lucide React for UI and interactions. The Vite configuration relies on @vitejs/plugin-react.

```mermaid
graph LR
P["package.json"] --> D1["react"]
P --> D2["react-dom"]
P --> D3["react-router-dom"]
P --> D4["framer-motion"]
P --> D5["lucide-react"]
P --> DD1["@types/react"]
P --> DD2["@types/react-dom"]
P --> DD3["@vitejs/plugin-react"]
P --> DD4["vite (dev)"]
VC["vite.config.js"] --> DD3
```

**Diagram sources**
- [package.json:11-23](file://client/package.json#L11-L23)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

**Section sources**
- [package.json:11-23](file://client/package.json#L11-L23)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Performance Considerations
- Prefer lazy loading for non-critical routes and images.
- Minimize heavy computations in render; memoize where appropriate.
- Use CSS custom properties for theming to avoid costly JS-driven style recalculations.
- Monitor HMR updates and avoid excessive re-renders in frequently updated components.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
- Authentication state not persisting:
  - Verify localStorage keys and AuthContext provider wrapping the app.
- Protected route redirects unexpectedly:
  - Check loading state and user presence in AuthContext.
- Dark mode not applying:
  - Confirm data attribute on document element and CSS variable overrides.

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Navbar.jsx:34-52](file://client/src/components/Navbar.jsx#L34-L52)
- [index.css:47-58](file://client/src/styles/index.css#L47-L58)

## Conclusion
The project uses a streamlined Vite + React setup with minimal configuration. The development workflow emphasizes rapid iteration via HMR, clear routing with protected areas, and a cohesive styling system. Extending the workflow with linting, formatting, testing, and performance monitoring will further improve maintainability and reliability.

## Appendices
- Entry point and provider setup: [main.jsx:1-14](file://client/src/main.jsx#L1-L14), [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- Routing and layout: [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- Protected route pattern: [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- Styling foundation: [index.css:1-368](file://client/src/styles/index.css#L1-L368), [components.css:1-696](file://client/src/styles/components.css#L1-L696), [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)