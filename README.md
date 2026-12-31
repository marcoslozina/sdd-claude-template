# sdd-claude-template

> **A GitHub template for Spec-Driven Development with Claude Code:** the assistant asks before it codes, offers architecture options with tradeoffs, records every decision, and never moves to the next phase without your OK.

[![CI](https://github.com/marcoslozina/sdd-claude-template/actions/workflows/ci.yml/badge.svg)](https://github.com/marcoslozina/sdd-claude-template/actions/workflows/ci.yml)
[![Format Check](https://github.com/marcoslozina/sdd-claude-template/actions/workflows/format-check.yml/badge.svg)](https://github.com/marcoslozina/sdd-claude-template/actions/workflows/format-check.yml)
[![Template](https://img.shields.io/badge/GitHub-template-2ea44f?logo=github)](https://github.com/marcoslozina/sdd-claude-template/generate)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

![Claude Code](https://img.shields.io/badge/Claude%20Code-D97757?logo=anthropic&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-3178C6?logo=typescript&logoColor=white)
![Java](https://img.shields.io/badge/Java-ED8B00?logo=openjdk&logoColor=white)
![Go](https://img.shields.io/badge/Go-00ADD8?logo=go&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)
![pre-commit](https://img.shields.io/badge/pre--commit-FAB040?logo=pre-commit&logoColor=white)

### At a glance

| | |
|---|---|
| **Workflow** | Explore → propose → spec + design → tasks → apply → verify, each phase confirmed by you |
| **Skills** | 30 skills in `.claude/skills/`: 4 languages, architecture, UX, quality, security, AI, infrastructure |
| **Agents** | Spec and design run in parallel; independent tasks are applied in parallel; context persists in Engram |
| **CI gates** | Lint, unit, integration, security scan, build, format and link checks, for whichever language the repo uses |
| **AI workflows** | Optional Claude-powered PR review, PR descriptions, issue triage, ADR check and changelog |
| **Guardrails** | `git push`, `reset --hard`, `git clean` and `rm -rf` are denied in `.claude/settings.json` |

> The assistant instructions (`CLAUDE.md`, `AGENTS.md`, commands) are written in Spanish.

---

## Quick start

```bash
# 1. Create a project from the template
gh repo create my-project --template marcoslozina/sdd-claude-template --clone

# 2. Open it with Claude Code
cd my-project
claude

# 3. Start a guided session
/start-session
```

The assistant asks for the language, the kind of system and the constraints before it starts.

---

## Development flow

```
Problem
   │
   ▼
Explore      →  understand before committing
   │
   ▼
Propose      →  2-3 options with tradeoffs  →  you choose
   │
   ▼
Spec+Design  →  what it does + how          →  in parallel
   │
   ▼
Tasks        →  ordered, implementable list
   │
   ▼
Apply        →  task by task, decisions confirmed
   │
   ▼
Verify       →  against the original spec
```

---

## Skills

| Area | Skills |
|---|---|
| Languages | `lang-python` (3.12+, uv, mypy), `lang-java` (21+, Gradle, Spring Boot), `lang-typescript` (strict, React, Zod, Vitest), `lang-go` (1.22+, Chi, testcontainers) |
| Product engineering | `role-requirements` (Example Mapping, Given/When/Then, DoR/DoD), `role-ddd` (Event Storming, aggregates, bounded contexts) |
| Architecture and design | `role-architect`, `role-backend`, `role-frontend`, `role-code-review`, `role-solid`, `role-app-performance`, `role-concurrency` |
| UX/UI and responsible design | `role-ux`, `role-ui`, `role-accessibility` (WCAG 2.2 AA), `role-responsible-design` |
| Quality and operations | `role-testing`, `role-performance` (k6, Locust), `role-observability` (OpenTelemetry), `role-cicd`, `role-environments` |
| Security and privacy | `role-security` (OWASP Top 10, JWT, semgrep rules), `role-privacy` (PII, secrets, retention) |
| AI and ML | `role-rag` (chunking, embeddings, re-ranking; based on Anthropic's docs), `role-ml` (pipelines, serving, drift) |
| Infrastructure | `infra-aws` (CDK, least-privilege IAM), `infra-docker` (multi-stage builds, Compose) |
| Sessions and agents | `role-orchestrator` (parallel delegation, Engram context), `live-coding` (guided pair-programming sessions) |

To add one, create `.claude/skills/<name>/SKILL.md` and list it in `CLAUDE.md` and `AGENTS.md`.

---

## Agent architecture

```
Orchestrator  (minimal context, only coordinates)
      │
      ├── sdd-explore          →  sync
      ├── sdd-propose          →  sync
      │
      ├── sdd-spec  ───────────┐
      │                        ├──  PARALLEL
      ├── sdd-design ──────────┘
      │
      ├── sdd-tasks            →  sync
      │
      ├── apply task-A ────────┐
      ├── apply task-B ────────┼──  PARALLEL  (independent tasks)
      └── apply task-C ────────┘
```

| Mechanism | What it saves |
|---|---|
| Isolated sub-agents | Each one loads only the skill and context it needs |
| Spec + design in parallel | Wall-clock time in the longest phase |
| Parallel apply | Independent tasks run at the same time |
| Engram between sessions | No re-explaining context or past decisions |
| Prompt caching | Skill content is cached within the session |

## Commands

| Command | What it does |
|---|---|
| `/start-session` | Guided setup: language, kind of system, constraints |
| `/status` | Current SDD phase and pending tasks |
| `/new-adr` | Create an Architecture Decision Record |
| `/parallel-phases` | Spec + design in parallel |
| `/parallel-apply` | Dependency analysis, then parallel apply where possible |
| `/gc` | Save the session to Engram and compact the context |

---

## CI/CD: blocking gates

Turn on branch protection (`Settings → Branches → Add rule → main`, "Require status checks to pass") and require these checks:

| Status check | What it verifies |
|---|---|
| `Lint` | Ruff/mypy, ESLint/tsc, Checkstyle, go vet |
| `Unit Tests` | Unit tests per language |
| `Integration Tests` | Integration tests against real Postgres + Redis |
| `Security Scan` | Gitleaks, pip-audit, npm audit, govulncheck |
| `Build` | Compile, plus Docker build if there is a Dockerfile |
| `Format (Python/Java/TypeScript/Go)` | Formatting for the detected language |
| `Check links in markdown` | Broken links in `.md` files |

CI detects the language from root files (`pyproject.toml`/`requirements.txt`, `pom.xml`/`build.gradle*`, `tsconfig.json`, `go.mod`) and runs only the relevant steps.

## AI workflows (optional)

They turn on when you add the `ANTHROPIC_API_KEY` secret (Settings → Secrets and variables → Actions). Without it, each one skips with a notice and CI does not fail. The model is `claude-opus-5-6`; set the repo variable `CLAUDE_MODEL` to change it (for example `claude-haiku-5-5`, cheaper). Calls are billed to your Anthropic account.

| Workflow | Trigger | What it does |
|---|---|---|
| `ai-issue-triage.yml` | Issue opened | Classifies type, priority and effort; applies labels from a fixed list |
| `ai-pr-description.yml` | PR opened with an empty body | Writes a structured description |
| `ai-pr-review.yml` | PR opened / pushed | Code review by severity; flags secrets, PII, N+1, auth issues |
| `adr-check.yml` | PR opened / pushed | Flags architecture changes without an ADR |
| `changelog.yml` | Push to main | Changelog entry grouped by commit type |

Each workflow keeps its system prompt in a `SYSTEM` variable; the Claude call lives in `.github/scripts/claude.py`. Diffs and issue text are treated as untrusted data: the model's answer is read from a file (never written to `$GITHUB_ENV`), and triage only applies whitelisted labels.

---

## Pre-commit hooks

```bash
pip install pre-commit
pre-commit install                          # formatting and secrets on every commit
pre-commit install --hook-type commit-msg   # conventional commits
```

| Hook | Language | What it does |
|---|---|---|
| `detect-private-key`, `gitleaks` | all | Block private keys and secrets |
| `ruff` + `ruff-format` | Python | Lint and format |
| `prettier` | TS / JS / JSON / MD | Format |
| `gofmt` + `go-vet` | Go | Format and static analysis |
| `pretty-format-java` | Java | google-java-format |
| `conventional-pre-commit` | commit message | `feat`, `fix`, `docs`, `refactor`, `test`, `chore`, `perf`, `ci`, `build`, `revert`, `style` |

## Included files

| File | Purpose |
|---|---|
| `CLAUDE.md` | Assistant instructions and safety rules |
| `AGENTS.md` | Project context for any AI agent |
| `Makefile` | `make test`, `make lint`, `make build` |
| `docs/adr/ADR-000-template.md` | ADR template |
| `.github/pull_request_template.md` | Architecture, security and test checklist |
| `.github/dependabot.yml` | Updates for pip, npm, Go, Docker and Actions |
| `CODEOWNERS` | Replace `@tech-lead`, `@security-lead`, `@devops-lead` with real usernames and turn on "Require review from Code Owners" |

## Safety rules

- **`git push` needs your explicit OK:** the assistant shows the commits and waits.
- **Secret scan before every commit:** hardcoded API keys, tokens and passwords.
- **Destructive operations need confirmation:** `reset --hard`, `rm -rf`, `DROP TABLE`.
- **PII in code:** the assistant flags it and asks to replace it with fake data.

## Tech stack

| Area | Tools |
|---|---|
| Assistant | Claude Code (skills, slash commands, sub-agents), Engram memory |
| Languages supported | Python, TypeScript, Java, Go |
| CI | GitHub Actions, Gitleaks, pip-audit, npm audit, govulncheck, lychee link check |
| AI workflows | Anthropic Python SDK, Claude Opus 5.6 by default |
| Local checks | pre-commit, Ruff, Prettier, gofmt, google-java-format, conventional commits |

## License

MIT. See [LICENSE](LICENSE).
