# ZANDDIGITAL Autoloader

A branded, reproducible build of the PS5 14.xx Host based on the upstream Edigax project.

## Upstream and version

- Upstream project: https://github.com/Edigax/ps5-14xx-host
- Pinned upstream release: `ps5-14xx-host-v1.0.8`
- Firmware range advertised upstream: 14.00, 14.10, 14.20, 14.22, 14.23, 14.40 and 14.42.
- Branding: ZANDDIGITAL / Zanddigital Autoloader.

This repository does not claim independent exploit research or hardware validation. The release workflow checks out the pinned upstream source, applies the supplied branding, runs build-time input checks, and publishes reproducible artifacts.

## Release downloads

Each successful tagged build publishes:
- `Zanddigital-Autoloader.elf` — PS5 offline home-screen tile installer.
- `Zanddigital-Autoloader.exe` — Windows local DNS + host application.
- `Zanddigital-Autoloader.py` — Python host source.
- `Zanddigital-PS5-14xx-Payload-Pack.zip` — USB folder containing the 14.xx Kstuff-NG payload, optional ShadowMountPlus, Payload Manager, `autoload.txt`, and the home-screen installer ELF.
- `sha256sums.txt` — SHA-256 checksums for all five downloads.

See [Releases](../../releases).

## Important safety and testing notes

The upstream project labels firmware 14.xx exploitation as experimental. It may cause instability, unexpected restarts, or kernel panics. Firmware support listed by upstream is not a guarantee that every console/build combination succeeds. The Windows EXE runs the same local DNS/HTTP(S) host flow as the pinned Edigax upstream: set the PS5 primary DNS to the PC's LAN IP, open User's Guide, then the host serves the 14.xx ElNino chain and hands off to the local Payload Manager. It does not silently install the home-screen tile. The separate USB payload pack supplies checksum-verified Kstuff-NG v1.06 (14.xx), ShadowMountPlus 1.7beta14a, and Payload Manager v0.6.6. Do not use this build on a customer's console until the exact release has passed a controlled test on a console you own and the three artifact checksums have been verified.

The EXE is a local host (DNS + HTTP/HTTPS service); it does not itself install the PS5 home-screen tile. The ELF is the separate tile installer and is intended to be launched only after the initial exploit has started and Payload Manager/elfldr is available. The USB pack contains `ps5_autoloader/autoload.txt`; copy the entire `ps5_autoloader` folder to the USB root without renaming files. Its load order is Kstuff-NG 14.xx → 1-second delay → ShadowMountPlus → 1-second delay → Payload Manager. ShadowMountPlus is optional; leave it out of `autoload.txt` if your workflow does not need it. The first installation of the home-screen tile still requires sending `Zanddigital-Autoloader.elf` through Payload Manager or elfldr. The PC EXE cannot silently install a PS5 app on its own.

## Credits and license

All exploit, loader, SDK and upstream implementation credits remain with the original authors. See the upstream repository and included GPL-3.0 license. This branded build is not an official release of Edigax, BreadJS, itsPLK, or the ElNino contributors.

## Branding

The ZANDDIGITAL logo is supplied by the repository owner and is used for the host UI, Windows executable icon, and PS5 home-screen tile.
