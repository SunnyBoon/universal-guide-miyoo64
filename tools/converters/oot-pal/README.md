# OoT PAL image converter

Source from the M3 converter reference. It checks the expected PAL ROM SHA-256 before deriving optional images; no ROM or derived image is stored here. An ARM/QEMU comparison using the canonical PAL ROM confirmed that `heart-tile.bmp`, `skulltula-tile.bmp` and `world-map.bmp` match byte for byte the M3.6b packaged converter output. Existing images are not replaced. Converter binary reproducibility itself has not been established.
