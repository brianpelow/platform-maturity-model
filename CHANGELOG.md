# Changelog

## [Unreleased]

## 2026-12-30

### Fixed
- A level could be reached without the levels below it.
- Removed a "40%/60%" improvement claim that had no source.

### Added
- First architecture decision record: levels are cumulative.
- Security policy.

### Security
- GitHub Actions are pinned to commit hashes, and workflows run with read-only tokens unless a job needs more.
- The dependency lock file is committed, checked in CI and refreshed.

## [0.2.0] - 2026-12-13

### Added
- Agentic-readiness criteria. Security: per-agent identity with short-lived credentials (level 3), least agency through task-scoped tool grants (level 4), separately gated consequential actions (level 5). Governance: named agent owners (level 2), traced agent runs with the resolved model recorded (level 3), authority verified rather than asserted (level 4), controls tested against unverified-authority failures (level 5).
- Level 4 characteristic: every agent acts under its own scoped identity.

## [0.1.0] - 2026-04-12

### Added
- 5-level platform engineering maturity model
- Automated evidence collection from repos and GitHub API
- Capability assessors across 6 domains
- AI-powered maturity narrative generator
- Roadmap generator with level-up recommendations
- CLI with assess, report, and roadmap commands
- Nightly self-assessment agent workflow