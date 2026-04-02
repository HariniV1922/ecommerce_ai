# Getting Started

<cite>
**Referenced Files in This Document**
- [package.json](file://client/package.json)
- [vite.config.js](file://client/vite.config.js)
- [index.html](file://client/index.html)
- [main.jsx](file://client/src/main.jsx)
- [App.jsx](file://client/src/App.jsx)
- [Navbar.jsx](file://client/src/components/Navbar.jsx)
- [AuthContext.jsx](file://client/src/context/AuthContext.jsx)
- [Landing.jsx](file://client/src/pages/Landing.jsx)
- [package-lock.json](file://client/package-lock.json)
</cite>

## Table of Contents
1. [Introduction](#introduction)
2. [Project Structure](#project-structure)
3. [Prerequisites](#prerequisites)
4. [Installation](#installation)
5. [Development Scripts](#development-scripts)
6. [Vite Development Workflow](#vite-development-workflow)
7. [Browser Compatibility](#browser-compatibility)
8. [IDE Setup and Debugging](#ide-setup-and-debugging)
9. [Troubleshooting](#troubleshooting)
10. [Next Steps](#next-steps)

## Introduction
Welcome to EcoShop, a modern React-based frontend for an eCommerce platform. This guide helps you set up the development environment, run the app locally, and understand how the build and development tools work under the hood.

## Project Structure
The client application is organized as follows:
- Root HTML template defines the application entry point and title.
- The React application mounts into a DOM element defined in the HTML.
- Routing is configured via React Router, with animated page transitions powered by Framer Motion.
- Authentication state is centralized using a React Context provider.
- UI components and pages are modularized for maintainability.

```mermaid
graph TB
HTML["index.html<br/>Defines #root and script entry"] --> MAIN["src/main.jsx<br/>Mounts React app and wraps with AuthProvider"]
MAIN --> APP["src/App.jsx<br/>Sets up Router, routes, and layout"]
APP --> NAV["src/components/Navbar.jsx<br/>Navigation and theme toggle"]
APP --> LANDING["src/pages/Landing.jsx<br/>Hero, features, categories, products"]
APP --> AUTH["src/context/AuthContext.jsx<br/>Auth state provider"]
```

**Diagram sources**
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
- [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)

**Section sources**
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [App.jsx:1-62](file://client/src/App.jsx#L1-L62)

## Prerequisites
- Operating system: Windows, macOS, or Linux.
- Node.js: The project uses a modern runtime; ensure you have a recent LTS or current Node.js version installed. The lockfile indicates a minimum supported Node.js version compatible with the build toolchain.
- Package manager: npm or yarn. The scripts and configuration are designed for npm; yarn can be used if preferred.
- Git: Recommended for cloning the repository.

Notes:
- The project declares ECMAScript modules and uses Vite for development and build.
- No explicit Node.js version constraint is present in the repository; use a current Node.js version suitable for your OS.

**Section sources**
- [package.json:1-25](file://client/package.json#L1-L25)
- [package-lock.json:1-200](file://client/package-lock.json#L1-L200)

## Installation
Follow these steps to prepare your local environment:

1. Install dependencies
   - From the client directory, run the package manager install command to fetch all required packages.
   - This installs both runtime dependencies (React, routing, animations, icons) and development dependencies (Vite, React plugin, TypeScript types).

2. Verify installation
   - After installation completes, confirm that the node_modules folder exists and that the lockfile matches your environment.

3. Run the development server
   - Use the dev script to start the Vite development server with hot module replacement enabled.

4. Build for production
   - Use the build script to generate optimized static assets for deployment.

5. Preview the production build
   - Use the preview script to serve the production build locally for testing.

Important commands:
- Install dependencies: [npm install:6-10](file://client/package.json#L6-L10)
- Start dev server: [npm run dev:6-10](file://client/package.json#L6-L10)
- Build for production: [npm run build:6-10](file://client/package.json#L6-L10)
- Preview production build: [npm run preview:6-10](file://client/package.json#L6-L10)

**Section sources**
- [package.json:6-10](file://client/package.json#L6-L10)
- [package-lock.json:1-200](file://client/package-lock.json#L1-L200)

## Development Scripts
The project exposes the following scripts defined in the package manifest:

- dev
  - Starts the Vite development server with hot module replacement.
  - Entry point is the React application mounted in the HTML template.

- build
  - Produces an optimized static build for deployment.

- preview
  - Serves the built assets locally for verification before deployment.

Script locations:
- [package.json:6-10](file://client/package.json#L6-L10)
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

**Section sources**
- [package.json:6-10](file://client/package.json#L6-L10)
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

## Vite Development Workflow
How the development server works:
- Vite serves the HTML template and resolves ES modules on demand.
- Hot Module Replacement (HMR) updates React components in the browser without full reloads during development.
- The React plugin enables JSX transforms and fast refresh.

Key configuration:
- Plugin: React plugin is enabled in the Vite config.
- Entry: The HTML template imports the main application entry script.

```mermaid
sequenceDiagram
participant Dev as "Developer"
participant NPM as "npm scripts"
participant Vite as "Vite Dev Server"
participant Browser as "Browser"
Dev->>NPM : "npm run dev"
NPM->>Vite : "Start dev server"
Vite-->>Browser : "Serve index.html"
Browser-->>Vite : "Load /src/main.jsx"
Vite-->>Browser : "Serve React app with HMR"
Dev->>Browser : "Edit React component"
Vite-->>Browser : "Hot update via HMR"
```

**Diagram sources**
- [package.json:6-10](file://client/package.json#L6-L10)
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [index.html:1-14](file://client/index.html#L1-L14)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

## Browser Compatibility
- The project uses modern JavaScript features and ES modules.
- The Vite configuration relies on the React plugin and standard bundling.
- For production builds, Vite targets modern browsers by default; adjust the target in Vite config if you need to support older browsers.

Reference:
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

## IDE Setup and Debugging
Recommended setup for React development:
- Editor: VS Code with extensions for React, ESLint, Prettier, and Tailwind CSS IntelliSense (if applicable).
- Node.js debugging: Launch configurations for Chrome/Firefox to debug the Vite dev server and React app.
- ESLint/Prettier: Configure formatting and linting rules to match the project’s standards.
- React Developer Tools: Install the official browser extension for inspecting component tree and props.

Debugging tips:
- Use the browser’s developer tools to inspect React components and network requests.
- Enable “Pause on exceptions” and breakpoints in the Sources panel for interactive debugging.
- Leverage console logging and React DevTools to trace state and component lifecycle.

[No sources needed since this section provides general guidance]

## Troubleshooting
Common issues and resolutions:

- Port conflicts
  - Symptom: The dev server fails to start or reports a port already in use.
  - Resolution: Change the port in Vite configuration or kill the process using the conflicting port.
  - Reference: [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

- Dependency resolution errors
  - Symptom: Errors during install or runtime related to missing modules.
  - Resolution: Reinstall dependencies using the package manager, clear the cache, and retry.
  - References:
    - [package.json:1-25](file://client/package.json#L1-L25)
    - [package-lock.json:1-200](file://client/package-lock.json#L1-L200)

- Missing environment variables
  - Symptom: Runtime errors referencing undefined environment variables.
  - Resolution: Define required variables in a local environment configuration if used by the app.
  - Reference: [vite.config.js:1-8](file://client/vite.config.js#L1-L8)

- Hot module replacement not working
  - Symptom: Full page reloads instead of partial updates.
  - Resolution: Ensure the React plugin is enabled and your editor does not block file watching.
  - References:
    - [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
    - [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

- Authentication state not persisting
  - Symptom: Login state resets after refresh.
  - Resolution: Confirm local storage keys are set and accessible; verify the AuthContext provider wraps the app.
  - References:
    - [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)
    - [main.jsx:1-14](file://client/src/main.jsx#L1-L14)

**Section sources**
- [vite.config.js:1-8](file://client/vite.config.js#L1-L8)
- [package.json:1-25](file://client/package.json#L1-L25)
- [package-lock.json:1-200](file://client/package-lock.json#L1-L200)
- [main.jsx:1-14](file://client/src/main.jsx#L1-L14)
- [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

## Next Steps
- Explore the routing and layout:
  - Review the main application shell and route definitions.
  - Reference: [App.jsx:1-62](file://client/src/App.jsx#L1-L62)
- Customize the UI:
  - Modify styles and components under src/components and src/styles.
  - Reference: [Navbar.jsx:1-222](file://client/src/components/Navbar.jsx#L1-L222)
- Add pages:
  - Extend the routes and create new pages under src/pages.
  - Reference: [Landing.jsx:1-344](file://client/src/pages/Landing.jsx#L1-L344)
- Integrate backend:
  - Replace mock authentication and data with real API endpoints.
  - Reference: [AuthContext.jsx:1-94](file://client/src/context/AuthContext.jsx#L1-L94)

[No sources needed since this section provides general guidance]