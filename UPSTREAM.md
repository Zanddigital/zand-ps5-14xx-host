# Upstream source and attribution

This repository builds a branded release from the public upstream project:

- Repository: https://github.com/Edigax/ps5-14xx-host
- Pinned tag: `ps5-14xx-host-v1.0.8`
- Pinned commit: `5b9e80314d21b6049d2bf81c0e00aee9f15625f4`
- Release: https://github.com/Edigax/ps5-14xx-host/releases/tag/ps5-14xx-host-v1.0.8

The build workflow checks out that exact tag with recursive submodules. It does not silently follow upstream main. Branding changes are applied by `branding/apply_branding.py`; the exploit/runtime source, firmware offsets, payload code, and native installer logic are not intentionally modified.

The original project and its dependencies retain their original authorship and license notices. See the upstream repository, its submodules, and the included GPL-3.0 license. This project is an unofficial community-branded build and is not endorsed by upstream developers.
