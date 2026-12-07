# Paper Mario PAL ROM-image converter

The historical G3.12 source had SHA-256 `7ad62d47f6a204ddcc5fab03dbc5c6e23c52f07984c49fb5911bfa29cb74bfa1`. The current source adds the configurable common root and has SHA-256 `3fb975292ad67989d943b2c92e73a52ebc7f70d408a2c6a19bf1cefab7d5022b`. The binary from the validated FinalTest resource archive has SHA-256 `808fccdc9edf36f21b5f5a4d56d68e228d6642ea9658fa0e58c65411bd968bda`; the older fixed-path binary is different.

From this directory, run `make` inside the existing `pm64hh:decomp` image with its `/opt/miyoomini-toolchain` mounted or present. Override `OUT` to direct the result to a separate build directory. The established flags include `-ffp-contract=off`; no OpenSSL is used. The tool requires ARM hard-float `libc.so.6` and `libm.so.6` and the applicable loader from the target system.

The tool supports `--protocol-paper-mario-pal-v1`, `--check-central-recipe` and `--central <rom-path>`. The latter targets only the existing central Paper Mario standard guide and validates its exact recipe. Existing valid images are retained; optional ROM images remain outside the guide ZIP. It is not a generic converter for other games. Before installing over an existing central tool, compare versions and hashes, preserve the existing file, and verify compatibility; do not overwrite it silently. The ROM is never included in either package.

The original repository's licence text is preserved separately in `tools/LICENSE.miyoo64`. Its stated scope applies; the precise rights and provenance of the converter and guide data require review before publication.

## Configurable Universal Guide root

The current converter uses `GUIDE_RESOURCE_ROOT` to locate `guides/PaperMarioPAL/standard`, verifies the same pinned recipe, and retains existing valid images. The caller must set an absolute canonical resource root. Both productive and isolated installations use this protocol; the old published binary retains its historical fixed path and cannot be substituted. Build the updated source for the test resource package; do not overwrite an existing converter automatically.
