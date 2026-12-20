# Synopsis

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-783FF221B366FDC5`
> Repository: hackthebox/university-ctf-2025
> Original path: web/deadroute/README.md
> Source: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/web/deadroute/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `path_traversal`
**Platform:** University CTF 2025
**Difficulty:** 

## Description

DeadRoute 2nd December 2025 Prepared By: dimasmaulana Challenge Author(s): dimasmaulana Difficulty: Easy

## Concept

In src/routes.go, we see the following interesting routes: The /admin/login-token endpoint is protected by models.LocalHostOnly middleware, which checks if the request comes from 127.0.0.1 or ::1. The /admin/notes/read endpoint requires authentication (models.RequireAuth) and takes an id parameter.

## Objective

Reproduce the documented solution for Synopsis and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Go (Golang) Code Analysis
- Race Conditions
- Path Traversal
- Web Exploitation

## Tools

strings

## Phases

### analysis: Route Analysis

In src/routes.go, we see the following interesting routes: The /admin/login-token endpoint is protected by models.LocalHostOnly middleware, which checks if the request comes from 127.0.0.1 or ::1. The /admin/notes/read endpoint requires authentication (models.RequireAuth) and takes an id parameter.

```go
// Protected admin routes
r.Get("/admin/login-token", models.LocalHostOnly, http.HandlerFunc(adminController.LoginToken))

// Note operations with ID via query parameter
r.Get("/admin/notes/read", models.RequireAuth, http.HandlerFunc(noteController.ReadNote))
```

**Expected:** we see the following interesting routes: The /admin/login-token endpoint is protected by models.

### analysis: Vulnerability 1: Race Condition in Router

In src/models/router.go, the Router struct maintains a list of global middleware mws. When a route is registered (e.g., via Get), the handler is wrapped with the middleware. However, the implementation of how middleware is applied during request handling (or rather, how it seems to be constructed) has a flaw. Wait, looking closely at router.go: The mws := r.mws line inside the closure copies the slice header. r.mws is the slice of global middleware. When append(mws, ...) is called, if r.mws has

```go
type Router struct {
	mu     sync.RWMutex
	routes map[string]http.HandlerFunc
	mws    []Middleware
}
```

### analysis: Vulnerability 1: Race Condition in Router (command 2)

In src/models/router.go, the Router struct maintains a list of global middleware mws. When a route is registered (e.g., via Get), the handler is wrapped with the middleware. However, the implementation of how middleware is applied during request handling (or rather, how it seems to be constructed) has a flaw. Wait, looking closely at router.go: The mws := r.mws line inside the closure copies the slice header. r.mws is the slice of global middleware. When append(mws, ...) is called, if r.mws has

```go
func (r *Router) Get(pattern string, h ...Handler) {
    r.mu.Lock()
    routeKey := "GET:" + pattern
    r.routes[routeKey] = func(w http.ResponseWriter, req *http.Request) {
        // ...
        r.mu.RLock()
        mws := r.mws
        r.mu.RUnlock()
        for _, handler := range h {
            mws = append(mws, getMWFromHandler(handler))
        }
        // ...
    }
    r.mu.Unlock()
}
```

### analysis: Vulnerability 2: Path Traversal in Note Controller

In src/controllers/note_controller.go, the ReadNote function handles the id parameter: The sanitization strings.ReplaceAll(noteID, "../", "") is insufficient because it is not recursive. It only removes ../ once. An attacker can construct a payload like ....//. strings.ReplaceAll sees ../ in the middle of ....// (indices 2-4) and removes it, leaving ../. So, ....//....//flag.txt becomes ../../flag.txt. Since the app runs in /app and notes are in /app/notes, ../../flag.txt resolves to /flag.txt,

```go
func (c *NoteController) ReadNote(w http.ResponseWriter, r *http.Request) {
    // ...
    noteID := r.URL.Query().Get("id")
    // ...
    // Sanitize noteID to prevent directory traversal
    noteID = strings.ReplaceAll(noteID, "../", "")
    
    filePath := filepath.Join(c.notesDir, noteID)
    // ...
}
```

### flag_recovery: Getting the flag

The exploit strategy is: 1. Race: Launch two concurrent workers. One spams requests to / to trigger the slice append race. The other spams requests to /admin/login-token to try and catch a moment where the IP check is bypassed. 2. Token: Once /admin/login-token returns the token (a 64-char hex string), capture it. 3. Traversal: Use the token to authenticate and request /admin/notes/read?id=....//....//flag.txt. The provided htb/solve.go implements this: Running the solver: Output:

```go
// ...
func (api *API) runSlashSpam(...) {
    // Spams GET /
}

func (api *API) runLoginTokenSpam(...) {
    // Spams GET /admin/login-token
}

func (api *API) readFlag(token string) {
    get, err := api.client.Get(api.baseURL + "/admin/notes/read?id=....//....//flag.txt")
    // ...
}
// ...
```

**Expected:** returns the token (a 64-char hex string), capture it.

### flag_recovery: Getting the flag (command 2)

The exploit strategy is: 1. Race: Launch two concurrent workers. One spams requests to / to trigger the slice append race. The other spams requests to /admin/login-token to try and catch a moment where the IP check is bypassed. 2. Token: Once /admin/login-token returns the token (a 64-char hex string), capture it. 3. Traversal: Use the token to authenticate and request /admin/notes/read?id=....//....//flag.txt. The provided htb/solve.go implements this: Running the solver: Output:

```bash
go run htb/solve.go
```

**Expected:** returns the token (a 64-char hex string), capture it.

### flag_recovery: Getting the flag (command 3)

The exploit strategy is: 1. Race: Launch two concurrent workers. One spams requests to / to trigger the slice append race. The other spams requests to /admin/login-token to try and catch a moment where the IP check is bypassed. 2. Token: Once /admin/login-token returns the token (a 64-char hex string), capture it. 3. Traversal: Use the token to authenticate and request /admin/notes/read?id=....//....//flag.txt. The provided htb/solve.go implements this: Running the solver: Output:

Documented artifact:
Token found: 
<REDACTED_FLAG>

**Expected:** returns the token (a 64-char hex string), capture it.

## Source

- Repository: `hackthebox/university-ctf-2025`
- Path: `web/deadroute/README.md`
- Commit: `9b92e41b064dcb366cb530282f6cd6bcb5e95522`
- URL: https://github.com/hackthebox/university-ctf-2025/blob/9b92e41b064dcb366cb530282f6cd6bcb5e95522/web/deadroute/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
