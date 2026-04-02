# Page Components

<cite>
**Referenced Files in This Document**
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [App.jsx](file://client/src/App.jsx)
- [main.jsx](file://client/src/main.jsx)
- [pages.css](file://client/src/styles/pages.css)
- [index.html](file://client/index.html)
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
This document provides comprehensive documentation for the page-level components of the application. It covers the Landing page with hero sections, product showcases, and call-to-action elements; the Dashboard page structure including user analytics, order history, achievements system, and eco-impact tracking; and the Login and Signup pages with form validation, error handling, and user registration workflows. It also documents component props, state management, authentication context integration, page-specific styling, responsive design, user interaction patterns, page transitions, loading states, data fetching patterns, SEO considerations, meta tags, and page structure optimization.

## Project Structure
The client-side application is organized around pages, components, context providers, and styles. Routing is handled by React Router with page transitions managed by Framer Motion. Authentication state is centralized via a React Context provider.

```mermaid
graph TB
subgraph "Entry Point"
MAIN["main.jsx"]
APP["App.jsx"]
end
subgraph "Routing"
ROUTES["React Router Routes"]
LANDING["Landing.jsx"]
LOGIN["Login.jsx"]
SIGNUP["Signup.jsx"]
DASHBOARD["Dashboard.jsx"]
PROTECTED["ProtectedRoute.jsx"]
end
subgraph "Context"
AUTHCTX["AuthContext.jsx"]
end
subgraph "Components"
PRODUCT["ProductCard.jsx"]
end
subgraph "Styles"
PAGESCSS["pages.css"]
end
MAIN --> APP
APP --> ROUTES
ROUTES --> LANDING
ROUTES --> LOGIN
ROUTES --> SIGNUP
ROUTES --> PROTECTED
PROTECTED --> DASHBOARD
LOGIN --> AUTHCTX
SIGNUP --> AUTHCTX
DASHBOARD --> AUTHCTX
LANDING --> PRODUCT
APP --> PAGESCSS
```

**Diagram sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [pages.css:1-1285](file://client/src/styles/pages.css#L1-L1285)

**Section sources**
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [pages.css:1-1285](file://client/src/styles/pages.css#L1-L1285)

## Core Components
- Landing page: Hero section with animated text and CTA buttons, features grid, categories grid, product showcase with ProductCard, and a CTA section.
- Dashboard page: Sidebar with navigation and profile, welcome area, statistics cards, recent orders list, achievements grid, and eco-impact section.
- Login page: Two-column layout with brand content and form, validation, error messaging, social login options, and navigation to signup.
- Signup page: Similar two-column layout with form validation, password strength indicator, terms agreement, and social login options.
- AuthContext: Provides authentication state, login/signup/logout functions, and loading state; persists user data in localStorage.
- ProtectedRoute: Guards the Dashboard route and handles loading and redirect logic.
- ProductCard: Reusable product card with badge, wishlist toggle, quick view overlay, ratings, pricing, and add-to-cart action.

**Section sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)

## Architecture Overview
The application uses React Router for navigation and Framer Motion for page transitions. Authentication is centralized via a context provider that stores user data and tokens in localStorage. Protected routes ensure only authenticated users can access the Dashboard.

```mermaid
sequenceDiagram
participant Browser as "Browser"
participant App as "App.jsx"
participant Router as "React Router"
participant Protected as "ProtectedRoute.jsx"
participant Dashboard as "Dashboard.jsx"
participant Auth as "AuthContext.jsx"
Browser->>App : Load application
App->>Router : Render routes
Router->>Protected : Navigate to /dashboard
Protected->>Auth : Check user and loading state
alt loading
Protected-->>Browser : Show loading screen
else authenticated
Protected-->>Router : Allow navigation
Router-->>Dashboard : Render Dashboard
else not authenticated
Protected-->>Router : Redirect to /login
end
```

**Diagram sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Detailed Component Analysis

### Landing Page
The Landing page is structured into several distinct sections:
- Hero section with animated entrance, gradient background, floating badges, and dual CTA buttons.
- Features section showcasing four service highlights with icons.
- Categories section with hover effects and overlays.
- Featured products section displaying ProductCard instances.
- Call-to-action section with prominent CTA.

Key implementation patterns:
- Uses Framer Motion for staggered animations and viewport-triggered animations.
- Integrates ProductCard for product display.
- Responsive grid layouts adapt across breakpoints.

Props and state:
- No incoming props; uses local state for animations and layout.
- Product data is embedded locally for demonstration.

Styling and responsiveness:
- CSS Grid and Flexbox for layout.
- Media queries adjust hero, features, categories, and products grids.
- Glassmorphism and gradient effects for visual depth.

SEO considerations:
- Semantic headings and descriptive alt attributes for images.
- Meta title present in HTML head.

**Section sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [pages.css:1-428](file://client/src/styles/pages.css#L1-L428)
- [index.html:1-14](file://client/index.html#L1-L14)

### Dashboard Page
The Dashboard page presents a comprehensive overview for authenticated users:
- Sidebar with profile, navigation items, and logout button.
- Main content area with welcome message, statistics cards, recent orders list, achievements grid, and eco-impact section.

Key implementation patterns:
- Uses AuthContext to access user data and logout function.
- Local state manages active tab selection.
- Status color mapping for order statuses.
- Framer Motion for entrance animations.

Props and state:
- No incoming props; manages activeTab internally.
- Uses local arrays for stats, recent orders, and achievements.

Styling and responsiveness:
- Two-column layout on desktop, reflowing on smaller screens.
- Responsive grids for stats and achievements.
- Sticky sidebar positioning.

**Section sources**
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [pages.css:788-1285](file://client/src/styles/pages.css#L788-L1285)

### Login Page
The Login page implements a robust form with:
- Two-column layout with brand content and form.
- Real-time validation with field-level error messages.
- Password visibility toggle.
- Loading state during submission.
- Social login options.
- Navigation to signup.

Key implementation patterns:
- Controlled form inputs with useState.
- Validation on change and blur events.
- Error handling with user-friendly messages.
- Async login via AuthContext with navigation on success.

Props and state:
- No incoming props; manages form state and UI state.
- Touched state tracks validation triggers.

Styling and responsiveness:
- Two-column layout collapses to single column on tablets.
- Social login buttons with SVG icons.
- Responsive adjustments for mobile.

**Section sources**
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [pages.css:431-786](file://client/src/styles/pages.css#L431-L786)

### Signup Page
The Signup page mirrors the Login page with additional validations:
- Full name, email, password, confirm password, and terms agreement.
- Password strength indicator with dynamic color feedback.
- Real-time validation and success indicators.
- Loading state during submission.
- Social login options.
- Navigation to login.

Key implementation patterns:
- Controlled form inputs with useState.
- Comprehensive validation including password match and terms acceptance.
- Password strength calculation and visual indicator.
- Async signup via AuthContext with navigation on success.

Props and state:
- No incoming props; manages form state and UI state.
- Touched state tracks validation triggers.

Styling and responsiveness:
- Two-column layout with responsive adjustments.
- Terms checkbox with custom styled checkmark.
- Mobile-friendly form layout.

**Section sources**
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [pages.css:431-786](file://client/src/styles/pages.css#L431-L786)

### Authentication Context and Protected Routes
AuthContext centralizes authentication logic:
- Provides user state, login, signup, logout, and loading state.
- Persists user data and token in localStorage.
- Simulates API calls with timeouts.

ProtectedRoute enforces authentication:
- Checks user and loading state.
- Renders loading screen while checking.
- Redirects unauthenticated users to login.
- Renders children when authenticated.

Integration patterns:
- Pages consume AuthContext via custom hook useAuth.
- ProtectedRoute wraps the Dashboard route.

**Section sources**
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

### ProductCard Component
ProductCard is a reusable component used within the Landing page’s product showcase:
- Displays product image, category, title, rating, pricing, and badges.
- Implements wishlist toggle with animation.
- Adds quick view overlay on hover.
- Calculates discount percentage when original price is present.
- Uses viewport-triggered animations for staggered appearance.

Props:
- product: object containing image, title, price, originalPrice, rating, reviews, badge, category.
- index: number for staggered animation timing.

**Section sources**
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [Landing.jsx:299-301](file://client/src/pages/Landing.jsx#L299-L301)

## Dependency Analysis
The pages depend on shared components and context for consistent behavior and state management. The routing layer orchestrates page transitions and protection.

```mermaid
graph LR
LANDING["Landing.jsx"] --> PRODUCT["ProductCard.jsx"]
LOGIN["Login.jsx"] --> AUTHCTX["AuthContext.jsx"]
SIGNUP["Signup.jsx"] --> AUTHCTX
DASHBOARD["Dashboard.jsx"] --> AUTHCTX
PROTECTED["ProtectedRoute.jsx"] --> AUTHCTX
APP["App.jsx"] --> ROUTES["React Router"]
APP --> PROTECTED
APP --> LANDING
APP --> LOGIN
APP --> SIGNUP
APP --> DASHBOARD
```

**Diagram sources**
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- [ProductCard.jsx:1-139](file://client/src/components/ProductCard.jsx#L1-L139)
- [Login.jsx:1-284](file://client/src/pages/Login.jsx#L1-L284)
- [Signup.jsx:1-419](file://client/src/pages/Signup.jsx#L1-L419)
- [Dashboard.jsx:1-304](file://client/src/pages/Dashboard.jsx#L1-L304)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Performance Considerations
- Lazy loading images in ProductCard reduces initial load time.
- Staggered animations improve perceived performance by breaking rendering across frames.
- Local storage usage avoids unnecessary network requests for persisted user data.
- CSS Grid and Flexbox layouts minimize reflows and repaints.
- Conditional rendering of loading states prevents unnecessary computations.

## Troubleshooting Guide
Common issues and resolutions:
- Authentication redirects loop: Ensure AuthContext initializes user state from localStorage and sets loading appropriately.
- Form validation not triggering: Verify touched state updates on blur and that validation runs on submit.
- Password strength not updating: Confirm password change handlers update state and recalculate strength.
- Dashboard not rendering: Check ProtectedRoute logic for loading and user presence.
- Styling inconsistencies: Review media queries and ensure CSS variables are defined in the global stylesheet.

**Section sources**
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [Login.jsx:52-94](file://client/src/pages/Login.jsx#L52-L94)
- [Signup.jsx:58-137](file://client/src/pages/Signup.jsx#L58-L137)
- [AuthContext.jsx:11-20](file://client/src/context/AuthContext.jsx#L11-L20)

## Conclusion
The page-level components are designed with clear separation of concerns, consistent styling, and robust state management. The Landing page emphasizes engagement through animations and product showcases, the Dashboard consolidates user insights and actions, and the Login/Signup pages provide secure, validated user onboarding. The authentication context and protected routes ensure secure access patterns, while responsive CSS guarantees usability across devices.

## Appendices

### Page Transitions and Loading States
- Page transitions: Framer Motion AnimatePresence provides smooth route changes.
- Loading states: ProtectedRoute displays a loading spinner while checking authentication.
- Form loading: Login and Signup buttons disable and show loading state during async operations.

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProtectedRoute.jsx:17-30](file://client/src/components/ProtectedRoute.jsx#L17-L30)
- [Login.jsx:75-94](file://client/src/pages/Login.jsx#L75-L94)
- [Signup.jsx:112-137](file://client/src/pages/Signup.jsx#L112-L137)

### Data Fetching Patterns
- Authentication: AuthContext simulates API calls with timeouts and persists data in localStorage.
- Product data: Landing page uses embedded arrays for demonstration.
- Dashboard data: Uses local arrays for stats, orders, and achievements.

**Section sources**
- [AuthContext.jsx:23-68](file://client/src/context/AuthContext.jsx#L23-L68)
- [Landing.jsx:18-81](file://client/src/pages/Landing.jsx#L18-L81)
- [Dashboard.jsx:25-103](file://client/src/pages/Dashboard.jsx#L25-L103)

### SEO and Meta Tags
- Title tag present in HTML head for primary page identity.
- Alt attributes on images for accessibility and SEO.
- Semantic headings and structured content layout.

**Section sources**
- [index.html:7](file://client/index.html#L7)
- [Landing.jsx:208-211](file://client/src/pages/Landing.jsx#L208-L211)
- [Login.jsx:134-137](file://client/src/pages/Login.jsx#L134-L137)
- [Signup.jsx:177-180](file://client/src/pages/Signup.jsx#L177-L180)