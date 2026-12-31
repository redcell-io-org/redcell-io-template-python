# redcell-io-template-python

A GitHub template repository for a Python HTTP service on the redcell-io
delivery platform. It is a complete, working service on its own: a tiny
app, tests, a pinned Dockerfile, and the CI workflow that builds, signs
and promotes it. Creating a new service repository from this template
needs no manual edits to any file.

## Creating a service from this template

**Preferred:** run `redcell onboard <service>` from the platform's
control repository's CLI (`cli/`). It creates the repository from this
template, turns on the repository's security settings, and reports what
still needs a human step.

**Manual path:** on this repository's page, click **Use this template**,
and name the new repository `redcell-io-<service>` (for example
`redcell-io-orders`). No other naming is required.

## The derived-name rule

Nothing in this template names the service. At run time, the shared
workflows derive:
- the container image name, from the repository itself: `ghcr.io/<owner>/<repo>`
- the service name, from the repository name with the `redcell-io-`
  prefix removed (for example `redcell-io-orders` becomes `orders`)

This is why there is no placeholder anywhere in this template, and why
nothing needs filling in after creating a repository from it.

## The contract this service meets

- Listens on port `8080`.
- Runs as a non-root user in its container.
- Serves `GET /healthz`, returning `{"status": "ok"}`.
- Serves `GET /version`, returning the value of the `APP_VERSION`
  environment variable (or `"dev"` if it isn't set).

## What happens after creation

Every push to `main` runs tests, then builds and signs a container
image, then opens a pull request in the platform's gitops repository.

**The very first build may fail once.** The pipeline needs a
`GITOPS_TOKEN` secret to open that pull request, and a new repository
doesn't have it yet. Once the token is available to the repository, the
next push succeeds and opens the onboarding pull request automatically
— no manual gitops edit is needed.

This repository's own CI only runs its tests; the build and promote
jobs are switched off here so the template itself never builds or
publishes an image.
