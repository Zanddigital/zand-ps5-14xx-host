# ZANDDIGITAL Autoloader

A community-branded build of the PS5 14.xx Host based on the exact upstream Edigax tag `ps5-14xx-host-v1.0.8` (commit `5b9e80314d21b6049d2bf81c0e00aee9f15625f4`).

## Release downloads

The current prerelease is [ZANDDIGITAL Autoloader v1.0.8-zand.4](../../releases/tag/zand-v1.0.8-zand.4).

- `Zanddigital-Autoloader.elf` — separate PS5 home-screen tile installer; requires the initial payload environment.
- `Zanddigital-Autoloader.exe` — Windows local DNS + HTTP/HTTPS host application.
- `Zanddigital-Autoloader.py` — Python host source.
- `Zanddigital-PS5-14xx-Payload-Pack.zip` — USB starter pack with an intentionally empty `ps5_autoloader` directory and the separate tile-installer ELF at the package root.
- `sha256sums.txt` — SHA-256 checksums generated for the four downloadable artifacts.

## Payload behavior

The PC host embeds the upstream local handoff dependencies, including elfldr and Payload Manager v0.6.6. The USB starter pack deliberately contains no `autoload.txt`, Kstuff, or ShadowMountPlus. Its `ps5_autoloader` directory is empty apart from an instruction note, so no payload order is imposed. With no user-supplied `autoload.txt`, the unified autoloader is intended to open its embedded Payload Manager for manual payload selection.

## Upstream and limitations

- Upstream project: https://github.com/Edigax/ps5-14xx-host
- Pinned upstream release: `ps5-14xx-host-v1.0.8`
- Advertised firmware range: 14.00, 14.10, 14.20, 14.22, 14.23, 14.40 and 14.42.

The Windows EXE hosts the upstream ElNino page locally; it does not itself install the PS5 home-screen tile. The ELF is a separate installer and must be sent only after the required initial payload environment is running.

The upstream project labels 14.xx exploitation experimental. A successful build is not proof of hardware compatibility or stability. This branded build has not been independently hardware-validated; test on a console you own before any customer use. Unexpected restarts, kernel panics, or failed exploit attempts are possible.

## Credits and license

Exploit, loader, SDK, and upstream implementation credits remain with the original authors. This unofficial branded build is not endorsed by Edigax, BreadJS, Ascend, GK1899, itsPLK, or the ElNino contributors. See the GPL-3.0 license and upstream notices.
