# Security policy

## Reporting a vulnerability

Open a [private security advisory](https://github.com/brianpelow/platform-maturity-model/security/advisories/new) rather than a public issue. Expect a first response within seven days.

## Scope

Reads files on the local disk and, with `GITHUB_TOKEN`, public repository metadata. Use a read-only token. `OPENROUTER_API_KEY` is optional. When it is set, prompt text built from the inputs is sent to OpenRouter, a third party.

## Supported versions

Fixes go to the `main` branch. There are no maintained release branches.
