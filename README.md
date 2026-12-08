<p align="center">
  <img src="./assets/icon.svg" width="128" alt="PS5 Nexus Loader" />
</p>
<h1 align="center">PS5 Nexus Loader</h1>
<p align="center">
  Unified native PS5 autoloader ELF shared across all PS5 Nexus entrypoints.<br>
  Color palette <b>#041016 / #BBF451</b> &bull; Created by <b><a href="https://github.com/Edigax">Edigax</a></b>.
</p>

<p align="center">
  <a href="https://github.com/Edigax/PS5-Nexus-Loader/releases/latest"><img src="https://img.shields.io/github/v/release/Edigax/PS5-Nexus-Loader?style=flat-square&color=BBF451" alt="Latest Release" /></a>
  <a href="https://github.com/Edigax/PS5-Nexus-Loader/actions"><img src="https://img.shields.io/github/actions/workflow/status/Edigax/PS5-Nexus-Loader/release.yml?style=flat-square" alt="Build Status" /></a>
</p>

<p align="center">
  <b>Loader Runtime Flow Preview</b><br>
  <img src="./.github/media/preview.png" width="760" alt="PS5 Nexus Loader Preview" />
</p>

## Why PS5 Nexus Loader?

**PS5 Nexus Loader** keeps every jailbreak entrypoint modular by separating kernel exploitation from payload delivery:

- **Shared core engine.** Used identically by both [**PS5 Nexus WebKit**](https://github.com/Edigax/PS5-Nexus-WebKit) and [**PS5 Nexus Y2JB**](https://github.com/Edigax/PS5-Nexus-Y2JB).
- **Clean app teardown.** Safely exits active entrypoint hosts (`SceNKWebProcess`, YouTube, Lua/BD apps) after `elfldr` is ready.
- **Flexible startup.** Executes custom `autoload.txt` queues from USB or internal storage, or launches the embedded [**PS5 Nexus Manager**](https://github.com/Edigax/PS5-Nexus-Manager) automatically.

---

## Setup Instructions

Most users do not need to install this file manually — it is already bundled into [**PS5 Nexus WebKit**](https://github.com/Edigax/PS5-Nexus-WebKit) and [**PS5 Nexus Y2JB**](https://github.com/Edigax/PS5-Nexus-Y2JB).

To update or test standalone:
1. Download `ps5-nexus-loader-v1.0.0.elf` from [Releases](https://github.com/Edigax/PS5-Nexus-Loader/releases/latest).
2. Send it to `127.0.0.1:9021` or `<ps5-ip>:9021` via `elfldr`.

---

## How to Use

1. Searches USB (`usb0`–`usb7`) then internal storage (`/data/`) for `ps5_autoloader/autoload.txt`.
2. **If `autoload.txt` is found:** Streams each listed `.elf` / `.bin` in order (supports `!ms` wait lines and `@sync`).
3. **If no `autoload.txt` is found:** Launches the embedded `ps5-nexus-manager` (`PS5-Nexus-Manager`) dashboard so you can load payloads from your browser.

Grab the starter payload bundle + `autoload.txt` from [**PS5 Nexus Mirrors**](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/tag/ps5-nexus-mirrors-v1.0.0).

---

## PS5 Nexus Ecosystem

| Project | Role | Supported FW | Palette | Latest Release |
| :--- | :--- | :--- | :--- | :--- |
| **[PS5-Nexus](https://github.com/Edigax/PS5-Nexus)** | Central hub &amp; setup guides | `3.00 – 13.60` | `#041016` / `#00A4FF` | [Repo](https://github.com/Edigax/PS5-Nexus) |
| **[PS5-Nexus-WebKit](https://github.com/Edigax/PS5-Nexus-WebKit)** | Offline WebKit tile installer + Wobkot Relapse &amp; PC setup host | `3.00 – 13.60` | `#041016` / `#155DFC` | [Releases](https://github.com/Edigax/PS5-Nexus-WebKit/releases/latest) |
| **[PS5-Nexus-Y2JB](https://github.com/Edigax/PS5-Nexus-Y2JB)** | Offline YouTube (`ps5-nexus-y2jb-v1.0.0.dat` &amp; `.zip`) entrypoint | `4.03 – 13.60` | `#041016` / `#FB2C36` | [Releases](https://github.com/Edigax/PS5-Nexus-Y2JB/releases/latest) |
| **[PS5-Nexus-Manager](https://github.com/Edigax/PS5-Nexus-Manager)** | Indigo web UI payload manager wired to `PS5-Nexus-Mirrors` | `All` | `#041016` / `#7C86FF` | [Releases](https://github.com/Edigax/PS5-Nexus-Manager/releases/latest) |
| **[PS5-Nexus-Mirrors](https://github.com/Edigax/PS5-Nexus-Mirrors)** | Curated 15-payload feed (`payloads_v2.json`) + `ps5-nexus-mirrors-pack-v1.0.0.zip` | `All` | `#041016` / `#53EAFD` | [Releases](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/latest) |

---

## For Developers

Requires Docker (`buildx` enabled) and `curl`:

```bash
./build_release.sh
```

Fetches the latest `ps5-nexus-manager-v*.elf` from `Edigax/PS5-Nexus-Manager` and cross-compiles `ps5-nexus-loader-v1.0.0.elf` inside Docker using `ps5-payload-dev/sdk`.

---

## Credits

- **[Edigax](https://github.com/Edigax)** &mdash; **PS5 Nexus Loader** integration, Lime branding &amp; custom icon
- **[itsPLK](https://github.com/itsPLK)** &mdash; Core Unified Autoloader engine
- **[john-tornblom](https://github.com/john-tornblom)** &mdash; [ps5-payload-sdk](https://github.com/ps5-payload-dev/sdk)

---

## Disclaimer

This tool is provided as-is for research and educational use only. Use at your own risk.

## License

Licensed under the **GNU General Public License v3.0** &mdash; see [LICENSE](./LICENSE).
