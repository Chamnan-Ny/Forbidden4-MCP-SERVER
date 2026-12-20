#!/bin/sh
set -eu
cd "$(dirname "$0")/../.."

# Usage:
#   docker/solver/build.sh                 # build compact base image (:latest)
#   docker/solver/build.sh audio           # build optional :audio profile
#   docker/solver/build.sh blockchain mobile audio forensics sage full
#   docker/solver/build.sh all             # base + all optional profiles
#
# Build products:
#   ctf-hunter-solver:latest     compact default solver
#   ctf-hunter-solver:<profile>  optional heavy toolchains
# Required Linux-only profiles can be selected at run time with
# run_solver(profile=...) / SandboxRunner image overrides.

if [ "$#" -eq 0 ]; then
    set -- base
fi

targets=""
for arg in "$@"; do
    case "$arg" in
        all)
            targets="$targets base blockchain mobile audio forensics sage full"
            ;;
        base|blockchain|mobile|audio|forensics|sage|full)
            targets="$targets $arg"
            ;;
        *)
            echo "unknown solver profile: $arg" >&2
            echo "profiles: base blockchain mobile audio forensics sage full all" >&2
            exit 2
            ;;
    esac
done

for profile in $targets; do
    if [ "$profile" = "base" ]; then
        docker build --target solver -t ctf-hunter-solver:latest docker/solver
    else
        docker build --target "solver-$profile" -t "ctf-hunter-solver:$profile" docker/solver
    fi
done
