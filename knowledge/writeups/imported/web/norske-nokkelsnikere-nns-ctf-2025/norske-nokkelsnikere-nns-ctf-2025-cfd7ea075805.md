# Getting Started

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-CEC05B64EE0F33A8`
> Repository: norske-nokkelsnikere/nns-ctf-2025
> Original path: challenges/web/linktea/src/web/README.md
> Source: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/web/linktea/src/web/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Nns CTF 2025
**Difficulty:** 

## Description

This project uses Vitest for testing. You can run the tests with:

## Concept

This project uses Vitest for testing. You can run the tests with:

## Objective

Reproduce the documented solution for Getting Started and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Testing
- Adding Links
- Adding Links (command 2)
- Using A Layout

## Tools

file

## Phases

### analysis: Testing

This project uses Vitest for testing. You can run the tests with:

```bash
bunx --bun run test
```

### analysis: Adding Links

To use SPA (Single Page Application) navigation you will need to import the Link component from @tanstack/react-router. Then anywhere in your JSX you can use it like so: This will create a link that will navigate to the /about route. More information on the Link component can be found in the Link documentation.

Documented artifact:
import { Link } from '@tanstack/react-router';

### analysis: Adding Links (command 2)

To use SPA (Single Page Application) navigation you will need to import the Link component from @tanstack/react-router. Then anywhere in your JSX you can use it like so: This will create a link that will navigate to the /about route. More information on the Link component can be found in the Link documentation.

Documented artifact:
About

### analysis: Using A Layout

In the File Based Routing setup the layout is located in src/routes/root.tsx. Anything you add to the root route will appear in all the routes. The route content will appear in the JSX where you use the component. Here is an example layout that includes a header: The component is not required so you can remove it if you don't want it in your layout. More information on layouts can be found in the Layouts documentation.

```tsx
import { Outlet, createRootRoute } from '@tanstack/react-router';
import { TanStackRouterDevtools } from '@tanstack/react-router-devtools';

import { Link } from '@tanstack/react-router';

export const Route = createRootRoute({
  component: () => (
    <>
      
        
          Home
          About
        
      
      
      
    
  ),
});
```

### analysis: Data Fetching

There are multiple ways to fetch data in your application. You can use TanStack Query to fetch data from a server. But you can also use the loader functionality built into TanStack Router to load the data for a route before it's rendered. For example: Loaders simplify your data fetching logic dramatically. Check out more information in the Loader documentation.

Documented artifact:
const peopleRoute = createRoute({
  getParentRoute: () => rootRoute,
  path: '/people',
  loader: async () => {
    const response = await fetch('https://swapi.dev/api/people');
    return response.json() as Promise;
  },
  component: () => {
    const data = peopleRoute.useLoaderData();
    return (
      
        {data.results.map((person) => (
          {person.name}
        ))}
      
    );
  },
});

### analysis: React-Query

React-Query is an excellent addition or alternative to route loading and integrating it into you application is a breeze. First add your dependencies: Next we'll need to create a query client and provider. We recommend putting those in main.tsx. You can also add TanStack Query Devtools to the root route (optional). Now you can use useQuery to fetch your data. You can find out everything you need to know on how to use React-Query in the React-Query documentation.

```bash
bun install @tanstack/react-query @tanstack/react-query-devtools
```

### analysis: React-Query (command 2)

React-Query is an excellent addition or alternative to route loading and integrating it into you application is a breeze. First add your dependencies: Next we'll need to create a query client and provider. We recommend putting those in main.tsx. You can also add TanStack Query Devtools to the root route (optional). Now you can use useQuery to fetch your data. You can find out everything you need to know on how to use React-Query in the React-Query documentation.

```tsx
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';

// ...

const queryClient = new QueryClient();

// ...

if (!rootElement.innerHTML) {
  const root = ReactDOM.createRoot(rootElement);

  root.render(
    
      
    
  );
}
```

### analysis: React-Query (command 3)

React-Query is an excellent addition or alternative to route loading and integrating it into you application is a breeze. First add your dependencies: Next we'll need to create a query client and provider. We recommend putting those in main.tsx. You can also add TanStack Query Devtools to the root route (optional). Now you can use useQuery to fetch your data. You can find out everything you need to know on how to use React-Query in the React-Query documentation.

```tsx
import { ReactQueryDevtools } from '@tanstack/react-query-devtools';

const rootRoute = createRootRoute({
  component: () => (
    <>
      
      
      
    
  ),
});
```

### analysis: State Management

Another common requirement for React applications is state management. There are many options for state management in React. TanStack Store provides a great starting point for your project. First you need to add TanStack Store as a dependency: Now let's create a simple counter in the src/App.tsx file as a demonstration. One of the many nice features of TanStack Store is the ability to derive state from other state. That derived state will update when the base state updates. Let's check this out

```bash
bun install @tanstack/store
```

### analysis: State Management (command 2)

Another common requirement for React applications is state management. There are many options for state management in React. TanStack Store provides a great starting point for your project. First you need to add TanStack Store as a dependency: Now let's create a simple counter in the src/App.tsx file as a demonstration. One of the many nice features of TanStack Store is the ability to derive state from other state. That derived state will update when the base state updates. Let's check this out

```tsx
import { useStore } from '@tanstack/react-store';
import { Store } from '@tanstack/store';
import './App.css';

const countStore = new Store(0);

function App() {
  const count = useStore(countStore);
  return (
    
       countStore.setState((n) => n + 1)}>Increment - {count}
    
  );
}

export default App;
```

### analysis: State Management (command 3)

Another common requirement for React applications is state management. There are many options for state management in React. TanStack Store provides a great starting point for your project. First you need to add TanStack Store as a dependency: Now let's create a simple counter in the src/App.tsx file as a demonstration. One of the many nice features of TanStack Store is the ability to derive state from other state. That derived state will update when the base state updates. Let's check this out

```tsx
import { useStore } from '@tanstack/react-store';
import { Store, Derived } from '@tanstack/store';
import './App.css';

const countStore = new Store(0);

const doubledStore = new Derived({
  fn: () => countStore.state * 2,
  deps: [countStore],
});
doubledStore.mount();

function App() {
  const count = useStore(countStore);
  const doubledCount = useStore(doubledStore);

  return (
    
       countStore.setState((n) => n + 1)}>Increment - {count}
      Doubled - {doubledCount}
    
  );
}

export default App;
```

## Source

- Repository: `norske-nokkelsnikere/nns-ctf-2025`
- Path: `challenges/web/linktea/src/web/README.md`
- Commit: `809215777309f17e658dcace45992410ed3f9883`
- URL: https://github.com/norske-nokkelsnikere/nns-ctf-2025/blob/809215777309f17e658dcace45992410ed3f9883/challenges/web/linktea/src/web/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
