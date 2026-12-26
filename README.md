# dotfiles-bootstrap

Old public entrypoint for the private dotfiles repo.
The dotfiles now install only as the devbox container.
`install.sh` here downloads and runs the installer from
[devbox-bootstrap](https://github.com/jessieroman/devbox-bootstrap):

```bash
curl -fsSL https://raw.githubusercontent.com/jessieroman/dotfiles-bootstrap/main/install.sh | sh
```

The installer asks for the private image registry and its Git SSH URL.
This repo is public, so never write a server address or a secret here.
