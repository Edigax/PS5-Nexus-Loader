<p align="center">
  <img src="./assets/icon.svg" width="128" alt="PS5 Nexus Loader" />
</p>
<h1 align="center">PS5 Nexus Loader</h1>
<p align="center">
  100% offline unified native PS5 autoloader ELF &mdash; keeping your console disconnected and safe from accidental firmware updates.<br>
  Created by <b><a href="https://github.com/Edigax">Edigax</a></b>.
</p>

> [!WARNING]
> **Testing Disclaimer:** Please test carefully before relying on new builds on your console. Jailbreak payloads interact directly with low-level PS5 kernel and system services and may cause **system instability, unexpected reboots, or kernel panics**.

<p align="center">
  <a href="https://github.com/Edigax/PS5-Nexus-Loader/releases/latest"><img src="https://img.shields.io/github/v/release/Edigax/PS5-Nexus-Loader?style=flat-square&color=BBF451" alt="Latest Release" /></a>
  <a href="https://github.com/Edigax/PS5-Nexus-Loader/actions"><img src="https://img.shields.io/github/actions/workflow/status/Edigax/PS5-Nexus-Loader/release.yml?style=flat-square" alt="Build Status" /></a>
</p>

<p align="center">
  <b>Loader Runtime Flow Preview</b><br>
  <img src="./.github/media/preview.png" width="760" alt="PS5 Nexus Loader Preview" />
</p>

## Why PS5 Nexus Loader?

**PS5 Nexus Loader** keeps every jailbreak entrypoint modular and completely offline with zero external console network dependencies:

- **100% offline execution.** Runs entirely from USB or internal PS5 storage so your console stays disconnected and safe from accidental Sony updates.
- **Shared core engine.** Used identically by both [**PS5 Nexus WebKit**](https://github.com/Edigax/PS5-Nexus-WebKit) and [**PS5 Nexus Y2JB**](https://github.com/Edigax/PS5-Nexus-Y2JB).
- **Clean app teardown.** Safely exits active entrypoint hosts (`SceNKWebProcess`, YouTube, Lua/BD apps) after `elfldr` is ready.
- **Flexible startup.** Executes custom `nexus_autoloader/autoload.txt` queues from USB or `/data/`, or launches the embedded offline [**PS5 Nexus Manager**](https://github.com/Edigax/PS5-Nexus-Manager) automatically.

---

## Setup Instructions

Most users do not need to install this file manually — it is already bundled into [**PS5 Nexus WebKit**](https://github.com/Edigax/PS5-Nexus-WebKit) and [**PS5 Nexus Y2JB**](https://github.com/Edigax/PS5-Nexus-Y2JB).

To update or test standalone:
1. Download `ps5-nexus-loader-v1.0.1.elf` from [Releases](https://github.com/Edigax/PS5-Nexus-Loader/releases/latest).
2. Send it to `127.0.0.1:9021` or `<ps5-ip>:9021` via `elfldr`.

---

## How to Use

1. Searches USB (`usb0`–`usb7`) then internal storage (`/data/`) for `nexus_autoloader/autoload.txt` (isolated from `itsPLK`'s `ps5_autoloader/`).
2. **If `autoload.txt` is found:** Streams each listed `.elf` / `.bin` in order (supports `!ms` wait lines and `@sync`).
3. **If no `autoload.txt` is found:** Launches the embedded offline [**PS5 Nexus Manager**](https://github.com/Edigax/PS5-Nexus-Manager) (`NEXM00001` on local port `8085`).

Grab the offline starter bundle + `autoload.txt` from [**PS5 Nexus Mirrors**](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/latest).

---

## PS5 Nexus Ecosystem

| Project | Role | Supported FW | Latest Release |
| :--- | :--- | :--- | :--- |
| **[PS5-Nexus](https://github.com/Edigax/PS5-Nexus)** | Central hub &amp; 100% offline setup guides | `3.00 – 13.60` | [Releases](https://github.com/Edigax/PS5-Nexus/releases/latest) |
| **[PS5-Nexus-WebKit](https://github.com/Edigax/PS5-Nexus-WebKit)** | Offline WebKit tile installer + Wobkot Relapse &amp; PC setup host | `3.00 – 13.60` | [Releases](https://github.com/Edigax/PS5-Nexus-WebKit/releases/latest) |
| **[PS5-Nexus-Y2JB](https://github.com/Edigax/PS5-Nexus-Y2JB)** | Offline YouTube (`download0.dat` &amp; `y2jb_update.zip`) entrypoint | `4.03 – 13.60` | [Releases](https://github.com/Edigax/PS5-Nexus-Y2JB/releases/latest) |
| **[PS5-Nexus-Manager](https://github.com/Edigax/PS5-Nexus-Manager)** | Standalone 100% offline payload manager (`NEXM00001`, port `8085`) | `All` | [Releases](https://github.com/Edigax/PS5-Nexus-Manager/releases/latest) |
| **[PS5-Nexus-Mirrors](https://github.com/Edigax/PS5-Nexus-Mirrors)** | Curated offline payload download catalog &amp; `ps5-nexus-mirrors-pack-v1.0.0.zip` | `All` | [Releases](https://github.com/Edigax/PS5-Nexus-Mirrors/releases/latest) |

---

## For Developers

Requires Docker (`buildx` enabled) and `curl`:

```bash
./build_release.sh
```

Fetches `ps5-nexus-manager-v1.0.1.elf` from `Edigax/PS5-Nexus-Manager` and cross-compiles `ps5-nexus-loader-v1.0.1.elf` inside Docker using `ps5-payload-dev/sdk`.

---

## Credits

Code references and foundational tooling used by this project:

- **[itsPLK](https://github.com/itsPLK)** &mdash; [ps5-unified-autoloader](https://github.com/itsPLK/ps5-unified-autoloader) core autoloader engine
- **[john-tornblom](https://github.com/john-tornblom)** &mdash; [ps5-payload-sdk](https://github.com/ps5-payload-dev/sdk) toolchain
- **[Edigax](https://github.com/Edigax)** &mdash; **PS5 Nexus Loader** standalone `nexus_autoloader` isolation &amp; release pipeline

---

## Support My Work

If this project helped you or saved you time, you can support ongoing development and hardware testing:

| 🇮🇳 India | 🌍 International |
| :---: | :---: |
| <a href="https://buymeachai.ezee.li/Edigax"><img src="https://buymeachai.ezee.li/assets/images/buymeachai-button.png" height="44" alt="Buy Me A Chai (India)" /></a> | <a href="https://buymeacoffee.com/amithedigax"><img src="https://cdn.buymeacoffee.com/buttons/v2/default-yellow.png" height="44" alt="Buy Me A Coffee (International)" /></a> |
| **[Buy Me A Chai](https://buymeachai.ezee.li/Edigax)** &mdash; For Indian users | **[Buy Me A Coffee](https://buymeacoffee.com/amithedigax)** &mdash; For International users |

---

## Disclaimer

This tool is provided as-is for research and educational use only. Use at your own risk.

## License

Licensed under the **GNU General Public License v3.0** &mdash; see [LICENSE](./LICENSE).
