# CHANGELOG

## 2026-12-13

All 320 object judgments are exported, including in browser preview. The 256 distinct photographs selected from Set 1 retain their aspect ratio within a 10 by 10 degree box. The browser waits for decoding before the study block. The three configured test keys determine correct responses, LDI and REC. Study judgments are unscored. Missed test responses remain uncategorized and count in the denominator for their condition. Mean RT excludes misses and is missing without responses. The exported image_path is relative to the task root. QA and scripted simulation each use 10 trials, sampler simulation uses 15.

## [0.1.0] - 2026-07-27

### Added

- Implemented the classic two-phase, three-choice Mnemonic Similarity Task.
- Imported the official Stark Lab Set 1 paired object photographs and lure-bin metadata.
- Added deterministic paired study/test scheduling with disjoint target, lure, and foil identities.
- Added LDI and corrected-recognition summaries, triggers, QA, scripted simulation, and sampler simulation profiles.
- Added literature, parameter, stimulus, logic, and asset-provenance audits.

### Changed

- None.

### Fixed

- Corrected sampler metadata and nested simulation-responder configuration.
