# Release preparation 0.2.0

The 2026-12-06 readiness report remains historical evidence. Paper Mario and OoT guide data were confirmed on hardware; OOT-GUIDE-002 passed 11/11 according to the hardware report. The local v0.2.0 catalog describes candidate assets, not an already published release. Asset URLs must be live before the catalog is made public.

## Engine integration and validation

Experimental commit `36438fe8c6c4a155edacda625200eafddd1d5c35` implements both converters through the existing catalog backend. It verifies port, protocol, size, archive and binary hashes, extracts only the expected path and installs under `GUIDE_RESOURCE_ROOT/tools/`. Existing compatible tools are reused; unknown files are not silently replaced. Paper Mario also checks its protocol and pinned recipe. OoT uses its ROM/output arguments and `sha256sum`; the symbol map and image output remain app-local. The converters are technically different and do not share a protocol.

Offline tests used the actual prepared v0.2.0 archives, a local file catalog, private PAL ROMs and the ARM extractor/converters under QEMU. Both ports installed and reused their converter; Paper Mario produced 72 images and OoT three, retained on repetition. Wrong port, missing download and bad archive hash were rejected; sample progress and settings were preserved. The OoT PAL binary was rebuilt incrementally and its recipe round trip passed. Paper Mario's test app reuses its hardware-validated game binary with new scripts and extractor. These tests do not establish real HTTPS or hardware behavior. Experimental's `docs/universal-guide/converter-0.2.0-test.md` records test candidates and the hardware checklist; no hardware installation was performed.

The new engine must reach the actual distributed builds for both ports. Test download, image generation, retry and reuse on hardware, including real HTTPS once the exact assets are available. The catalog hash binds each archive to catalog metadata; it does not authenticate the catalog independently of HTTPS and catalog control. Existing unmanaged guide directories are deliberately protected and require explicit user handling.

## Artifact and publication gates

[PROVENANCE-0.2.0.md](PROVENANCE-0.2.0.md) records component evidence and unresolved owner decisions. All five existing archives match their prepared hashes; all four catalog-bound archives match their declared size and SHA-256. Their technical structure is compatible with the offline test. The font and CA notices are included in the shared resources ZIP. The converter ZIPs each contain only their ARM executable and no licence notice; source or notice obligations must be resolved and fulfilled if applicable before publishing them. Guide texts, translations, converter sources and the Paper Mario recipe still need the identified rights/provenance decisions. No finding establishes that the five bytestrings can all be published unconditionally; no archive was modified.

After rights and required notices are settled, release exact verified assets first, then the catalog, and supply compatible engine builds. Confirm both ports on hardware and test actual HTTPS; do not describe the offline simulation as a hardware download. No release, push or device installation was performed during this documentation update.

## Lizenzstand nach Bestätigung des Projektinhabers

Die eigenen Guide-Daten, Übersetzungen, Konverter und Tools sind gemäß Bestätigung des Projektinhabers unter `LICENSE` (MIT) gestellt; die Bestätigungen und die Rezept- und CA-Befunde stehen in `PROVENANCE-0.2.0.md`. Frühere Aussagen oben über ungeklärte Urheberschaft eigener Texte und Konverter sind dadurch überholt. Die MIT-Datei ist noch nicht in den vier Guide- und Konverterarchiven enthalten: der bestehende Geräteextraktor würde zusätzliche Dateien ablehnen. Die rechtlich ausreichende Beigabe bei Verteilung der einzelnen Archive ist vor Veröffentlichung verbindlich festzulegen. Das CA-Bundle bleibt unverändert; die aus den vorhandenen Debian-/Mozilla-Hinweisen folgenden konkreten Pflichten sind nicht vollständig nachgewiesen. Der echte HTTPS-Hardwaretest bleibt offen.

## Release procedure, after explicit owner approval

Run in the data repository with `gh` authenticated and the remote verified. This is a plan only; none of these commands was run. The separate `LICENSE` asset and release text accompany each individual guide/converter download. Ensure recipients also install the shared resource ZIP, without overwriting existing state.

```sh
git tag v0.2.0
git push origin refs/tags/v0.2.0
gh release create v0.2.0 dist/paper-mario-pal-standard-0.2.0.zip dist/ocarina-of-time-pal-standard-0.2.0.zip dist/paper-mario-pal-converter-0.2.0-arm32.zip dist/ocarina-of-time-pal-converter-0.2.0-arm32.zip dist/universal-guide-resources-0.2.0-mozilla.zip LICENSE --title 'UniversalGuide v0.2.0' --notes 'Each guide and converter download is accompanied by the complete MIT LICENSE asset. Install the shared resources package; third-party notices are included there.'
```

Download all six assets from their actual release URLs and compare byte counts and SHA-256 with the local files and `catalog.json`; do not publish the catalog until every comparison passes. Then publish the reviewed branch (`git push origin main`) and fetch `https://raw.githubusercontent.com/SunnyBoon/universal-guide-miyoo64/main/catalog.json` over HTTPS to verify the exact published metadata. The resource ZIP is not a catalog entry. Preserve existing settings, progress, guides and images during installation; copy missing shared files only.

For hardware, use the two `*HTTPSTest.zip` candidates in Experimental `.release-artifacts/guide-converter-0.2.0/`, with shared `UniversalGuideFinalTest` resources. Back up existing test data and set aside existing test converters and generated images to exercise first installation. Start each app, open the guide, use SELECT then Y, check the installed port-specific converter and generated images, and repeat to check reuse. Test guide catalog download and update for each port; compare progress/settings before and after. Confirm Wi-Fi, clock, CA validation, failure on network errors and actual HTTPS downloads. These candidates use the public catalog; they cannot perform this test until the assets and catalog are available. No hardware installation has been performed.

## Pinned CA replacement

The final shared resource ZIP uses curl’s Mozilla bundle dated 2026-12-03 (bundle SHA-256 `e356a5219f234da64b8589947e3a6f1ed9fc0906358c8d354d804bf3c0ff2f12`). It contains the complete MPL-2.0 text and source/copyright notice. The final ZIP is 177503 bytes, SHA-256 `fe9273fa40e1179791b5158bbfb67e8885c1e692cafa7a044db4a42c210d06a0`. Direct host HTTPS requests to github.com and raw.githubusercontent.com passed using this bundle and certificate verification, with proxies disabled. Hardware TLS remains untested. Earlier historical-CA uncertainty above is superseded by this replacement. Preserve user data; explicitly back up and replace the old CA file when updating an existing installation.
