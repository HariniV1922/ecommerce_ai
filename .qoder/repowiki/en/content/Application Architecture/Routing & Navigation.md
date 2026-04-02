# Routing & Navigation

<cite>
**Referenced Files in This Document**
- [App.jsx](file://client/src/App.jsx)
- [main.jsx](file://client/src/main.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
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

## Introduction
This document explains the routing and navigation architecture built with React Router DOM and integrated with Framer Motion for smooth page transitions. It covers route configuration, authentication-based access control via a ProtectedRoute wrapper, navigation patterns, programmatic navigation, URL structure, route matching behavior, and state management. It also provides best practices for lazy loading and performance optimization.

## Project Structure
The routing system is centered around a single-page application with a shared layout and animated page transitions. The application uses React Router for declarative routing and Framer Motion for animated presence transitions.

```mermaid
graph TB
subgraph "Client Application"
A["main.jsx<br/>Entry point"]
B["App.jsx<br/>Router + Layout + Animations"]
C["Navbar.jsx<br/>Navigation bar"]
D["Footer.jsx<br/>Footer"]
E["ProtectedRoute.jsx<br/>Auth guard"]
F["AuthContext.jsx<br/>Auth state provider"]
G["Landing.jsx"]
H["Login.jsx"]
I["Signup.jsx"]
J["Dashboard.jsx"]
end
A --> B
B --> C
B --> D
B --> E
E --> J
B --> G
B --> H
B --> I
A --> F
F --> H
F --> I
F --> J
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

## Core Components
- Router and Layout: The application wraps the app in a router and renders a shared layout with a navbar, main content area, and footer. The main content area uses an animated presence container to coordinate page transitions.
- Route Configuration: Public routes include the landing page, login, and signup. The dashboard route is protected and rendered inside a ProtectedRoute wrapper.
- Authentication Guard: ProtectedRoute checks authentication state and either renders the protected content or redirects unauthenticated users to the login page. While loading, it displays a loading screen with Framer Motion animations.
- Auth Context: Provides user state, login/signup/logout functions, and a loading flag. It initializes from persisted local storage and exposes a custom hook for consuming components.
- Navigation: Programmatic navigation is used in forms to redirect after successful login/signup. The navbar conditionally renders links based on authentication state.

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)

## Architecture Overview
The routing architecture combines React Router DOM with Framer Motion for animated transitions. The App component defines routes and wraps the main content with an animated presence container. ProtectedRoute enforces authentication by checking the AuthContext state and redirecting when necessary.

```mermaid
sequenceDiagram
participant U as "User"
participant N as "Navbar.jsx"
participant R as "React Router DOM"
participant P as "ProtectedRoute.jsx"
participant A as "AuthContext.jsx"
participant D as "Dashboard.jsx"
U->>N : Click "Dashboard"
N->>R : Navigate to "/dashboard"
R->>P : Render ProtectedRoute
P->>A : useAuth()
A-->>P : {user, loading}
alt loading
P-->>U : Show loading screen with Framer Motion
else authenticated
P->>D : Render Dashboard
D-->>U : Dashboard content
else not authenticated
P-->>R : Redirect to "/login"
end
```

**Diagram sources**
- [App.jsx:34-49](file://client/src/App.jsx#L34-L49)
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [AuthContext.jsx:77-81](file://client/src/context/AuthContext.jsx#L77-L81)
- [Navbar.jsx:60-69](file://client/src/components/Navbar.jsx#L60-L69)

## Detailed Component Analysis

### Route Configuration and URL Structure
- Public routes:
  - "/" renders the Landing page.
  - "/login" renders the Login page.
  - "/signup" renders the Signup page.
- Protected route:
  - "/dashboard" is guarded by ProtectedRoute and renders the Dashboard page.

URL structure and matching:
- The application uses React Router’s default route matching behavior. Paths are exact matches by default in modern React Router versions. There are no route parameters or dynamic segments in the current configuration.

Programmatic navigation:
- Forms in Login and Signup use programmatic navigation to redirect to "/dashboard" upon successful authentication or registration.

**Section sources**
- [App.jsx:36-49](file://client/src/App.jsx#L36-L49)
- [Login.jsx:87-94](file://client/src/pages/Login.jsx#L87-L94)
- [Signup.jsx:129-137](file://client/src/pages/Signup.jsx#L129-L137)

### ProtectedRoute Implementation
ProtectedRoute enforces authentication:
- Reads user and loading from AuthContext.
- While loading, renders a loading screen with Framer Motion animations.
- If user is null, redirects to "/login" using Navigate.
- Otherwise, renders children (the protected page).

```mermaid
flowchart TD
Start(["ProtectedRoute"]) --> CheckLoading["Check loading flag"]
CheckLoading --> |true| ShowLoading["Render loading screen<br/>with Framer Motion"]
CheckLoading --> |false| CheckUser["Check user"]
CheckUser --> |null| Redirect["Navigate to /login"]
CheckUser --> |exists| RenderChildren["Render children (protected page)"]
```

**Diagram sources**
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)

**Section sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

### Authentication Context and State Management
AuthContext manages:
- State: user, loading.
- Initialization: On mount, reads authToken and userData from localStorage and sets user accordingly; then clears loading.
- Actions: login, signup, logout. Both login and signup persist tokens and user data to localStorage and update context state. Logout removes persisted data and resets user state.
- Hook: useAuth provides access to the context.

```mermaid
classDiagram
class AuthContext {
+user
+loading
+login(email, password)
+signup(name, email, password)
+logout()
}
class AuthProvider {
+value : {user, login, signup, logout, loading}
}
class useAuth {
+returns : {user, login, signup, logout, loading}
}
AuthProvider --> AuthContext : "provides"
useAuth --> AuthContext : "consumes"
```

**Diagram sources**
- [AuthContext.jsx:7-81](file://client/src/context/AuthContext.jsx#L7-L81)

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

### Navigation Patterns and Conditional Rendering
- Navbar conditionally renders links based on authentication state:
  - Unauthenticated: Home, Login, Signup.
  - Authenticated: Home, Dashboard.
- Logout triggers AuthContext.logout and navigates to "/".
- Programmatic navigation is used in Login and Signup forms after successful actions.

**Section sources**
- [Navbar.jsx:60-69](file://client/src/components/Navbar.jsx#L60-L69)
- [Navbar.jsx:54-58](file://client/src/components/Navbar.jsx#L54-L58)
- [Login.jsx:87-94](file://client/src/pages/Login.jsx#L87-L94)
- [Signup.jsx:129-137](file://client/src/pages/Signup.jsx#L129-L137)

### Page Transitions and Animations
- App wraps Routes in an AnimatePresence container with mode "wait". This ensures smooth transitions between pages.
- Individual pages and components use Framer Motion for micro-interactions (e.g., hero sections, cards, dashboard sidebar and content).
- ProtectedRoute uses Framer Motion to animate the loading screen.

```mermaid
sequenceDiagram
participant R as "React Router DOM"
participant AP as "App.jsx"
participant AM as "AnimatePresence"
participant P as "Page Component"
R->>AP : Match route
AP->>AM : Wrap matched element
AM->>P : Mount/Animate page
Note over AP,P : Framer Motion handles enter/exit animations
```

**Diagram sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProtectedRoute.jsx:20-29](file://client/src/components/ProtectedRoute.jsx#L20-L29)

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)

### Route Matching and Navigation State
- Route matching: Exact path matching for "/", "/login", "/signup", and "/dashboard".
- Navigation state: AuthContext.user determines whether a user is authenticated. ProtectedRoute relies on this to decide rendering or redirection.
- Programmatic navigation: useNavigate is used in Login and Signup to redirect after successful actions.

**Section sources**
- [App.jsx:36-49](file://client/src/App.jsx#L36-L49)
- [AuthContext.jsx:77-81](file://client/src/context/AuthContext.jsx#L77-L81)
- [Login.jsx:17-18](file://client/src/pages/Login.jsx#L17-L18)
- [Signup.jsx:19-20](file://client/src/pages/Signup.jsx#L19-L20)

## Dependency Analysis
External libraries and their roles:
- react-router-dom: Provides routing primitives (BrowserRouter, Routes, Route, Navigate, Link, useNavigate, useAuth).
- framer-motion: Provides AnimatePresence for page transitions and motion components for micro-interactions.
- lucide-react: Icons used across navigation and pages.

```mermaid
graph LR
RR["react-router-dom"] --> APP["App.jsx"]
RR --> PR["ProtectedRoute.jsx"]
RR --> LG["Login.jsx"]
RR --> SG["Signup.jsx"]
FM["framer-motion"] --> APP
FM --> PR
FM --> LG
FM --> SG
LUC["lucide-react"] --> NAV["Navbar.jsx"]
LUC --> LG
LUC --> SG
LUC --> DASH["Dashboard.jsx"]
```

**Diagram sources**
- [package.json:11-16](file://client/package.json#L11-L16)
- [App.jsx:1-7](file://client/src/App.jsx#L1-L7)
- [ProtectedRoute.jsx:1-3](file://client/src/components/ProtectedRoute.jsx#L1-L3)
- [Navbar.jsx:5-15](file://client/src/components/Navbar.jsx#L5-L15)
- [Login.jsx:5-14](file://client/src/pages/Login.jsx#L5-L14)
- [Signup.jsx:5-16](file://client/src/pages/Signup.jsx#L5-L16)
- [Dashboard.jsx:5-19](file://client/src/pages/Dashboard.jsx#L5-L19)

**Section sources**
- [package.json:1-25](file://client/package.json#L1-L25)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## Performance Considerations
- Current setup:
  - All pages are eagerly loaded. There is no explicit lazy loading configured.
  - Framer Motion animations are used for page transitions and micro-interactions.
- Recommendations:
  - Lazy load routes using React.lazy and Suspense to reduce initial bundle size. This is especially beneficial for larger pages like Dashboard.
  - Defer heavy computations until after hydration to minimize blocking.
  - Keep animations lightweight; prefer transform and opacity for GPU-accelerated animations.
  - Use React.memo for frequently re-rendered components and useMemo/useCallback for derived data.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Redirect loop to "/login":
  - Cause: user is null but ProtectedRoute still redirects. Verify AuthContext initialization and localStorage persistence.
  - Resolution: Ensure localStorage contains valid authToken and userData on mount.
- Stuck on loading screen:
  - Cause: loading remains true indefinitely.
  - Resolution: Confirm AuthContext initialization completes and loading is set to false after checking localStorage.
- Navigation not working:
  - Cause: useNavigate not used or incorrect path.
  - Resolution: Ensure useNavigate is called with the correct path after successful login/signup.
- Animation glitches:
  - Cause: conflicting animations or missing AnimatePresence.
  - Resolution: Wrap Routes with AnimatePresence and ensure each page has unique keys or stable identity.

**Section sources**
- [ProtectedRoute.jsx:18-30](file://client/src/components/ProtectedRoute.jsx#L18-L30)
- [AuthContext.jsx:12-20](file://client/src/context/AuthContext.jsx#L12-L20)
- [Login.jsx:87-94](file://client/src/pages/Login.jsx#L87-L94)
- [Signup.jsx:129-137](file://client/src/pages/Signup.jsx#L129-L137)
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)

## Conclusion
The application employs a clean, declarative routing architecture with React Router DOM and integrates Framer Motion for polished page transitions. Authentication is enforced via a dedicated ProtectedRoute wrapper backed by a centralized AuthContext. The current setup is straightforward and effective for small to medium-sized applications. For scalability, consider adopting lazy loading and optimizing animations to improve performance.