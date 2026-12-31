#!/usr/bin/env python3
"""Apply the low-risk ElNino v1.0.7 startup optimizations to the pinned Edigax tree.

This deliberately preserves the ZANDDIGITAL/Edigax firmware offsets, exploit
primitives, helper modules, progress UI, and the existing 3000 ms handoff.
Only script fetch scheduling and end-of-run timing diagnostics are changed.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def replace_once(text: str, old: str, new: str, label: str) -> str:
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one {label} marker, found {count}")
    return text.replace(old, new, 1)


def main() -> None:
    source = ROOT / "upstream" / "tile" / "frontend" / "elnino" / "src" / "main.js"
    if not source.is_file():
        raise SystemExit(f"ElNino main.js not found: {source}")

    text = source.read_text(encoding="utf-8")

    text = replace_once(
        text,
        "    const script = document.createElement('script');\n",
        "    const script = document.createElement('script');\n"
        "    // Dynamically inserted scripts are fetched concurrently but execute in insertion order.\n"
        "    script.async = false;\n",
        "dynamic script creation",
    )

    timing = """//#region Startup timing (buffered; no DOM work during the exploit)
const __perf_marks = [];
let __perf_dumped = false;

function perf_now() {
  return (typeof performance !== 'undefined' && performance.now)
    ? performance.now()
    : Date.now();
}

function mark_time(label) {
  try {
    const now = perf_now();
    const previous = __perf_marks.length ? __perf_marks[__perf_marks.length - 1].time : __perf_t0;
    __perf_marks.push({ label: String(label), time: now, delta: now - previous });
  } catch (ignore_timing) {}
}

function dump_timing() {
  if (__perf_dumped) return;
  __perf_dumped = true;
  try {
    for (const mark of __perf_marks) {
      logger.info(`[time] ${mark.label}: +${mark.delta.toFixed(0)} ms (total ${(mark.time - __perf_t0).toFixed(0)} ms)`);
    }
    logger.info(`[time] total: ${(perf_now() - __perf_t0).toFixed(0)} ms`);
  } catch (ignore_timing) {}
}

const __perf_t0 = perf_now();
//#endregion

"""
    text = replace_once(
        text,
        "//#region Bootstrap\n",
        timing + "//#region Bootstrap\n",
        "bootstrap section",
    )

    text = replace_once(
        text,
        "  await load_script(`src/firmware/offsets/${FW_VERSION}.js`);\n"
        "  if (typeof OFFSETS === 'undefined' || OFFSETS.firmware !== FW_VERSION) {\n"
        "    throw new Error(`Offsets do not match firmware ${FW_VERSION}`);\n"
        "  }\n"
        "  if (OFFSETS.calibrated === false) {\n"
        "    logger.info(`offsets: placeholder values for ${FW_VERSION}`);\n"
        "  }\n"
        "  await load_script(`src/firmware/calibration/${FW_VERSION}.js`);\n"
        "  if (typeof GEOMETRY === 'undefined' || GEOMETRY.firmware !== FW_VERSION) {\n"
        "    throw new Error(`Calibration does not match firmware ${FW_VERSION}`);\n"
        "  }\n"
        "  if (!GEOMETRY.calibrated) {\n"
        "    logger.info(`geometry: placeholder values for ${FW_VERSION}`);\n"
        "  }\n"
        "  await load_script('src/firmware/impl.js');\n"
        "  await load_script('src/webkit/arw.js');\n"
        "  await load_script('src/native/boot.fast.js');\n"
        "  await load_script('src/native/rop.js');\n"
        "  await load_script('src/native/call.js');\n"
        "  await load_script('src/native/arena.js');\n"
        "  await load_script('src/userland.js');\n"
        "  await load_script('src/webkit/fontranges-entry.js');\n",
        "  const chainScripts = [\n"
        "    `src/firmware/offsets/${FW_VERSION}.js`,\n"
        "    `src/firmware/calibration/${FW_VERSION}.js`,\n"
        "    'src/firmware/impl.js',\n"
        "    'src/webkit/arw.js',\n"
        "    'src/native/boot.fast.js',\n"
        "    'src/native/rop.js',\n"
        "    'src/native/call.js',\n"
        "    'src/native/arena.js',\n"
        "    'src/userland.js',\n"
        "    'src/webkit/fontranges-entry.js',\n"
        "  ];\n"
        "  // async=false preserves the original dependency execution order while allowing fetches to overlap.\n"
        "  await Promise.all(\n"
        "    chainScripts.map((src) => load_script(src).then(() => mark_time(`load: ${src}`))),\n"
        "  );\n"
        "  mark_time('chain scripts loaded');\n"
        "  if (typeof OFFSETS === 'undefined' || OFFSETS.firmware !== FW_VERSION) {\n"
        "    throw new Error(`Offsets do not match firmware ${FW_VERSION}`);\n"
        "  }\n"
        "  if (OFFSETS.calibrated === false) {\n"
        "    logger.info(`offsets: placeholder values for ${FW_VERSION}`);\n"
        "  }\n"
        "  if (typeof GEOMETRY === 'undefined' || GEOMETRY.firmware !== FW_VERSION) {\n"
        "    throw new Error(`Calibration does not match firmware ${FW_VERSION}`);\n"
        "  }\n"
        "  if (!GEOMETRY.calibrated) {\n"
        "    logger.info(`geometry: placeholder values for ${FW_VERSION}`);\n"
        "  }\n",
        "sequential exploit script loader",
    )

    text = replace_once(
        text,
        "  logger.init();\n\n  version.init();",
        "  logger.init();\n"
        "  mark_time('core ready');\n\n"
        "  version.init();",
        "logger initialization",
    )
    text = replace_once(
        text,
        "  await load_script('src/firmware/supported.js');\n",
        "  await load_script('src/firmware/supported.js');\n"
        "  mark_time('firmware support loaded');\n",
        "firmware support load",
    )
    text = replace_once(
        text,
        "  set_progress(30, 'Running ElNino WebKit & kernel exploit...', 'running');\n"
        "  const result = await fontranges_main();\n",
        "  set_progress(30, 'Running ElNino WebKit & kernel exploit...', 'running');\n"
        "  mark_time('exploit started');\n"
        "  const result = await fontranges_main();\n"
        "  mark_time('exploit returned');\n"
        "  dump_timing();\n",
        "exploit execution",
    )

    if "script.async = false;" not in text or "await Promise.all(" not in text or "dump_timing();" not in text:
        raise SystemExit("Optimization verification failed; refusing to write patched main.js")

    source.write_text(text, encoding="utf-8")
    print("Applied ordered parallel script fetching and buffered timing diagnostics.")
    print("Preserved firmware offsets, exploit modules, wait/yield tuning, UI and 3000 ms handoff.")


if __name__ == "__main__":
    main()
