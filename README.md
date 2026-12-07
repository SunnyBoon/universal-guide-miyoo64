# UniversalGuide for Miyoo64

This repository prepares guide data for Paper Mario PAL and Ocarina of Time PAL. The integrated engine and its port adapters live in the Miyoo64 engine repository; the guide archives are data, not game builds. The hardware-confirmed data contains 256 Paper Mario entries (241 automatically recognized) and 136 OoT entries (127 automatically recognized). Manual and automatic progress coexist. Paper Mario has German base text and EN/FR/ES overlays, with intentionally empty overlay fields falling back to the base; OoT has German base text and EN/FR overlays. IDs, hints and groups are preserved. Hardware confirmation does not imply a complete editorial review.

## Shared resource root and installation

The production root is `/mnt/SDCARD/UniversalGuide/`. The isolated `UniversalGuideFinalTest` root remains separate. Install the compatible engine builds for each port separately. The shared resource archive supplies one font and CA bundle under `fonts/` and `catalog/`; install these files only if absent, and retain existing user files. Create `guides/PaperMarioPAL/`, `guides/OcarinaOfTimePAL/`, `settings/`, `progress/`, `tools/PaperMarioPAL/`, `tools/OcarinaOfTimePAL/` and `icons/` as needed. Settings and progress are port-specific and must never be replaced by an archive. Close the game while installing or updating.

Install guides through the appropriate port's online guide selector. The engine filters catalog entries by port, verifies size and SHA-256, validates archives and updates catalog-managed guides while preserving generated images. It refuses to overwrite an existing `standard` directory without its online ownership marker: retain and back it up and explicitly resolve that conflict before installing. There is no automatic migration. The shared resource archive contains no guides, settings or progress; copying it does not provision offline guides. Do not blindly overwrite existing shared files.

`catalog.json` is the proposed v0.2.0 catalog. Its URLs target release assets that do **not** exist yet. Publish all matching assets before publishing the catalog. The engine fetches the catalog over HTTPS using the shared CA; it does not keep a persistent catalog copy. Offline catalog updates are unavailable. Hashes check consistency with the catalog, not its authenticity independently of HTTPS and catalog control.

## Optional image converters

Each converter is packaged separately under `tools/PaperMarioPAL/` or `tools/OcarinaOfTimePAL/` relative to the common root. Paper Mario uses `GUIDE_RESOURCE_ROOT`, a pinned guide recipe and its own protocol. OoT accepts a verified PAL ROM path and existing output directory, requires `sha256sum`, and retains existing images. Experimental engine commit `36438fe8` resolves the OoT converter from the common root; its symbol map and output remain app-local. Generated images and ROMs are never distributed here. Guide use does not require images.

Experimental engine commit `36438fe8` implements catalog selection, verified download and installation for both converters, and reuses a compatible installed tool. Offline tests with the actual candidate archives and private ROMs installed and reused both tools: Paper Mario produced 72 images and OoT three; repeat runs retained the images. These tests used a local file catalog, not real HTTPS on hardware. Compatible port builds and an end-to-end hardware/HTTPS test remain necessary; the candidate URLs are not live yet. See [release preparation](RELEASE-PREPARATION-0.2.0.md).

## Build and verification

Python 3 builds deterministic guide archives from the tracked data; output must not already exist. For OoT the builder inserts the tracked group file into `standard/`.

```sh
python3 tools/build_package.py dist/paper-mario-pal-standard-0.2.0.zip
python3 tools/build_package.py --port ocarina-of-time-pal dist/ocarina-of-time-pal-standard-0.2.0.zip
python3 tools/test_distribution.py
```

`tools/package_converter.py` packages a validated ARM binary with `--port paper-mario-pal` or `--port ocarina-of-time-pal`. `tools/package_resources.py` takes the validated FinalTest resource ZIP and an output path; it selects the font and its notice and adds the pinned Mozilla CA bundle and licence. Compression reproducibility depends on the Python/zlib version. `tools/install_host.py` is an isolated Paper Mario host prototype, not a device installer.

## Provenance and rights

The guide data and converter sources derive from the existing validated Paper Mario and OoT development references. OoT records Zelda Central source URLs for its entries; Paper Mario editorial evidence records an HTML reference as well as decomp-based checks. These references do not establish text ownership or a publication grant. The shared DejaVu font and its Bitstream Vera notice, and the versioned Mozilla CA bundle and MPL-2.0 notices are included in the shared resource package. `tools/LICENSE.miyoo64` applies to the upstream project’s own port code, not automatically to guide text, converters, game material or every file here. See [provenance and rights assessment](PROVENANCE-0.2.0.md) for the evidence and owner decisions still needed. The five artifacts contain no ROMs or generated game images.

## Project licence

The project owner confirms that the guide texts, hints, translations, guide data and groups, both converters and the distribution tools are project work and are offered under the [MIT licence](LICENSE). This does not grant rights to game content or third-party components; their notices and terms remain applicable. The existing device archive contract rejects extra licence files, so the MIT notice must accompany the release separately; it is not present inside the four guide and converter ZIPs. See [release preparation](RELEASE-PREPARATION-0.2.0.md).

The shared resource package is required for normal installation. It includes `UniversalGuide/LICENSE`; install shared files only when absent so user state is retained. Separately downloaded guide and converter ZIPs must also be accompanied by the complete MIT `LICENSE` file, supplied as a separate release asset and linked in the release notes. The existing ZIP validators do not accept extra files in those archives. See `RELEASE-PREPARATION-0.2.0.md` for release and HTTPS test instructions.

The shared CA is the curl-converted Mozilla bundle dated 2026-12-03. For an update, back up an existing CA bundle before replacing `catalog/ca-bundle.crt`; never overwrite progress, settings, guides or generated images. The shared MIT licence accompanies the separately downloaded archives as the `LICENSE` release asset; pass it on with each archive.
