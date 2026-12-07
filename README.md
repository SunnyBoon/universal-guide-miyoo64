# UniversalGuide for Miyoo64

This repository prepares guide data for Paper Mario PAL and Ocarina of Time PAL. The integrated engine and its port adapters live in the Miyoo64 engine repository; the guide archives are data, not game builds. The hardware-confirmed data contains 256 Paper Mario entries (241 automatically recognized) and 136 OoT entries (127 automatically recognized). Manual and automatic progress coexist. Paper Mario has German base text and EN/FR/ES overlays, with intentionally empty overlay fields falling back to the base; OoT has German base text and EN/FR overlays. IDs, hints and groups are preserved. Hardware confirmation does not imply a complete editorial review.

## Shared resource root and installation

The production root is `/mnt/SDCARD/UniversalGuide/`. The isolated `UniversalGuideFinalTest` root remains separate. Install the compatible engine builds for each port separately. The shared resource archive supplies one font and CA bundle under `fonts/` and `catalog/`; install these files only if absent, and retain existing user files. Create `guides/PaperMarioPAL/`, `guides/OcarinaOfTimePAL/`, `settings/`, `progress/`, `tools/PaperMarioPAL/`, `tools/OcarinaOfTimePAL/` and `icons/` as needed. Settings and progress are port-specific and must never be replaced by an archive. Close the game while installing or updating.

Install guides through the appropriate port's online guide selector. The engine filters catalog entries by port, verifies size and SHA-256, validates archives and updates catalog-managed guides while preserving generated images. It refuses to overwrite an existing `standard` directory without its online ownership marker: retain and back it up and explicitly resolve that conflict before installing. There is no automatic migration. The shared resource archive contains no guides, settings or progress; copying it does not provision offline guides. Do not blindly overwrite existing shared files.

`catalog.json` is the proposed v0.2.0 catalog. Its URLs target release assets that do **not** exist yet. Publish all matching assets before publishing the catalog. The engine fetches the catalog over HTTPS using the shared CA; it does not keep a persistent catalog copy. Offline catalog updates are unavailable. Hashes check consistency with the catalog, not its authenticity independently of HTTPS and catalog control.

## Optional image converters

Each converter is packaged separately under `tools/PaperMarioPAL/` or `tools/OcarinaOfTimePAL/` relative to the common root. Paper Mario uses `GUIDE_RESOURCE_ROOT`, a pinned guide recipe and its own protocol. OoT accepts a verified PAL ROM path and existing output directory, requires `sha256sum`, and retains existing images. OoT's current engine still uses its app-local converter and symbol map; its output remains app-local. Generated images and ROMs are never distributed here. Guide use does not require images.

**Online installation of either converter is not implemented by the current engine.** The current Paper Mario installer only checks a preinstalled tool; OoT has no equivalent downloader and currently resolves its converter from the app. Do not claim online converter installation until the engine work and tests described in [release notes](RELEASE-PREPARATION-0.2.0.md) are completed. Existing working converters and generated images must be retained.

## Build and verification

Python 3 builds deterministic guide archives from the tracked data; output must not already exist. For OoT the builder inserts the tracked group file into `standard/`.

```sh
python3 tools/build_package.py dist/paper-mario-pal-standard-0.2.0.zip
python3 tools/build_package.py --port ocarina-of-time-pal dist/ocarina-of-time-pal-standard-0.2.0.zip
python3 tools/test_distribution.py
```

`tools/package_converter.py` packages a validated ARM binary with `--port paper-mario-pal` or `--port ocarina-of-time-pal`. `tools/package_resources.py` takes the validated FinalTest resource ZIP and an output path; it selects only the font, CA and their notices. Compression reproducibility depends on the Python/zlib version. `tools/install_host.py` is an isolated Paper Mario host prototype, not a device installer.

## Provenance and rights

The guide data and converter sources derive from the existing validated Paper Mario and OoT development references; see their READMEs and the historical readiness report. The shared font and CA bundle and their notices are copied from the validated resource archive. The DejaVu and CA notices accompany those files; the CA notice describes the bundle's packaging and does not by itself establish rights for every certificate. `tools/LICENSE.miyoo64` has its original scope and does not license all guide text, names, converters, or third-party content. Publication rights and provenance for guide content and converters remain unresolved and must be cleared before release. No ROMs, ROM-derived images, saves or game binaries are included in these artifacts.
