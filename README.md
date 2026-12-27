# ZANDDIGITAL Autoloader

A branded, reproducible build of the PS5 14.xx Host based on the upstream Edigax project.

## Upstream and version

- Upstream project: https://github.com/Edigax/ps5-14xx-host
- Pinned upstream release: `ps5-14xx-host-v1.0.8`
- Firmware range advertised upstream: 14.00, 14.10, 14.20, 14.22, 14.23, 14.40 and 14.42.
- Branding: ZANDDIGITAL / Zanddigital Autoloader.

This repository does not claim independent exploit research or hardware validation. The release workflow checks out the pinned upstream source, applies the supplied branding, runs the upstream build/tests, and publishes reproducible artifacts.

## Release downloads

Each successful tagged build publishes:
- `Zanddigital-Autoloader.elf` — PS5 offline home-screen tile installer.
- `Zanddigital-Autoloader.exe` — Windows local DNS + host application.
- `Zanddigital-Autoloader.py` — Python host source.
- `sha256sums.txt` — SHA-256 checksums for the three files.

See [Releases](../../releases).

## Important safety and testing notes

The upstream project labels firmware 14.xx exploitation as experimental. It may cause instability, unexpected restarts, or kernel panics. Firmware support listed by upstream is not a guarantee that every console/build combination succeeds. The upstream v1.0.8 notes that kstuff is not bundled. Do not use this build on a customer's console until the exact release has passed a controlled test on a console you own and the three artifact checksums have been verified.

The EXE is a local host (DNS + HTTP/HTTPS service); it does not itself install the PS5 home-screen tile. The ELF is the separate tile installer and is intended to be launched only after the required PS5 payload environment is already running. Follow the upstream README and release notes for the exact sequence.

## Credits and license

All exploit, loader, SDK and upstream implementation credits remain with the original authors. See the upstream repository and included GPL-3.0 license. This branded build is not an official release of Edigax, BreadJS, itsPLK, or the ElNino contributors.

## Branding

The ZANDDIGITAL logo is supplied by the repository owner and is used for the host UI, Windows executable icon, and PS5 home-screen tile.
