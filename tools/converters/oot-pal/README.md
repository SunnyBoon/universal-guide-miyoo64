# OoT PAL image converter

Source from the M3 converter reference. It checks the expected PAL ROM SHA-256 before deriving optional images; no ROM or derived image is stored here. An ARM/QEMU comparison using the canonical PAL ROM confirmed that `heart-tile.bmp`, `skulltula-tile.bmp` and `world-map.bmp` match byte for byte the M3.6b packaged converter output. Existing images are not replaced. Converter binary reproducibility itself has not been established.

The binary from the FinalTest OoT app archive has SHA-256 `2daa9b1988f13ea3c6b21ab9f895a05128c96f83a4ca93110bd7a1a9bc57f081`. The candidate archive places it under `tools/OcarinaOfTimePAL/`; the existing engine still uses the app-local path and requires the integration described in the release preparation notes. The converter requires `sha256sum` and takes ROM and output-directory arguments.
