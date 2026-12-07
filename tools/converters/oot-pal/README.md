# OoT PAL image converter

Source from the M3 converter reference. It checks the expected PAL ROM SHA-256 before deriving optional images; no ROM or derived image is stored here. An ARM/QEMU comparison using the canonical PAL ROM confirmed that `heart-tile.bmp`, `skulltula-tile.bmp` and `world-map.bmp` match byte for byte the M3.6b packaged converter output. Existing images are not replaced. Converter binary reproducibility itself has not been established.

The binary from the FinalTest OoT app archive has SHA-256 `2daa9b1988f13ea3c6b21ab9f895a05128c96f83a4ca93110bd7a1a9bc57f081`. The candidate archive places it under `tools/OcarinaOfTimePAL/`; Experimental engine commit `36438fe8` uses the common-root path; the app-local symbol map and image output remain in use. Offline installation and image generation were tested, while HTTPS and the new integration remain to be tested on hardware. The converter requires `sha256sum` and takes ROM and output-directory arguments.
