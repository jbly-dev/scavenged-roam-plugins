[← All categories](../README.md)

# Safety and access

Community plugins · Source links open the exact folders checked. [About this snapshot](../RESEARCH.md)

| Plugin | What it does | Source |
| --- | --- | --- |
| **API**<br>`edgardo.api` | Lets scripts manage sessions over HTTP with owner-issued keys | [Yoliani/pi-roam-stack](https://github.com/Yoliani/pi-roam-stack/tree/3cf777caa714670427caf54fad6bad4819225b1e/plugins/pi-roam-api) |
| **Audit trail**<br>`hyp.audit-trail` | Records and verifies actions in an append-only audit trail | [DrOlu/hyp-audit-trail](https://github.com/DrOlu/hyp-audit-trail/tree/fea41c0af783d565b1f873fbeba5868f0dfca8ad) |
| **Authentik Edge Sign-In**<br>`homelab.edgeauth` | Signs browsers in using Authentik headers from Envoy Gateway | [jomcgi-org/homelab](https://github.com/jomcgi-org/homelab/tree/f9ea56e0bf5c125e0673300c2a9d5fa5f16482e0/projects/roam/plugins/homelab-edgeauth) |
| **Bash approvals**<br>`badlogic.approvals` | Requests approval for Bash commands outside allowed rules | [badlogic/pi-roam-approvals](https://github.com/badlogic/pi-roam-approvals/tree/47f8021a68c45a46e781feae5b3eb418a4457069) |
| **Bash approvals**<br>`g335g.approvals` | Applies Bash permission rules and prompts for approvals when required | [335g/pi-roam-plugins](https://github.com/335g/pi-roam-plugins/tree/dc3bdc8599ab761ad42d845a29575b4d422bd750/plugins/approvals) |
| **Bash timeout**<br>`pc.bashtimeout` | Applies a default two-minute timeout to Bash commands | [cad0p/pi-config](https://github.com/cad0p/pi-config/tree/eb323a0e46e09d6ec0babff4f920e522c57e3829/packages/bash-timeout) |
| **Cloudflare Access**<br>`reta.cloudflare` | Signs users in through Cloudflare Access | [reta-ygs/pi-roam-plugins](https://github.com/reta-ygs/pi-roam-plugins/tree/0d37f194cbb72c5203a4bee4a5ac4ce8e6000891/plugins/cloudflare-access) |
| **Connector access**<br>`oddship.access` | Lets people review agent requests to use Oddship connectors in chat | [oddship/pi-roam-plugins](https://github.com/oddship/pi-roam-plugins/tree/a8126081405f522b2e4cdff1bbc06a15401bf8cf/plugins/oddship.access) |
| **Credentials**<br>`vojtech.credentials` | Collects credentials privately for agent requests | [dontpanicv/pi-plugins](https://github.com/dontpanicv/pi-plugins/tree/e4a9598dd51961646165fb708deab28131c8c865/credentials) |
| **External Accounts**<br>`igouss.accounts` | Syncs external users and groups and manages access through Tailscale Serve | [igouss/pi-roam-accounts](https://github.com/igouss/pi-roam-accounts/tree/688b1454f8a0d55d2a9a99566b6f905a9212b80e) |
| **Guard**<br>`roam.guard` | Requests approval before an agent runs a tool | [JupiterD/pi-roam-guard](https://github.com/JupiterD/pi-roam-guard/tree/5019a22e0994a93e616c86374e498ee181c57662) |
| **Guardian**<br>`howaboua.guardian` | Enforces configurable tool rules with blocks, approvals or model checks | [IgorWarzocha/howaboua-agent-stuff](https://github.com/IgorWarzocha/howaboua-agent-stuff/tree/a18740ff1e294a6e37dbd68de4806721dfc97387/roam/plugins/guardian) |
| **Guardrails**<br>`guardrails` | Applies per-thread tool permissions with presets and parent-locked policies | [thelaggingway/pi-roam-plugins](https://github.com/thelaggingway/pi-roam-plugins/tree/6a353426c5389a0ca27d73444e5d2d9f70fb097c/guardrails) |
| **Guardrails**<br>`jalco.guardrails` | Checks risky commands against requests and asks before unrequested actions | [jal-co/pi-roam-stuff](https://github.com/jal-co/pi-roam-stuff/tree/c47153ceea67f453db82852917379720227f3577/plugins/guardrails) |
| **Hide secrets**<br>`jalco.hide-secrets` | Redacts secrets before chats store them or models read them | [jal-co/pi-roam-stuff](https://github.com/jal-co/pi-roam-stuff/tree/c47153ceea67f453db82852917379720227f3577/plugins/hide-secrets) |
| **Home screen sign-in**<br>`ronsanzone.homescreen` | Accepts pasted sign-in links on the login screen | [ronsanzone/pi-roam-plugins](https://github.com/ronsanzone/pi-roam-plugins/tree/433902d425fdc124b86dd41a43ee61dbf551b5f7/plugins/homescreen) |
| **KeePass**<br>`rcarmo.keepass` | Manages KeePass credentials, authentication codes and SSH keys | [mharris717/pi-roam-plugins](https://github.com/mharris717/pi-roam-plugins/tree/3474831a933f6872713a51558a84b1e0ecbc8e24/plugins/keepass) |
| **KoT Gating**<br>`kot.gating` | Restricts access using signed invites and memo-hashed Stellar payments | [didalik/kot-gating](https://github.com/didalik/kot-gating/tree/9e4fdbed09bb0564c1c4874aa311ca9f58cdfe05) |
| **Logins**<br>`forge.logins` | Manages owner-only website logins backed by Pi Secrets | [forge-z/pi-roam-apps](https://github.com/forge-z/pi-roam-apps/tree/690aa8795d2af5f8e21811fadc30e81376a88351/plugins/logins) |
| **Manolo administrator sign-in**<br>`manolo.admin` | Signs in separately enrolled co-owners | [lanquarden/manolo](https://github.com/lanquarden/manolo/tree/9e6a48ed8b68ba29869c39308c19cbb285c061c2/identity/admin) |
| **Mobile sign-in**<br>`shaun.mobile-sign-in` | Accepts device links in the Home Screen app | [scnewma/pi-roam-plugins](https://github.com/scnewma/pi-roam-plugins/tree/f3aa581c9d538c9c9928a23646994e6b48796a65/mobile-sign-in) |
| **OIDC sign-in**<br>`oidc.sign-in` | Uses external OpenID Connect providers for sign-in | [AyuCon/pi-roam-oidc-signin](https://github.com/AyuCon/pi-roam-oidc-signin/tree/46389b5c56428fa3c01e210ec65934ab67da2ffd) |
| **OpenID Connect**<br>`roam.oidc` | Restricts OpenID Connect sign-in to invited users | [srerickson/pi-roam-oidc](https://github.com/srerickson/pi-roam-oidc/tree/ee52c3177aeb611497670ca36977fc9c1da3bac69909eff7bd07dfca1061720e) |
| **OpenID Connect sign-in**<br>`fireproof.oidc` | Signs users in through OpenID Connect and assigns group-based roles | [nickolaj-jepsen/agents](https://github.com/nickolaj-jepsen/agents/tree/e23f6f4d8e39dc110e72993c5c7c2693796693c6/roam/oidc) |
| **Owner password login**<br>`owner.login` | Enables owner password login for private deployments | [larrying/pi-roam](https://github.com/larrying/pi-roam/tree/920306a0bf053dcdd6d1c2d523db0be17b040ef0/plugins/owner-login) |
| **Paste a sign-in link**<br>`vantuh.pwa-sign-in` | Accepts pasted sign-in links in installed web apps | [vantuh/pi-roam-plugins](https://github.com/vantuh/pi-roam-plugins/tree/7fdb0e12aad320d1a25e525ab9a6317c96345ad8/pwa-sign-in) |
| **Permissions**<br>`cairn.permissions` | Controls which session actions require a person's approval | [oscabriel/cairn](https://github.com/oscabriel/cairn/tree/508cbdd6cf9732d8e1c081a98e1354f43ca4fabc/plugins/permissions) |
| **Pi Backups**<br>`forge.backups` | Checks backup readiness and creates an encrypted offline recovery kit | [forge-z/pi-roam-apps](https://github.com/forge-z/pi-roam-apps/tree/690aa8795d2af5f8e21811fadc30e81376a88351/plugins/backups) |
| **Pi Permissions**<br>`thurstonsand.permissions` | Applies permission hooks and approval prompts to tools | [thurstonsand/pi-permissions](https://github.com/thurstonsand/pi-permissions/tree/dbace24c7ab0dffdddd745070982daa6d50581c4) |
| **Pi Roam Device Link**<br>`rolandk.devicelink` | Signs devices in using QR codes or one-time links | [rolandkakonyi/pi-roam-device-link](https://github.com/rolandkakonyi/pi-roam-device-link/tree/9d1e8092440ea125c14ec2756bec8039b70bd2b5) |
| **Plasma EDR**<br>`hyp.plasma` | Deploys and manages Plasma EDR across Windows machines | [DrOlu/hyp-plasma](https://github.com/DrOlu/hyp-plasma/tree/225a28052a2b1588ffdd4425d692190f889d0280) |
| **Proton Pass**<br>`skeltavik.protonpass` | Generates logins and stores secrets with Proton Pass | [skeltavik/harness-plugins](https://github.com/skeltavik/harness-plugins/tree/51331e8b0d4a9b1ca5d3ef038e3a1c1df77db760/roam/proton-pass) |
| **Redact Secrets**<br>`estebanforge.redactsecrets` | Redacts secrets and personal information before tool output reaches models | [EstebanForge/pi-roam-plugins](https://github.com/EstebanForge/pi-roam-plugins/tree/eb56575d79cd537b1459b8cbc27491113988daee/plugins/redact-secrets) |
| **Restic**<br>`rcarmo.restic` | Schedules encrypted Restic backups and browses snapshots | [mharris717/pi-roam-plugins](https://github.com/mharris717/pi-roam-plugins/tree/3474831a933f6872713a51558a84b1e0ecbc8e24/plugins/restic) |
| **Roam Control**<br>`henn1001.roam-control` | Provides owner-authenticated HTTP access to Pi Roam sessions | [henn1001/pi-roam-stuff](https://github.com/henn1001/pi-roam-stuff/tree/e262acbbdeb13157d4bfc99204e2a2b5131f9669/packages/roam-control) |
| **Roam Secrets**<br>`roam.secrets` | Collects passwords and tokens through a dedicated dialog | [jal-co/pi-roam-stuff](https://github.com/jal-co/pi-roam-stuff/tree/c47153ceea67f453db82852917379720227f3577/plugins/roam-secrets) |
| **Safety**<br>`tothemoon.safety` | Blocks destructive commands and masks secrets in results | [FasalZein/pi-roam-arc](https://github.com/FasalZein/pi-roam-arc/tree/185988766e004bf42d844b8a6abf2ddcf78a06a8/safety) |
| **Sandbox gateway**<br>`rcarmo.sandbox` | Signs sandbox operators in through a local gateway | [rcarmo/pi-roam-sandbox](https://github.com/rcarmo/pi-roam-sandbox/tree/47bfa9d141eba5ffeeaa0cad6d6fdc41c899ea75/sandbox) |
| **Secret Guard**<br>`tshuw.guard` | Restricts credential files and redacts tool results | [tshu-w/dotfiles](https://github.com/tshu-w/dotfiles/tree/26688f17aad1b7fdf8f11cdc5ccd72785c7790f8/config/pi/plugins/secret-guard/roam) |
| **Secret requests**<br>`local.secrets` | Collects secrets privately and stores them temporarily in owner-only files | [jan-bures/pi-roam-plugins](https://github.com/jan-bures/pi-roam-plugins/tree/b8b2aee6e3654493e7985f37f01d70ee354e27f7/secrets/plugin) |
| **Secrets**<br>`edgardo.secrets` | Lets agents use stored API keys in commands without seeing their values | [Yoliani/pi-roam-stack](https://github.com/Yoliani/pi-roam-stack/tree/3cf777caa714670427caf54fad6bad4819225b1e/plugins/pi-roam-secrets) |
| **Secrets**<br>`superdao.secrets` | Stores encrypted keys in a dedicated fnox profile | [T3-Venture-Labs-Limited/pi-roam-plugins](https://github.com/T3-Venture-Labs-Limited/pi-roam-plugins/tree/908adc502d54bd1f9b00f56f9bd892443086f837/fnox-secrets) |
| **Sign-in code**<br>`sawyer.sign-in-code` | Signs users in with short numeric codes | [Sawyer-Powell/systems](https://github.com/Sawyer-Powell/systems/tree/6bcdfd24fd1674c299c5cfc960a81483a9fb090e/pi-roam/plugins/sign-in-code) |
| **Watchdog**<br>`myroam.watchdog` | Interrupts stalled Bash commands and repeated tool errors | [pzyyll/pi-myagent](https://github.com/pzyyll/pi-myagent/tree/7a92205b05f4cbdee1a102ef4fe8a89230c8236c/roam/watchdog) |

[Back to all categories](../README.md)
