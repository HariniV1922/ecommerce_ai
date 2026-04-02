# Framer Motion Integration

<cite>
**Referenced Files in This Document**
- [App.jsx](file://client/src/App.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [ProductCard.jsx](file://client/src/components/ProductCard.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [Footer.jsx](file://client/src/components/Footer.jsx)
- [ProtectedRoute.jsx](file://client/src/components/ProtectedRoute.jsx)
- [Dashboard.jsx](file://client/src/pages/Dashboard.jsx)
- [Login.jsx](file://client/src/pages/Login.jsx)
- [Signup.jsx](file://client/src/pages/Signup.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [components.css](file://client/src/styles/components.css)
- [pages.css](file://client/src/styles/pages.css)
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
This document explains how Framer Motion is integrated across the EcoShop application to create smooth, accessible, and performant animations. It covers motion primitives, animation configuration, gesture-based interactions, and performance optimization patterns used throughout the codebase.

## Project Structure
The application uses React Router for navigation and Framer Motion for page transitions and component animations. The main app wraps routes with AnimatePresence to coordinate page transitions. Individual components leverage motion.div, motion.button, motion.nav, and AnimatePresence to deliver micro-interactions and entrance/exit animations.

```mermaid
graph TB
subgraph "Routing Layer"
Router["React Router"]
Routes["Routes"]
AnimatePresence["AnimatePresence"]
end
subgraph "Layout"
Navbar["Navbar"]
Footer["Footer"]
end
subgraph "Pages"
Landing["Landing"]
Login["Login"]
Signup["Signup"]
Dashboard["Dashboard"]
end
subgraph "Components"
ProductCard["ProductCard"]
ProtectedRoute["ProtectedRoute"]
end
Router --> Routes
Routes --> AnimatePresence
AnimatePresence --> Landing
AnimatePresence --> Login
AnimatePresence --> Signup
AnimatePresence --> Dashboard
Navbar --> Routes
Footer --> Routes
Landing --> ProductCard
Dashboard --> ProtectedRoute
```

**Diagram sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [Navbar.jsx:71-218](file://client/src/components/Navbar.jsx#L71-L218)
- [Footer.jsx:39-168](file://client/src/components/Footer.jsx#L39-L168)
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)
- [Login.jsx:96-284](file://client/src/pages/Login.jsx#L96-L284)
- [Signup.jsx:139-419](file://client/src/pages/Signup.jsx#L139-L419)
- [Dashboard.jsx:123-304](file://client/src/pages/Dashboard.jsx#L123-L304)
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)

**Section sources**
- [App.jsx:25-59](file://client/src/App.jsx#L25-L59)
- [package.json:11-16](file://client/package.json#L11-L16)

## Core Components
- App: Wraps routes with AnimatePresence and coordinates page transitions.
- Navbar: Uses motion.nav for entrance, motion.button and motion.div for interactive elements, and AnimatePresence for mobile menu.
- ProductCard: Implements whileInView for scroll-triggered animations and gesture handlers for hover/tap.
- Landing: Demonstrates hero animations, staggered feature cards, and scroll-triggered sections.
- Footer: Uses whileInView for animated sections and gesture handlers for social links.
- ProtectedRoute: Renders a loading screen with AnimatePresence and exit transitions.
- Dashboard: Animates sidebar and main content with initial/animate/transition and staggered stats.
- Login/Signup: Apply entrance animations and error feedback with motion.div.

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [Navbar.jsx:71-218](file://client/src/components/Navbar.jsx#L71-L218)
- [ProductCard.jsx:24-135](file://client/src/components/ProductCard.jsx#L24-L135)
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)
- [Footer.jsx:39-168](file://client/src/components/Footer.jsx#L39-L168)
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [Dashboard.jsx:123-304](file://client/src/pages/Dashboard.jsx#L123-L304)
- [Login.jsx:96-284](file://client/src/pages/Login.jsx#L96-L284)
- [Signup.jsx:139-419](file://client/src/pages/Signup.jsx#L139-L419)

## Architecture Overview
Framer Motion is used consistently across the app:
- Page transitions: AnimatePresence wraps Routes in App.
- Component entrances/exits: motion.div, motion.button, motion.nav, and AnimatePresence are used throughout.
- Gesture-driven interactions: whileHover, whileTap, whileInView, and whileFocus patterns are applied to interactive elements.
- Animation orchestration: delays, easing, and durations are configured per component.

```mermaid
sequenceDiagram
participant User as "User"
participant Router as "React Router"
participant App as "App"
participant Presence as "AnimatePresence"
participant Page as "Page Component"
User->>Router : Navigate to route
Router->>App : Render App
App->>Presence : Wrap Routes
Presence->>Page : Mount/Unmount with transitions
Page-->>Presence : Animation complete
Presence-->>Router : Transition finished
```

**Diagram sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)

## Detailed Component Analysis

### App: Page Transitions with AnimatePresence
- Purpose: Coordinate page transitions using AnimatePresence around Routes.
- Implementation highlights:
  - AnimatePresence with mode="wait" ensures sequential exit/enter animations.
  - Routes define public and protected pages.
- Animation properties:
  - initial, animate, exit handled by individual page components.
  - transition configured per page component.

```mermaid
flowchart TD
Start(["Route Change"]) --> PresenceEnter["AnimatePresence mounts"]
PresenceEnter --> UnmountPrev["Unmount previous page"]
UnmountPrev --> MountNext["Mount next page"]
MountNext --> AnimateNext["Apply page's initial/animate/exit"]
AnimateNext --> Done(["Transition Complete"])
```

**Diagram sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)

### Navbar: Motion Primitives and Gesture Interactions
- motion.nav: Entrance animation with initial and animate, transition easing.
- Interactive elements:
  - motion.button for theme toggle, mobile menu, logout.
  - motion.div for logo and hover effects.
  - AnimatePresence for mobile menu with opacity and height transitions.
- Gesture handlers:
  - whileHover, whileTap applied to buttons and interactive areas.
- Scroll-aware behavior:
  - Dynamic class changes based on scroll state.

```mermaid
classDiagram
class Navbar {
+useState isScrolled
+useState isMobileMenuOpen
+useState isDarkMode
+useEffect handleScroll()
+useEffect toggleDarkMode()
+handleLogout()
+render()
}
class MotionElements {
+"motion.nav" initial animate transition
+"motion.button" whileHover whileTap
+"motion.div" whileHover
+"AnimatePresence" mobile menu
}
Navbar --> MotionElements : "uses"
```

**Diagram sources**
- [Navbar.jsx:17-222](file://client/src/components/Navbar.jsx#L17-L222)

**Section sources**
- [Navbar.jsx:71-218](file://client/src/components/Navbar.jsx#L71-L218)

### ProductCard: Scroll-Triggered and Gesture-Based Animations
- Scroll-triggered entrance:
  - whileInView with viewport once and staggered delays.
  - Easing configured via transition ease array.
- Interactive elements:
  - whileHover, whileTap for buttons and overlays.
  - Quick view overlay toggled by hover state with opacity animation.
- Badge animation:
  - Scale transition with delay for emphasis.

```mermaid
flowchart TD
ViewportEnter["Element enters viewport"] --> StaggerDelay["Apply staggered delay"]
StaggerDelay --> AnimateOpacity["Animate opacity"]
AnimateOpacity --> AnimateY["Animate Y position"]
Hover["Mouse enter"] --> ShowOverlay["Show quick view overlay"]
ShowOverlay --> HoverExit["Mouse leave"]
HoverExit --> HideOverlay["Hide overlay"]
```

**Diagram sources**
- [ProductCard.jsx:24-135](file://client/src/components/ProductCard.jsx#L24-L135)

**Section sources**
- [ProductCard.jsx:24-135](file://client/src/components/ProductCard.jsx#L24-L135)

### Landing: Hero, Features, Categories, and Product Grid
- Hero section:
  - Staggered entrance for badges, headings, paragraphs, buttons, and stats.
  - Scale and opacity transitions for hero image.
- Features and categories:
  - whileInView with viewport once and per-item delays.
- Product grid:
  - ProductCard components inherit scroll-triggered animations.

```mermaid
sequenceDiagram
participant User as "User"
participant Viewport as "Viewport Observer"
participant Hero as "Hero Elements"
participant Features as "Features Grid"
participant Categories as "Categories Grid"
User->>Viewport : Scroll down
Viewport->>Hero : whileInView triggers
Hero-->>User : Animated entrance
Viewport->>Features : whileInView triggers
Features-->>User : Animated entrance
Viewport->>Categories : whileInView triggers
Categories-->>User : Animated entrance
```

**Diagram sources**
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)

**Section sources**
- [Landing.jsx:115-340](file://client/src/pages/Landing.jsx#L115-L340)

### Footer: Scroll-Triggered Sections and Social Interactions
- Scroll-triggered sections:
  - whileInView with viewport once and staggered delays.
- Social links:
  - whileHover and whileTap for interactive feedback.

```mermaid
flowchart TD
ScrollDown["User scrolls"] --> Observe["Observe footer sections"]
Observe --> Trigger["whileInView triggers"]
Trigger --> Animate["Animate sections"]
Animate --> Hover["Hover social links"]
Hover --> Scale["Scale and Y transforms"]
```

**Diagram sources**
- [Footer.jsx:39-168](file://client/src/components/Footer.jsx#L39-L168)

**Section sources**
- [Footer.jsx:39-168](file://client/src/components/Footer.jsx#L39-L168)

### ProtectedRoute: Conditional Loading and Exit Transitions
- Loading state:
  - While loading, renders a motion.div with initial/animate/exit.
- Authentication guard:
  - Redirects unauthenticated users to login.
- Integration:
  - Works with App’s AnimatePresence for seamless page transitions.

```mermaid
sequenceDiagram
participant User as "User"
participant Auth as "AuthContext"
participant PR as "ProtectedRoute"
participant Router as "React Router"
User->>PR : Access protected route
PR->>Auth : Check user/loading
alt loading
PR->>PR : Render loading motion.div
else authenticated
PR-->>Router : Render children
else not authenticated
PR-->>Router : Navigate to /login
end
```

**Diagram sources**
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [AuthContext.jsx:77-82](file://client/src/context/AuthContext.jsx#L77-L82)

**Section sources**
- [ProtectedRoute.jsx:14-39](file://client/src/components/ProtectedRoute.jsx#L14-L39)
- [AuthContext.jsx:77-82](file://client/src/context/AuthContext.jsx#L77-L82)

### Dashboard: Sidebar and Main Content Orchestration
- Sidebar:
  - Initial/animate with transition for slide-in.
- Main content:
  - Staggered entrance for stats and achievement cards.
- Integration:
  - Works with ProtectedRoute and App’s routing.

```mermaid
flowchart TD
Enter["Route enters"] --> Sidebar["Sidebar animate x"]
Sidebar --> Main["Main content animate y"]
Main --> Stats["Staggered stats cards"]
Stats --> Achievements["Achievement cards scale"]
```

**Diagram sources**
- [Dashboard.jsx:123-304](file://client/src/pages/Dashboard.jsx#L123-L304)

**Section sources**
- [Dashboard.jsx:123-304](file://client/src/pages/Dashboard.jsx#L123-L304)

### Login and Signup: Entrance, Feedback, and Form Interactions
- Entrance animations:
  - Staggered slides for brand and form sections.
- Error feedback:
  - motion.div animates error messages with y translation.
- Form interactions:
  - whileHover and whileTap on buttons.
  - Password strength visualization.

```mermaid
flowchart TD
Load["Page load"] --> BrandSlide["Brand section slide"]
BrandSlide --> FormSlide["Form section slide"]
FormSlide --> Validate["Form validation"]
Validate --> |Error| ShowError["Animate error message"]
Validate --> |Success| Submit["Submit form"]
```

**Diagram sources**
- [Login.jsx:96-284](file://client/src/pages/Login.jsx#L96-L284)
- [Signup.jsx:139-419](file://client/src/pages/Signup.jsx#L139-L419)

**Section sources**
- [Login.jsx:96-284](file://client/src/pages/Login.jsx#L96-L284)
- [Signup.jsx:139-419](file://client/src/pages/Signup.jsx#L139-L419)

## Dependency Analysis
- Framer Motion is a runtime dependency.
- Components import motion primitives and AnimatePresence from framer-motion.
- No circular dependencies detected among components.

```mermaid
graph LR
FramerMotion["framer-motion"] --> App["App.jsx"]
FramerMotion --> Navbar["Navbar.jsx"]
FramerMotion --> ProductCard["ProductCard.jsx"]
FramerMotion --> Landing["Landing.jsx"]
FramerMotion --> Footer["Footer.jsx"]
FramerMotion --> ProtectedRoute["ProtectedRoute.jsx"]
FramerMotion --> Dashboard["Dashboard.jsx"]
FramerMotion --> Login["Login.jsx"]
FramerMotion --> Signup["Signup.jsx"]
```

**Diagram sources**
- [package.json:15](file://client/package.json#L15)
- [App.jsx:2](file://client/src/App.jsx#L2)
- [Navbar.jsx:4](file://client/src/components/Navbar.jsx#L4)
- [ProductCard.jsx:2](file://client/src/components/ProductCard.jsx#L2)
- [Landing.jsx:3](file://client/src/pages/Landing.jsx#L3)
- [Footer.jsx:2](file://client/src/components/Footer.jsx#L2)
- [ProtectedRoute.jsx:3](file://client/src/components/ProtectedRoute.jsx#L3)
- [Dashboard.jsx:3](file://client/src/pages/Dashboard.jsx#L3)
- [Login.jsx:3](file://client/src/pages/Login.jsx#L3)
- [Signup.jsx:3](file://client/src/pages/Signup.jsx#L3)

**Section sources**
- [package.json:11-16](file://client/package.json#L11-L16)

## Performance Considerations
- Reduced motion preferences:
  - Use viewport once to avoid repeated animations during scroll.
  - Prefer transform and opacity for GPU-accelerated animations.
- Hardware acceleration:
  - Framer Motion automatically prefers transform and opacity where possible.
  - Combine with CSS transitions for consistent performance.
- Animation batching:
  - Group animations with staggered delays to avoid layout thrashing.
  - Use viewport-based triggers to limit unnecessary computations.
- Best practices observed:
  - Initial/Animate/Exit patterns keep animations predictable.
  - Gesture handlers (whileHover, whileTap) are lightweight and efficient.
  - AnimatePresence with mode="wait" prevents overlapping animations.

[No sources needed since this section provides general guidance]

## Troubleshooting Guide
- Page transitions not animating:
  - Ensure AnimatePresence wraps Routes and that each page defines initial/animate/exit.
- Scroll-triggered animations not firing:
  - Verify whileInView is used with viewport once and appropriate thresholds.
- Gesture handlers not responding:
  - Confirm motion components are used for interactive elements and not plain DOM nodes.
- Performance issues:
  - Reduce animation complexity on low-end devices.
  - Avoid excessive re-renders by keeping animation logic minimal.

**Section sources**
- [App.jsx:34-51](file://client/src/App.jsx#L34-L51)
- [ProductCard.jsx:24-135](file://client/src/components/ProductCard.jsx#L24-L135)
- [Navbar.jsx:71-218](file://client/src/components/Navbar.jsx#L71-L218)

## Conclusion
EcoShop demonstrates a cohesive Framer Motion integration strategy:
- Consistent use of motion primitives across components.
- Thoughtful configuration of initial, animate, exit, and transition properties.
- Effective gesture-based interactions with whileHover, whileTap, whileInView, and whileFocus.
- Practical performance optimizations aligned with modern best practices.