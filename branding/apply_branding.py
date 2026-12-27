#!/usr/bin/env python3
"""Apply ZANDDIGITAL branding to a clean checkout of Edigax PS5 14.xx Host."""
from pathlib import Path
import argparse
import base64
import io
from PIL import Image

def replace(path: Path, pairs):
    if not path.exists():
        raise SystemExit(f"Required upstream file is missing: {path}")
    data = path.read_text(encoding="utf-8")
    for old, new in pairs:
        if old not in data:
            raise SystemExit(f"Branding marker not found in {path}: {old!r}")
        data = data.replace(old, new)
    path.write_text(data, encoding="utf-8")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--upstream", required=True)
    args = ap.parse_args()
    repo = Path(__file__).resolve().parents[1]
    upstream = Path(args.upstream).resolve()

    parts = sorted((repo / "branding").glob("logo.b64.*"))
    if not parts:
        raise SystemExit("Branding logo chunks are missing.")
    encoded = "".join(p.read_text(encoding="ascii").strip() for p in parts)
    logo = base64.b64decode(encoded, validate=True)
    im = Image.open(io.BytesIO(logo))
    if im.size != (192, 192):
        raise SystemExit(f"Expected 192x192 source logo, got {im.size}")
    im = im.convert("RGBA").resize((512, 512), Image.Resampling.LANCZOS)
    out = io.BytesIO()
    im.save(out, format="PNG", optimize=True)
    logo = out.getvalue()

    for target in (
        upstream / "project-logo.png",
        upstream / "tile/assets/icon0.png",
        upstream / "tile/frontend/elnino/project-logo.png",
    ):
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(logo)

    replace(upstream / "index.html", [
        ("PS5 14.xx Host — ElNino AutoStart", "ZANDDIGITAL Autoloader — ElNino 14.xx"),
        ('alt="PS5 14.xx Host"', 'alt="ZANDDIGITAL Autoloader"'),
        ('<span class="brand-title">PS5 14.xx Host</span>', '<span class="brand-title">ZANDDIGITAL Autoloader</span>'),
        ('<span class="brand-sub">&bull; ElNino 14.00&ndash;14.42 AutoStart</span>', '<span class="brand-sub">&bull; PS5 14.00&ndash;14.42</span>'),
        ('PS5 14.xx Host v1.0.8 by Edigax &bull; ElNino by BreadJS, Ascend &amp; GK1899', 'ZANDDIGITAL Autoloader by ZAND_DIGITAL &bull; Powered by ElNino (BreadJS, Ascend, GK1899) &amp; Edigax'),
        ('https://github.com/Edigax/ps5-14xx-host', 'https://github.com/Zanddigital/zand-ps5-14xx-host'),
        ('github.com/Edigax/ps5-14xx-host', 'github.com/Zanddigital/zand-ps5-14xx-host'),
    ])
    replace(upstream / "tile/assets/param.json.template", [
        ('"titleName": "PS5 14.xx JB"', '"titleName": "Zanddigital Autoloader"'),
    ])
    replace(upstream / "tile/include/installer_config.h", [
        ('#define INSTALLER_APP_NAME "PS5 14.xx JB"', '#define INSTALLER_APP_NAME "Zanddigital Autoloader"'),
        ('#define INSTALLER_LOG_PREFIX "[WKALI]"', '#define INSTALLER_LOG_PREFIX "[ZAND]"'),
    ])
    replace(upstream / "tile/frontend/elnino/index.html", [
        ("<title>PS5 14.xx JB</title>", "<title>Zanddigital Autoloader</title>"),
        ("PS5 14.xx JB v1.0.8 by Edigax &bull; ElNino (BreadJS) + WebKit Autoloader (itsPLK)", "Zanddigital Autoloader by ZAND_DIGITAL &bull; Powered by ElNino (BreadJS, Ascend, GK1899) &amp; WebKit Autoloader (itsPLK)"),
        ("https://github.com/Edigax/ps5-14xx-host", "https://github.com/Zanddigital/zand-ps5-14xx-host"),
        ("github.com/Edigax/ps5-14xx-host", "github.com/Zanddigital/zand-ps5-14xx-host"),
    ])
    replace(upstream / "tile/frontend/installer-page/index.html", [
        ("PS5 14.xx JB Installer", "Zanddigital Autoloader Installer"),
        ('alt="PS5 14.xx JB"', 'alt="Zanddigital Autoloader"'),
        ("Reboot, then open PS5 14.xx JB from the homescreen.", "Reboot, then open Zanddigital Autoloader from the homescreen."),
    ])
    replace(upstream / "tile/frontend/pointer/index.html", [
        ("PS5 14.xx JB", "Zanddigital Autoloader"),
    ])
    replace(upstream / "tools/build_pc_host.py", [
        ('HOST_NAME = "PS5 14.XX HOST"', 'HOST_NAME = "ZANDDIGITAL AUTOLOADER"'),
    ])
    print("ZANDDIGITAL branding applied; upstream exploit/runtime files were not modified.")

if __name__ == "__main__":
    main()
