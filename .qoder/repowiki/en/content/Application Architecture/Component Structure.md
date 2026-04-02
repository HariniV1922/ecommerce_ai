# Component Structure

<cite>
**Referenced Files in This Document**
- [App.jsx](file://client/src/App.jsx)
- [main.jsx](file://client/src/main.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
- [index.css](file://client/src/styles/index.css)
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
This document explains the component structure of the EcoShop application. It covers the hierarchical organization of React components, including the main App component as the root container, page-level components (Landing, Login, Signup, Dashboard), reusable UI components (Navbar, Footer, ProductCard), and utility components (ProtectedRoute). It documents component composition patterns, prop passing strategies, lifecycle management, and how components are organized by responsibility and file structure. It also includes examples of component relationships, parent-child communication patterns, and the overall component tree hierarchy, along with best practices for component development.

## Project Structure
The application follows a feature-based structure with clear separation between pages, components, context, and styles:
- Root entry point initializes the app with the authentication provider and renders the App component.
- App defines routing and layout, rendering shared UI (Navbar and Footer) around page routes.
- Pages implement page-specific logic and UI.
- Shared UI components encapsulate reusable presentation and behavior.
- ProtectedRoute enforces authentication for protected routes.
- AuthContext manages authentication state and exposes hooks for consuming components.
- Styles are split into global variables and theme, component-specific styles, and page-specific styles.

```mermaid
graph TB
subgraph "Entry Point"
MAIN["main.jsx"]
end
subgraph "Application Root"
APP["App.jsx"]
end
subgraph "Shared UI"
NAV["Navbar.jsx"]
FOOTER["Footer.jsx"]
PROTECTED["ProtectedRoute.jsx"]
end
subgraph "Pages"
LANDING["Landing.jsx"]
LOGIN["Login.jsx"]
SIGNUP["Signup.jsx"]
DASHBOARD["Dashboard.jsx"]
end
subgraph "Reusable Components"
PRODUCT_CARD["ProductCard.jsx"]
end
subgraph "Context"
AUTH_CTX["AuthContext.jsx"]
end
subgraph "Styles"
INDEX_CSS["index.css"]
COMPONENTS_CSS["components.css"]
PAGES_CSS["pages.css"]
end
MAIN --> APP
APP --> NAV
APP --> FOOTER
APP --> LANDING
APP --> LOGIN
APP --> SIGNUP
APP --> PROTECTED
PROTECTED --> DASHBOARD
LANDING --> PRODUCT_CARD
APP --> AUTH_CTX
MAIN --> AUTH_CTX
APP --> INDEX_CSS
APP --> COMPONENTS_CSS
APP --> PAGES_CSS
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

## Core Components
This section outlines the primary components and their responsibilities:
- App: Root container that sets up routing, layout, and page transitions.
- Navbar: Navigation bar with responsive behavior, dark mode toggle, and user actions.
- Footer: Multi-column footer with links, contact info, and newsletter subscription.
- ProductCard: Reusable product card with hover effects, ratings, pricing, and quick view.
- ProtectedRoute: Authentication guard that protects routes and handles loading states.
- Pages: Landing (marketing and showcase), Login (authentication), Signup (registration), Dashboard (authenticated user area).
- AuthContext: Provides authentication state and methods to consuming components.

Key composition patterns:
- App composes Navbar, Footer, and page routes.
- ProtectedRoute composes child components and guards access.
- Landing composes ProductCard multiple times to render product grids.
- Navbar consumes AuthContext to adapt behavior based on user state.

Prop passing strategies:
- App passes route elements to React Router.
- ProtectedRoute receives children via props.
- ProductCard receives product data and index for staggered animations.
- Pages receive form state and handlers for interactive forms.

Lifecycle management:
- App uses AnimatePresence for page transitions.
- Navbar uses scroll and local storage effects for theme persistence.
- ProtectedRoute uses loading state during auth checks.
- Pages manage form state and validation lifecycles.

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Architecture Overview
The application uses a layered architecture:
- Entry point initializes the React root and wraps the app with AuthProvider.
- App orchestrates routing and layout, rendering shared UI around page content.
- ProtectedRoute enforces authentication for the Dashboard route.
- Pages encapsulate page-specific logic and UI.
- Shared components encapsulate reusable UI and interactions.
- Context provides centralized authentication state and methods.
- Styles are modularized across global variables/theme, component-specific, and page-specific styles.

```mermaid
graph TB
MAIN["main.jsx<br/>Initialize root and AuthProvider"] --> APP["App.jsx<br/>Routing and layout"]
APP --> NAV["Navbar.jsx<br/>Navigation and theme"]
APP --> FOOTER["Footer.jsx<br/>Footer content"]
APP --> ROUTES["React Router Routes"]
ROUTES --> LANDING["Landing.jsx<br/>Marketing and showcase"]
ROUTES --> LOGIN["Login.jsx<br/>Authentication form"]
ROUTES --> SIGNUP["Signup.jsx<br/>Registration form"]
ROUTES --> PROTECTED["ProtectedRoute.jsx<br/>Auth guard"]
PROTECTED --> DASHBOARD["Dashboard.jsx<br/>User dashboard"]
LANDING --> PRODUCT_CARD["ProductCard.jsx<br/>Product grid"]
APP --> AUTH_CTX["AuthContext.jsx<br/>Auth state and methods"]
APP --> STYLES["CSS Modules<br/>index.css + components.css + pages.css"]
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [index.css:1-368](file://client/src/styles/index.css#L1-L368)
- [components.css:1-696](file://client/src/styles/components.css#L1-L696)
- [pages.css:1-800](file://client/src/styles/pages.css#L1-L800)

## Detailed Component Analysis

### App Component
- Purpose: Root container that sets up routing, layout, and page transitions.
- Responsibilities:
  - Renders Navbar and Footer around page content.
  - Defines public routes (Landing, Login, Signup).
  - Protects the Dashboard route using ProtectedRoute.
  - Applies AnimatePresence for page transitions.
- Composition:
  - Imports and composes Navbar, Footer, ProtectedRoute, and page components.
  - Uses React Router Routes and Route elements.
- Prop passing:
  - Passes child components to ProtectedRoute via props.
- Lifecycle:
  - Uses AnimatePresence for page transitions.
- Best practices:
  - Centralizes routing and layout concerns.
  - Keeps App lean by delegating to specialized components.

```mermaid
sequenceDiagram
participant Browser as "Browser"
participant Main as "main.jsx"
participant App as "App.jsx"
participant Router as "React Router"
participant Nav as "Navbar.jsx"
participant Footer as "Footer.jsx"
participant Protected as "ProtectedRoute.jsx"
participant Page as "Page Component"
Browser->>Main : Load application
Main->>App : Render App inside AuthProvider
App->>Router : Define Routes
Router->>Nav : Render Navbar
Router->>Footer : Render Footer
Router->>Page : Render matched page
Router->>Protected : Wrap protected route
Protected->>Page : Render child component
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

### Navbar Component
- Purpose: Navigation bar with responsive behavior, dark mode toggle, and user actions.
- Responsibilities:
  - Displays logo and navigation links.
  - Handles scroll effect and mobile menu toggle.
  - Manages dark mode with theme persistence in local storage.
  - Integrates with AuthContext to show login/signup or user profile/logout.
- Composition:
  - Uses Framer Motion for animations.
  - Consumes AuthContext for user state and logout action.
- Prop passing:
  - Receives no props; uses context and router hooks internally.
- Lifecycle:
  - Adds and removes scroll event listener.
  - Reads theme preference from local storage on mount.
- Best practices:
  - Encapsulates theme logic and scroll behavior.
  - Uses declarative animations for smooth UX.

```mermaid
flowchart TD
Start(["Mount Navbar"]) --> CheckTheme["Check local storage for theme"]
CheckTheme --> ApplyTheme{"Theme set?"}
ApplyTheme --> |Yes| SetTheme["Apply theme to documentElement"]
ApplyTheme --> |No| DefaultTheme["Use light theme"]
SetTheme --> ListenScroll["Add scroll listener"]
DefaultTheme --> ListenScroll
ListenScroll --> ToggleDarkMode["Toggle dark mode handler"]
ToggleDarkMode --> PersistTheme["Persist theme in local storage"]
PersistTheme --> UpdateDOM["Update documentElement attributes"]
UpdateDOM --> RenderUI["Render navigation UI"]
RenderUI --> End(["Unmount Navbar"])
```

**Diagram sources**
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)

### Footer Component
- Purpose: Multi-column footer with brand info, links, contact details, and newsletter.
- Responsibilities:
  - Renders brand section with logo and description.
  - Provides navigation links grouped by categories.
  - Implements newsletter subscription form.
  - Uses Framer Motion for staggered animations on view.
- Composition:
  - Uses Framer Motion for entrance animations.
  - Uses Lucide icons for visual elements.
- Prop passing:
  - Receives no props; renders static content.
- Lifecycle:
  - Uses viewport-based animations for in-view triggers.
- Best practices:
  - Organizes content into responsive grid sections.
  - Provides clear call-to-action for newsletter.

```mermaid
flowchart TD
Mount(["Mount Footer"]) --> BuildSections["Build footer sections"]
BuildSections --> AnimateBrand["Animate brand section on view"]
AnimateBrand --> AnimateLinks["Animate support links on view"]
AnimateLinks --> AnimateNewsletter["Animate newsletter section on view"]
AnimateNewsletter --> End(["Footer ready"])
```

**Diagram sources**
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)

**Section sources**
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)

### ProductCard Component
- Purpose: Reusable product card for displaying product information and actions.
- Responsibilities:
  - Renders product image, title, rating, pricing, and badges.
  - Handles wishlist toggle and quick view overlay.
  - Implements staggered animations for grid layouts.
- Composition:
  - Uses Framer Motion for entrance and hover effects.
  - Uses Lucide icons for actions.
- Prop passing:
  - Receives product object and index for staggered animations.
- Lifecycle:
  - Manages local state for hover and liked status.
- Best practices:
  - Encapsulates product presentation and interactions.
  - Supports badges and pricing calculations.

```mermaid
classDiagram
class ProductCard {
+props product
+props index
+useState isLiked
+useState isHovered
+render()
}
```

**Diagram sources**
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)

**Section sources**
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)

### ProtectedRoute Component
- Purpose: Authentication guard for protected routes.
- Responsibilities:
  - Checks authentication state from AuthContext.
  - Shows loading state while checking auth.
  - Redirects unauthenticated users to login.
  - Renders children when authenticated.
- Composition:
  - Uses Framer Motion for loading screen transitions.
  - Consumes AuthContext for user and loading state.
- Prop passing:
  - Receives children via props.
- Lifecycle:
  - Handles loading state during auth initialization.
- Best practices:
  - Centralizes auth logic for route protection.
  - Provides clear feedback during auth checks.

```mermaid
flowchart TD
Start(["ProtectedRoute"]) --> CheckLoading{"Auth loading?"}
CheckLoading --> |Yes| ShowLoading["Show loading screen"]
CheckLoading --> |No| CheckUser{"User authenticated?"}
CheckUser --> |No| Redirect["Redirect to /login"]
CheckUser --> |Yes| RenderChildren["Render children"]
ShowLoading --> End(["End"])
Redirect --> End
RenderChildren --> End
```

**Diagram sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)

### Page Components

#### Landing Component
- Purpose: Marketing and product showcase page.
- Responsibilities:
  - Renders hero section with animated elements.
  - Displays features, categories, and product grid.
  - Uses ProductCard for product listings.
- Composition:
  - Uses Framer Motion for staggered animations.
  - Composes ProductCard multiple times.
- Prop passing:
  - Passes product data and index to ProductCard.
- Lifecycle:
  - Manages sample data locally.
- Best practices:
  - Organizes content into distinct sections.
  - Uses animations to guide user attention.

```mermaid
sequenceDiagram
participant App as "App.jsx"
participant Landing as "Landing.jsx"
participant ProductCard as "ProductCard.jsx"
App->>Landing : Render Landing
Landing->>ProductCard : Render multiple ProductCards
ProductCard-->>Landing : Rendered cards
Landing-->>App : Rendered landing page
```

**Diagram sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)

**Section sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)

#### Login Component
- Purpose: Authentication login page.
- Responsibilities:
  - Manages form state and validation.
  - Handles password visibility toggle.
  - Integrates with AuthContext for login.
- Composition:
  - Uses Framer Motion for form animations.
  - Consumes AuthContext for login function.
- Prop passing:
  - Receives no props; manages internal state.
- Lifecycle:
  - Validates on change and blur.
  - Handles async login with loading and error states.
- Best practices:
  - Separates form state from UI state.
  - Provides clear error messaging.

```mermaid
flowchart TD
Start(["Login Form"]) --> ChangeField["Handle input change"]
ChangeField --> BlurField["Handle field blur"]
BlurField --> Validate["Validate form"]
Validate --> Valid{"Valid?"}
Valid --> |No| ShowErrors["Show validation errors"]
Valid --> |Yes| Submit["Submit form"]
Submit --> Loading["Set loading state"]
Loading --> CallLogin["Call AuthContext.login"]
CallLogin --> Success{"Login success?"}
Success --> |Yes| Navigate["Navigate to /dashboard"]
Success --> |No| ShowError["Show error message"]
ShowErrors --> End(["End"])
Navigate --> End
ShowError --> End
```

**Diagram sources**
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)

#### Signup Component
- Purpose: Registration page with form validation and password strength.
- Responsibilities:
  - Manages form state and validation.
  - Shows password strength indicator.
  - Integrates with AuthContext for signup.
- Composition:
  - Uses Framer Motion for form animations.
  - Consumes AuthContext for signup function.
- Prop passing:
  - Receives no props; manages internal state.
- Lifecycle:
  - Validates on change and blur.
  - Handles async signup with loading and error states.
- Best practices:
  - Provides real-time feedback for password strength.
  - Ensures comprehensive validation.

```mermaid
flowchart TD
Start(["Signup Form"]) --> ChangeField["Handle input change"]
ChangeField --> BlurField["Handle field blur"]
BlurField --> Validate["Validate form"]
Validate --> Valid{"Valid?"}
Valid --> |No| ShowErrors["Show validation errors"]
Valid --> |Yes| Submit["Submit form"]
Submit --> Loading["Set loading state"]
Loading --> CallSignup["Call AuthContext.signup"]
CallSignup --> Success{"Signup success?"}
Success --> |Yes| Navigate["Navigate to /dashboard"]
Success --> |No| ShowError["Show error message"]
ShowErrors --> End(["End"])
Navigate --> End
ShowError --> End
```

**Diagram sources**
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)

#### Dashboard Component
- Purpose: Authenticated user dashboard with stats, orders, achievements, and eco impact.
- Responsibilities:
  - Displays user profile and navigation sidebar.
  - Shows statistics cards, recent orders, achievements, and eco impact.
  - Integrates with AuthContext for user data and logout.
- Composition:
  - Uses Framer Motion for staggered animations.
  - Consumes AuthContext for user and logout.
- Prop passing:
  - Receives no props; manages internal state for tabs and lists.
- Lifecycle:
  - Manages active tab state.
  - Uses status color mapping for order statuses.
- Best practices:
  - Organizes content into grid and sidebar layout.
  - Provides clear navigation and actions.

```mermaid
sequenceDiagram
participant Protected as "ProtectedRoute.jsx"
participant Dashboard as "Dashboard.jsx"
participant Auth as "AuthContext.jsx"
Protected->>Dashboard : Render Dashboard
Dashboard->>Auth : Read user and logout
Dashboard-->>Protected : Rendered dashboard
```

**Diagram sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)

### AuthContext
- Purpose: Centralized authentication state and methods.
- Responsibilities:
  - Stores user, loading state, and auth methods.
  - Persists auth token and user data in local storage.
  - Provides login, signup, and logout functions.
- Composition:
  - Exposes AuthProvider and useAuth hook.
- Prop passing:
  - Receives children via props.
- Lifecycle:
  - Initializes auth state on mount by reading local storage.
- Best practices:
  - Encapsulates auth logic and state.
  - Provides clear error handling and loading states.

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
+children
+render()
}
class useAuth {
+return context
}
AuthProvider --> AuthContext : "provides"
useAuth --> AuthContext : "consumes"
```

**Diagram sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Dependency Analysis
This section analyzes component dependencies and relationships:
- App depends on Router, Navbar, Footer, ProtectedRoute, and page components.
- ProtectedRoute depends on AuthContext for authentication state.
- Navbar depends on AuthContext for user state and logout.
- Landing depends on ProductCard for product listings.
- Login and Signup depend on AuthContext for authentication actions.
- main.jsx depends on App and AuthContext to initialize the application.

```mermaid
graph TB
MAIN["main.jsx"] --> APP["App.jsx"]
APP --> NAV["Navbar.jsx"]
APP --> FOOTER["Footer.jsx"]
APP --> PROTECTED["ProtectedRoute.jsx"]
PROTECTED --> DASHBOARD["Dashboard.jsx"]
APP --> LANDING["Landing.jsx"]
LANDING --> PRODUCT_CARD["ProductCard.jsx"]
APP --> LOGIN["Login.jsx"]
APP --> SIGNUP["Signup.jsx"]
LOGIN --> AUTH_CTX["AuthContext.jsx"]
SIGNUP --> AUTH_CTX
NAV --> AUTH_CTX
DASHBOARD --> AUTH_CTX
MAIN --> AUTH_CTX
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

## Performance Considerations
- Component-level:
  - Use lazy loading for heavy components if needed.
  - Optimize animations by limiting expensive transforms.
  - Debounce scroll listeners in Navbar for smoother performance.
- Routing and transitions:
  - Keep page transitions minimal to avoid layout thrashing.
  - Use AnimatePresence judiciously to prevent excessive re-renders.
- Styling:
  - Leverage CSS variables for theme switching to minimize reflows.
  - Use efficient grid and flex layouts for responsive designs.
- State management:
  - Keep AuthContext state minimal and avoid unnecessary re-renders.
  - Persist only essential data in local storage.

## Troubleshooting Guide
Common issues and resolutions:
- Authentication not persisting:
  - Verify local storage keys for auth token and user data.
  - Ensure AuthProvider wraps the application root.
- Protected route redirects incorrectly:
  - Check AuthContext loading state and user presence.
  - Confirm ProtectedRoute is wrapping the intended child component.
- Navbar theme not applying:
  - Ensure theme persistence logic runs on mount.
  - Verify data-theme attribute is set on documentElement.
- Form validation errors:
  - Confirm validation runs on change and blur.
  - Ensure error messages are cleared on input correction.
- Product grid animations:
  - Verify index prop is passed correctly to stagger animations.
  - Check viewport intersection observer for in-view triggers.

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)

## Conclusion
The EcoShop application demonstrates a well-structured React component architecture with clear separation of concerns. The App component orchestrates routing and layout, while shared UI components (Navbar, Footer, ProductCard) encapsulate reusable functionality. ProtectedRoute centralizes authentication logic, and AuthContext provides a clean API for authentication state. Pages implement focused functionality with consistent styling through modular CSS. This organization promotes reusability, modularity, and maintainability, enabling scalable development practices.