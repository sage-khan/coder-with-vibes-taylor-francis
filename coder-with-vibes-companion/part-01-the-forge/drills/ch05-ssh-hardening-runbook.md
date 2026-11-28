# Chapter 5 DRILL runbook: key-based SSH, then closing the front door entirely

Chapter 5's DRILL needs a real remote server, so this is a runbook to follow against your own VPS, not a script this repository runs for you. Work through it in order; each step's own check is listed right under it, matching the chapter's own Verification step, not just an instruction to run and hope.

## Part 1: key-based SSH, password login genuinely disabled

- [ ] Provision a small VPS from any provider.
- [ ] Generate a key pair locally: `ssh-keygen -t ed25519 -C "your-label-here"`.
- [ ] Copy the public key to the server: `ssh-copy-id user@your-server-ip`.
- [ ] Confirm you can log in with no password prompt: `ssh user@your-server-ip`.
- [ ] **Before touching sshd_config, open a second terminal and keep this first session logged in.** If the next steps lock you out, this session is your only way back in without a console/rescue-mode recovery.
- [ ] Edit `/etc/ssh/sshd_config` on the server: set `PasswordAuthentication no`.
- [ ] Restart SSH: `sudo systemctl restart sshd` (or `ssh` on some distributions).
- [ ] From a third terminal (a fresh connection, not the one you kept open), attempt a password login and confirm it's now genuinely refused.
- [ ] Check the server's own auth log for what a successful key-based login actually looks like: `sudo journalctl -u sshd | grep Accepted` (or `/var/log/auth.log` on distributions that still use it).
- [ ] Only now close the safety-net session from the step above.

## Part 2: an SSH config alias

- [ ] Add a named host entry to `~/.ssh/config`:

  ```
  Host myserver
      HostName your-server-ip
      User your-username
      IdentityFile ~/.ssh/id_ed25519
  ```

- [ ] Confirm `ssh myserver` now connects with no flags needed.

## Part 3, "second drill": VPN and closing SSH off from the open internet

- [ ] Install Tailscale (or WireGuard directly for the harder version) on both the VPS and your own laptop.
- [ ] Confirm the two machines can reach each other over the resulting private network: `tailscale ping <the-other-machine>` or a direct `ssh` over the Tailscale-assigned address.
- [ ] Edit the VPS's firewall (`ufw`, `iptables`, or your provider's own firewall panel) to allow SSH only over the Tailscale interface, not the public one. On `ufw`: `sudo ufw delete allow 22/tcp` (removing any existing public rule) then `sudo ufw allow in on tailscale0 to any port 22`.
- [ ] From a network that is genuinely not part of your Tailscale mesh (mobile data with Tailscale disabled works), confirm SSH is now unreachable on the public IP: `nc -zv -w3 your-server-public-ip 22` should time out or refuse, not connect.
- [ ] Optional, if you have a spare domain or free subdomain: point it at the server's public IP, install a reverse proxy (Caddy or nginx with certbot), and serve a trivial static page over HTTPS. Confirm DNS actually propagated (`dig your-domain`) and the certificate actually issued (`curl -vI https://your-domain` should show a valid cert, not a self-signed warning), rather than assuming either step silently succeeded.

## Auto Cruise

Ask an AI agent to write the exact `sshd_config` changes and the commands to apply them safely, including a rollback step in case of lockout, before you do Part 1 by hand. Compare its answer against the safety-net-session step above: did it remember to keep an existing session open until the new configuration was verified, the specific step that's easy to forget and expensive to forget on a remote box?
