# dotfiles-bootstrap

Public one-liner entrypoint for [jessieroman/dotfiles](https://github.com/jessieroman/dotfiles)
(private). GitHub has no per-file visibility, so a private repo cannot
serve one public raw file. This small public repo gives the private
repo's install a stable `curl | sh` URL without authentication:

```bash
curl -fsSL https://raw.githubusercontent.com/jessieroman/dotfiles-bootstrap/3e17abac3e403b6858ca7634af1b62a72e64c79d/install.sh | sh
```

`install.sh` here does exactly one thing: clone or update
`jessieroman/dotfiles` over SSH into `~/git/dotfiles` (override with
`DOTFILES_DIR`/`DOTFILES_REPO_URL`), then exec that repo's own
`install.sh`. Every install decision lives in the private repo: the
tools, the TUI checklist and chezmoi. These can change freely without
touching this file or its URL.

Requires this machine's SSH key already added to GitHub (same
prerequisite `git clone git@github.com:...` always has). No GitHub
token/PAT needed — this repo is public.

Nothing sensitive lives here on purpose: no secrets, no other
machine-specific config. Just the pull-and-handoff step.
