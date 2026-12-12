# G00 Git foundation

## G00.1 completion

Approved elevated execution with HTTP_PROXY, HTTPS_PROXY, and ALL_PROXY cleared only in the child process restored connectivity. Existing GitHub CLI keyring authentication verified as youssef-011. No global/system proxy, TLS, or credential settings were changed. No sufficient repository-management connector was available; GitHub CLI was used.

Repository lookup returned 404; `https://github.com/youssef-011/noire` was then created and verified private, with default branch main. Origin uses its HTTPS URL. Baseline `9d487000f461c21379931bfe029d444239d7a79b` was pushed unchanged and independently matched to remote main through the GitHub API. The responsibility/documentation update is a separate subsequent commit. No CI is introduced. B01 remains pending and B02 is unstarted. Cost: $0.

The original G00 blocker and manual fallback below are retained as historical context; routine operations now belong to Codex and do not require manual user execution.

The workspace was not inside any Git repository. Local author configuration resolves to `youssef-011` and the GitHub noreply address `212447366+youssef-011@users.noreply.github.com`; global configuration is unchanged.

Baseline scope: project documentation, skill audit and SHA-256 installation inventory, and original SVG/HTML design review artifacts. Third-party skill installations, private prompts, secrets, caches, font binaries/notices awaiting provenance review, and unreviewed external media are excluded. Machine-specific documentation paths were made portable. No acquired fonts were present during this review. B01 remains pending font acquisition and genuine visual QA.

GitHub lookup failed with a connection refusal at the configured proxy. Repository existence and authentication could not be established. No repository was created, no origin configured, and nothing pushed. No retries or proxy changes were made.

## Manual completion in PowerShell

Run from the NOIRE project root when GitHub access is available. Authenticate with `gh auth login` only if needed. This block stops if the named repository already exists, so an unrelated repository cannot be overwritten.

```powershell
gh auth status
if ($LASTEXITCODE -ne 0) { throw 'Authenticate with gh auth login before continuing.' }
$NoireLookup = & gh api repos/youssef-011/noire 2>&1
if ($LASTEXITCODE -eq 0) { throw 'Repository already exists. Verify ownership, purpose, and history before connecting it.' }
if (($NoireLookup | Out-String) -notmatch 'HTTP 404') { throw 'GitHub lookup failed. Stop without retrying or changing proxy settings.' }
if ((git branch --show-current) -ne 'main') { throw 'Expected local main branch.' }
if (git status --porcelain) { throw 'Review uncommitted changes first.' }
if (git remote) { throw 'Review existing remotes before continuing.' }
gh repo create youssef-011/noire --private --source . --remote origin
if ($LASTEXITCODE -ne 0) { throw 'Creation failed; stop and inspect.' }
$NoireRepo = gh api repos/youssef-011/noire | ConvertFrom-Json
if ($LASTEXITCODE -ne 0 -or $NoireRepo.private -ne $true -or $NoireRepo.full_name -ne 'youssef-011/noire') { throw 'Private repository verification failed.' }
$NoireOrigin = git remote get-url origin
if ($NoireOrigin -notin @('https://github.com/youssef-011/noire.git','git@github.com:youssef-011/noire.git')) { throw 'Unexpected origin URL.' }
git push -u origin main
if ($LASTEXITCODE -ne 0) { throw 'Push failed; retain the local commit and stop.' }
gh repo edit youssef-011/noire --default-branch main
gh repo view youssef-011/noire --json nameWithOwner,isPrivate,defaultBranchRef
git status
```

Expenditure: $0. No public deployment or application development is authorized by G00.
