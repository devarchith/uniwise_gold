# Contributing

## Branch strategy
- `main` is protected — no direct pushes.
- Use `feat/<phase>-<short-description>` branches.
- Open a PR; all CI checks must pass before merge.

## Ownership
| Path | Owner |
|------|-------|
| `apps/web/**`, `docs/**` | Member A |
| `services/api/**`, `ml/**`, `infra/**`, `.github/**` | Member B |

## Commit style
- Small, focused commits.
- Format: `<type>: <short description>` (e.g. `feat: add /health endpoint`).

## Safety rules
- No inference of sensitive user attributes (skin tone, attractiveness, biometrics).
- Safe signals only: occasion, budget, outfit color palette, metal/stone preference.
