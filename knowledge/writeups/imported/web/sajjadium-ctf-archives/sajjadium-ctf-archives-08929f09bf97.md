# Smokescreen https://github.com/stripe/smokescreen/actions?query=workflow%3ATest+branch%3Amaster https://coveralls.io/github/stripe/smokescreen?branch=master

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-F1E571B9E8AAED5A`
> Repository: sajjadium/ctf-archives
> Original path: ctfs/BSidesTLV/2022/web/WildDevTools/challenge/smokescreen/smokescreen/README.md
> Source: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BSidesTLV/2022/web/WildDevTools/challenge/smokescreen/smokescreen/README.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: web_exploitation

**Category:** `web_exploitation`
**Subcategory:** `general`
**Platform:** Ctfs
**Difficulty:** 

## Description

Smokescreen uses [go modules][mod] to manage dependencies. The linked page contains documentation, but some useful commands are reproduced below: Adding a dependency: go build go test go mod tidy will automatically fetch the latest version of any new dependencies. Running go mod vendor will vendor the dependency. Updating a dependency: go get dep@v1.1.1 or go get dep@commit-hash will bring in specific versions of a dependency. The updated dependency should be vendored using go mod vendor. Smokescreen uses a custom fork of goproxy to allow us to support context passing and setting granular timeouts on proxy connections. Smokescreen is built and tested using the following Go releases. Generall

## Concept

Smokescreen uses [go modules][mod] to manage dependencies. The linked page contains documentation, but some useful commands are reproduced below: Adding a dependency: go build go test go mod tidy will automatically fetch the latest version of any new dependencies. Running go mod vendor will vendor the dependency. Updating a dependency: go get dep@v1.1.1 or go get dep@commit-hash will bring in specific versions of a dependency. The updated dependency should be vendored using go mod vendor. Smokescreen uses a custom fork of goproxy to allow us to support context passing and setting granular timeouts on proxy connections. Smokescreen is built and tested using the following Go releases. Generall

## Objective

Reproduce the documented solution for Smokescreen https://github.com/stripe/smokescreen/actions?query=workflow%3ATest+branch%3Amaster https://coveralls.io/github/stripe/smokescreen?branch=master and recover the flag.

## Prerequisites

- Smokescreen uses [go modules][mod] to manage dependencies. The linked page contains documentation, but some useful commands are reproduced below: Adding a dependency: go build go test go mod tidy will automatically fetch the latest version of any new dependencies. Running go mod vendor will vendor the dependency. Updating a dependency: go get dep@v1.1.1 or go get dep@commit-hash will bring in spec

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- CLI
- Importing

## Tools

strings, file

## Phases

### analysis: CLI

Here are the options you can give Smokescreen:

Documented artifact:
--help                                      Show this help text.
   --config-file FILE                          Load configuration from FILE.  Command line options override values in the file.
   --listen-ip IP                              Listen on interface with address IP.
                                                 This argument is ignored when running under Einhorn. (default: any)
   --listen-port PORT                          Listen on port PORT.
                                                 This argument is ignored when running under Einhorn. (default: 4750)
   --timeout DURATION                          Time out after DURATION when connecting. (default: 10s)
   --proxy-protocol                            Enable PROXY protocol support.
   --deny-range RANGE                          Add RANGE(in CIDR notation) to list of blocked IP ranges.  Repeatable.
   --allow-range RANGE                         Add RANGE (in CIDR notation) to list of allowed IP ranges.  Repeatable.
   --deny-address value                        Add IP[:PORT] to list of blocked IPs.  Repeatable.
   --allow-address value                       Add IP[:PORT] to list of allowed IPs.  Repeatable.
   --e

### analysis: Importing

In order to override how Smokescreen identifies its clients, you must: Create a new go project Import Smokescreen Create a Smokescreen configuration using cmd.NewConfiguration Replace smokescreen.Config.RoleFromRequest with your own func(request *http.Request) (string, error) Call smokescreen.StartWithConfig Build your new project and use the resulting executable through its CLI Here is a fictional example that would split a client certificate's OrganizationalUnit on commas and use the first par

```go
package main

import (...)

func main() {
	// Here is an opportunity to pass your logger
	conf, err := cmd.NewConfiguration(nil, nil)
	if err != nil {
		log.Fatal(err)
	}
	if conf == nil {
		os.Exit(1)
	}

	conf.RoleFromRequest = func(request *http.Request) (string, error) {
		fail := func(err error) (string, error) { return "", err }

		subject := request.TLS.PeerCertificates[0].Subject
		if len(subject.OrganizationalUnit) == 0 {
			fail(fmt.Errorf("warn: Provided cert has no 'OrganizationalUnit'. Can't extract service role."))
		}
		return strings.SplitN(subject.OrganizationalUnit[0], ".", 2)[0], nil
	}

	smokescreen.StartWithConfig(conf, nil)
}
```

## Source

- Repository: `sajjadium/ctf-archives`
- Path: `ctfs/BSidesTLV/2022/web/WildDevTools/challenge/smokescreen/smokescreen/README.md`
- Commit: `39d1e8aae2d41a7424265874ec97f6c64f8f20f1`
- URL: https://github.com/sajjadium/ctf-archives/blob/39d1e8aae2d41a7424265874ec97f6c64f8f20f1/ctfs/BSidesTLV/2022/web/WildDevTools/challenge/smokescreen/smokescreen/README.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
