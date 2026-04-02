# Page Transition Effects

<cite>
**Referenced Files in This Document**
- [App.jsx](file://client/src/App.jsx)
- [main.jsx](file://client/src/main.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [pages.css](file://client/src/styles/pages.css)
- [components.css](file://client/src/styles/components.css)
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
10. [Appendices](#appendices)

## Introduction
This document explains the page-level transition animations and routing animations implemented in the client application. It focuses on:
- Entrance animations for the Landing and Dashboard pages, including fade-in effects, slide transitions, and staggered element reveals
- Integration with React Router for smooth navigation transitions
- Animation timing coordination across page loads, component mounts, and user interactions
- Examples of hero animations, content reveal patterns, and loading state animations
- Performance considerations during navigation, memory cleanup, and handling of animation interruptions
- Guidelines for consistent page transition patterns and cross-device responsiveness

## Project Structure
The application uses React Router for routing and Framer Motion for page transitions. The App component wraps the routing with AnimatePresence to orchestrate exit and entry animations. The main content area renders the current page component, which defines its own entrance animations via motion primitives.

```mermaid
graph TB
subgraph "Routing Layer"
Router["BrowserRouter"]
RoutesNode["Routes"]
AnimatePresenceNode["AnimatePresence(mode='wait')"]
end
subgraph "Pages"
Landing["Landing"]
Dashboard["Dashboard"]
Login["Login"]
Signup["Signup"]
end
subgraph "Layout"
Navbar["Navbar"]
Footer["Footer"]
end
Router --> RoutesNode --> AnimatePresenceNode
AnimatePresenceNode --> Landing
AnimatePresenceNode --> Dashboard
AnimatePresenceNode --> Login
AnimatePresenceNode --> Signup
Navbar --> AnimatePresenceNode
Footer --> AnimatePresenceNode
```

**Diagram sources**
- [App.jsx:27-51](file://client/src/App.jsx#L27-L51)
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)
- [Dashboard.jsx:123-299](file://client/src/pages/Dashboard.jsx#L123-L299)
- [Login.jsx:96-279](file://client/src/pages/Login.jsx#L96-L279)
- [Signup.jsx:139-414](file://client/src/pages/Signup.jsx#L139-L414)
- [Navbar.jsx:71-218](file://client/src/components/Navbar.jsx#L71-L218)
- [Footer.jsx:39-168](file://client/src/components/Footer.jsx#L39-L168)

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

## Core Components
- App: Sets up routing, wraps the main content with AnimatePresence, and integrates Navbar and Footer.
- Landing: Implements hero entrance animations, staggered feature reveals, and category/product sections with viewport-triggered animations.
- Dashboard: Provides sidebar and main content entrance animations with staggered stat cards and achievement reveals.
- ProtectedRoute: Renders a loading animation while authentication state resolves and guards protected routes.
- Navbar/Footer: Include motion-driven entrance and interaction animations.

Key animation libraries and patterns:
- Framer Motion: Page transitions via AnimatePresence and per-element motion components
- React Router: Route-based rendering that triggers motion lifecycle events
- CSS transitions and theme variables: Consistent easing and timing across components

**Section sources**
- [App.jsx:25-59](file://client/src/App.jsx#L25-L59)
- [Landing.jsx:16-344](file://client/src/pages/Landing.jsx#L16-L344)
- [Dashboard.jsx:21-304](file://client/src/pages/Dashboard.jsx#L21-L304)
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [Navbar.jsx:17-222](file://client/src/components/Navbar.jsx#L17-L222)
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)

## Architecture Overview
The routing and animation architecture centers on AnimatePresence coordinating page transitions. Each page composes its own entrance animations using motion variants and viewport triggers. ProtectedRoute ensures authentication state resolution before rendering protected content.

```mermaid
sequenceDiagram
participant Browser as "Browser"
participant Router as "React Router"
participant Presence as "AnimatePresence"
participant Page as "Page Component"
participant Motion as "Framer Motion"
Browser->>Router : User navigates to a route
Router->>Presence : Render matched route
Presence->>Page : Mount new page component
Page->>Motion : Trigger initial/entry animations
Motion-->>Page : Animation completion
Presence-->>Browser : Transition complete
```

**Diagram sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [Landing.jsx:126-222](file://client/src/pages/Landing.jsx#L126-L222)
- [Dashboard.jsx:128-171](file://client/src/pages/Dashboard.jsx#L128-L171)
- [ProtectedRoute.jsx:18-30](file://client/src/components/ProtectedRoute.jsx#L18-L30)

## Detailed Component Analysis

### Routing and Page Transitions
- AnimatePresence(mode="wait") ensures only one page is rendered at a time, preventing overlap during transitions.
- The Routes container renders the current page component, which independently controls its entrance animations.
- ProtectedRoute injects a loading animation while authentication resolves, ensuring smooth transitions into protected content.

```mermaid
flowchart TD
Start(["Route Change"]) --> PresenceMount["AnimatePresence mounts<br/>new page"]
PresenceMount --> PageMount["Page component mounts"]
PageMount --> InitAnim["Initial animation triggers"]
InitAnim --> Complete["Animation completes"]
Complete --> End(["Transition Done"])
```

**Diagram sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProtectedRoute.jsx:18-30](file://client/src/components/ProtectedRoute.jsx#L18-L30)

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)

### Landing Page Entrance Animations
- Hero section: Staggered entrance for badge, headline, paragraph, buttons, and stats using initial/animate with delays.
- Hero image: Scale and opacity entrance with a slight delay for visual emphasis.
- Features section: Staggered card animations using whileInView with viewport once to reveal on scroll.
- Categories section: Staggered card animations with scale transitions.
- Products section: Section header and call-to-action use whileInView; individual ProductCards are rendered by the page.
- CTA section: Section header uses whileInView for a clean reveal.

```mermaid
flowchart TD
HeroStart(["Hero Entry"]) --> Badge["Badge: opacity/y"]
Badge --> Headline["Headline: opacity/y"]
Headline --> Paragraph["Paragraph: opacity/y"]
Paragraph --> Buttons["Buttons: opacity/y"]
Buttons --> Stats["Stats: opacity"]
Stats --> Image["Image: opacity/scale"]
FeaturesStart(["Features Entry"]) --> Feature1["Feature 1: opacity/y"]
Feature1 --> Feature2["Feature 2: opacity/y"]
Feature2 --> Feature3["Feature 3: opacity/y"]
Feature3 --> Feature4["Feature 4: opacity/y"]
CategoriesStart(["Categories Entry"]) --> Cat1["Category 1: opacity/scale"]
Cat1 --> Cat2["Category 2: opacity/scale"]
Cat2 --> Cat3["Category 3: opacity/scale"]
Cat3 --> Cat4["Category 4: opacity/scale"]
```

**Diagram sources**
- [Landing.jsx:126-222](file://client/src/pages/Landing.jsx#L126-L222)
- [Landing.jsx:230-246](file://client/src/pages/Landing.jsx#L230-L246)
- [Landing.jsx:264-280](file://client/src/pages/Landing.jsx#L264-L280)

**Section sources**
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)

### Dashboard Page Entrance Animations
- Sidebar: Slide-in from the left with opacity transition.
- Main content: Fade-in with upward translation and a small delay for perceived hierarchy.
- Stats grid: Staggered reveal using per-card delays.
- Recent orders: Horizontal slide-in for each order card.
- Achievements: Staggered scale-in for achievement cards.
- Eco impact section: Gradient background and content alignment.

```mermaid
sequenceDiagram
participant Sidebar as "Sidebar"
participant Main as "Main Content"
participant Stats as "Stats Grid"
participant Orders as "Orders List"
participant Achievements as "Achievements"
Sidebar->>Sidebar : Initial x=-30 -> animate x=0
Main->>Main : Initial y=20 -> animate y=0 (delayed)
Stats->>Stats : Each card : initial opacity/y -> animate opacity/y (stagger)
Orders->>Orders : Each order : initial x=-20 -> animate x=0
Achievements->>Achievements : Each card : initial scale -> animate scale (stagger)
```

**Diagram sources**
- [Dashboard.jsx:128-171](file://client/src/pages/Dashboard.jsx#L128-L171)
- [Dashboard.jsx:192-210](file://client/src/pages/Dashboard.jsx#L192-L210)
- [Dashboard.jsx:221-245](file://client/src/pages/Dashboard.jsx#L221-L245)
- [Dashboard.jsx:252-272](file://client/src/pages/Dashboard.jsx#L252-L272)

**Section sources**
- [Dashboard.jsx:123-299](file://client/src/pages/Dashboard.jsx#L123-L299)

### Authentication Pages Entrances
- Login and Signup pages use horizontal slide and fade for brand/form sections, with staggered delays to create rhythm.
- These entrances complement the overall page transition system by aligning with the app’s motion language.

```mermaid
flowchart TD
LoginStart["Login Page"] --> BrandSlide["Brand Section: slide/fade"]
BrandSlide --> FormSlide["Form Section: slide/fade (delayed)"]
SignupStart["Signup Page"] --> BrandSlide2["Brand Section: slide/fade"]
BrandSlide2 --> FormSlide2["Form Section: slide/fade (delayed)"]
```

**Diagram sources**
- [Login.jsx:100-147](file://client/src/pages/Login.jsx#L100-L147)
- [Signup.jsx:143-189](file://client/src/pages/Signup.jsx#L143-L189)

**Section sources**
- [Login.jsx:96-279](file://client/src/pages/Login.jsx#L96-L279)
- [Signup.jsx:139-414](file://client/src/pages/Signup.jsx#L139-L414)

### ProtectedRoute Loading Animation
- While authentication is resolving, a centered loading screen with a spinner animates in and exits with AnimatePresence.
- This prevents jank during navigation to protected routes and maintains consistent motion patterns.

```mermaid
sequenceDiagram
participant Route as "ProtectedRoute"
participant Auth as "AuthContext"
participant Motion as "Framer Motion"
Route->>Auth : Check user/loading
alt loading
Route->>Motion : Render loading screen (initial/exit)
Motion-->>Route : Animation completes
else authenticated
Route-->>Route : Render children
end
```

**Diagram sources**
- [ProtectedRoute.jsx:18-30](file://client/src/components/ProtectedRoute.jsx#L18-L30)
- [AuthContext.jsx:12-20](file://client/src/context/AuthContext.jsx#L12-L20)

**Section sources**
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

### Navbar and Footer Motion
- Navbar: Slides down on mount and includes hover/tap interactions for buttons and links.
- Footer: Staggered section reveals using whileInView with viewport once, ensuring content appears smoothly as the user scrolls.

```mermaid
flowchart TD
NavbarMount["Navbar Mount"] --> NavSlide["Slide Down"]
NavSlide --> Interactions["Hover/Tap Interactions"]
FooterMount["Footer Mount"] --> BrandReveal["Brand: whileInView"]
BrandReveal --> LinksReveal["Links: whileInView (delayed)"]
LinksReveal --> SupportReveal["Support: whileInView (delayed)"]
SupportReveal --> NewsletterReveal["Newsletter: whileInView (delayed)"]
```

**Diagram sources**
- [Navbar.jsx:72-76](file://client/src/components/Navbar.jsx#L72-L76)
- [Footer.jsx:45-51](file://client/src/components/Footer.jsx#L45-L51)
- [Footer.jsx:79-85](file://client/src/components/Footer.jsx#L79-L85)
- [Footer.jsx:99-105](file://client/src/components/Footer.jsx#L99-L105)
- [Footer.jsx:119-125](file://client/src/components/Footer.jsx#L119-L125)

**Section sources**
- [Navbar.jsx:17-222](file://client/src/components/Navbar.jsx#L17-L222)
- [Footer.jsx:15-172](file://client/src/components/Footer.jsx#L15-L172)

## Dependency Analysis
- App depends on React Router for routing and Framer Motion for page transitions.
- Pages depend on motion primitives for entrance animations and viewport triggers for scroll-based reveals.
- ProtectedRoute depends on AuthContext for authentication state and loading flag.
- Styles define responsive layouts and theme variables that complement motion timing.

```mermaid
graph TB
App["App.jsx"] --> Router["react-router-dom"]
App --> Motion["framer-motion"]
App --> Landing["Landing.jsx"]
App --> Dashboard["Dashboard.jsx"]
App --> Login["Login.jsx"]
App --> Signup["Signup.jsx"]
App --> Protected["ProtectedRoute.jsx"]
Protected --> Auth["AuthContext.jsx"]
Landing --> Motion
Dashboard --> Motion
Login --> Motion
Signup --> Motion
Navbar["Navbar.jsx"] --> Motion
Footer["Footer.jsx"] --> Motion
```

**Diagram sources**
- [App.jsx:1-18](file://client/src/App.jsx#L1-L18)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [Footer.jsx:1-172](file://client/src/components/Footer.jsx#L1-L172)

**Section sources**
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [ProtectedRoute.jsx:1-42](file://client/src/components/ProtectedRoute.jsx#L1-L42)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Performance Considerations
- Prefer opacity and transform for GPU-accelerated animations; avoid layout-affecting properties where possible.
- Use viewport triggers (whileInView) for scroll-based reveals to limit unnecessary computations offscreen.
- Keep transition durations moderate (e.g., 0.5–0.8s) to balance perceived smoothness with responsiveness.
- Avoid excessive nested AnimatePresence; rely on single-page transitions orchestrated by the root AnimatePresence.
- Clean up event listeners and timers in components to prevent memory leaks during route changes.
- Use CSS custom properties for timing and easing to maintain consistency and enable easy tuning.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
Common issues and resolutions:
- Jittery transitions during navigation: Ensure AnimatePresence mode="wait" is used so only one page renders at a time.
- Elements animating unexpectedly on scroll: Verify viewport once is set appropriately and thresholds are tuned for device sizes.
- Protected route flicker: Confirm loading state is handled in ProtectedRoute and that AuthContext initializes quickly.
- Inconsistent timing: Centralize easing and duration via CSS variables and reuse them across motion components.

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProtectedRoute.jsx:18-30](file://client/src/components/ProtectedRoute.jsx#L18-L30)
- [index.css:328-360](file://client/src/styles/index.css#L328-L360)

## Conclusion
The application achieves smooth page transitions and engaging entrance animations through a combination of React Router and Framer Motion. Landing and Dashboard pages implement layered, staggered animations that guide attention and communicate hierarchy. ProtectedRoute ensures seamless transitions into authenticated areas, while Navbar and Footer contribute to a cohesive motion language. Following the guidelines herein will help maintain performance, consistency, and a delightful user experience across devices.

[No sources needed since this section summarizes without analyzing specific files]

## Appendices

### Animation Timing Reference
- Page transitions: coordinated by AnimatePresence at the root
- Hero and section entries: initial/animate with short delays for rhythm
- Staggered reveals: per-item delays (e.g., 0.1s increments)
- Scroll-based reveals: whileInView with viewport once
- Loading screens: initial/exit animations with simple opacity/scale

**Section sources**
- [Landing.jsx:126-222](file://client/src/pages/Landing.jsx#L126-L222)
- [Dashboard.jsx:128-171](file://client/src/pages/Dashboard.jsx#L128-L171)
- [ProtectedRoute.jsx:18-30](file://client/src/components/ProtectedRoute.jsx#L18-L30)