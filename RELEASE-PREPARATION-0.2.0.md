# Release preparation 0.2.0

The 2026-12-06 readiness report remains historical evidence. Paper Mario and OoT guide data were confirmed on hardware; OOT-GUIDE-002 passed 11/11 according to the hardware report. The local v0.2.0 catalog describes candidate assets, not an already published release. Asset URLs must be live before the catalog is made public.

## Remaining engine integration

The current experimental engine's `kit-guide/tools/guide_converter_install.sh` only checks Paper Mario's existing binary; it does not fetch or install one. Add a catalog-backed HTTPS download using the existing CA, with port, protocol, size and digest checks, bounded extraction of the single expected relative tool path, and atomic installation under `GUIDE_RESOURCE_ROOT/tools/PaperMarioPAL/`. Preserve and reuse a working existing tool; refuse to overwrite unknown files. Validate its protocol and pinned recipe before use. Wire failure and retry messages to actual behavior.

For OoT, `ocarina-of-time/port/kit/platform/miyoo_menu.c` currently resolves `oot-pal-image-converter` and `oot-standard-symbols.tsv` in the app tools directory, and `oot_image_adapter.c` calls the converter with ROM and output paths. Add the equivalent port-specific verified download/install for `tools/OcarinaOfTimePAL/oot-pal-image-converter` and resolve that path from the resource root. Retain the current ROM/output arguments, `sha256sum` requirement, exit codes and app-local image output; keep the validated symbol map available and compatible with the guide IDs. The OoT converter does not implement Paper Mario's protocol or recipe check. Reuse an existing verified working converter and preserve all generated images. Neither converter is yet automatically downloaded by the current engine.

Test both download paths, rejection and reuse, and local generation with the respective verified ROM privately; then rebuild the affected ports and perform the appropriate hardware checks. No ROM or generated image belongs in a release. The current task does not change the engine or hardware. Catalog hashes alone do not authenticate the catalog. Existing unmanaged guide directories are deliberately protected and need explicit user handling.

## Publication gates

Clear publication rights for guide texts and converter sources, and verify third-party font and CA notices and provenance. Publish the exact guide, converter and shared-resource assets first; only then publish the catalog referencing their exact hashes and compatible engine builds. Confirm both ports can fetch and update their guide and install and reuse their converter before announcing support. No release, push or device installation was performed during preparation.
