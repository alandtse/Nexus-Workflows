## [1.7.2](https://github.com/alandtse/nexus-workflows/compare/v1.7.1...v1.7.2) (2026-12-14)


### Bug Fixes

* **changelog:** keep one link per commit ([#19](https://github.com/alandtse/nexus-workflows/issues/19)) ([07f943e](https://github.com/alandtse/nexus-workflows/commit/07f943ea6807b86bb594d467d95a17c5ea6b2066))

## [1.7.1](https://github.com/alandtse/nexus-workflows/compare/v1.7.0...v1.7.1) (2026-12-14)


### Bug Fixes

* distribute API key without a Nexus cookie ([#18](https://github.com/alandtse/nexus-workflows/issues/18)) ([945cc73](https://github.com/alandtse/nexus-workflows/commit/945cc73c51b9f498d001eccfd403a6efd4a5a67e))

# [1.7.0](https://github.com/alandtse/nexus-workflows/compare/v1.6.2...v1.7.0) (2026-09-21)


### Bug Fixes

* **changelog:** default to plain text ([#16](https://github.com/alandtse/nexus-workflows/issues/16)) ([e2231c4](https://github.com/alandtse/nexus-workflows/commit/e2231c45886627ce61d2b3ec415da587e1b715e4))


### Features

* shared release-nexus reusable for mod repos ([#15](https://github.com/alandtse/nexus-workflows/issues/15)) ([0c53c00](https://github.com/alandtse/nexus-workflows/commit/0c53c009e688ff37b1af2c6fc2a78d74bdcb2449))

## [1.6.2](https://github.com/alandtse/nexus-workflows/compare/v1.6.1...v1.6.2) (2026-07-31)


### Bug Fixes

* drop dead session-cookie refresh step ([#11](https://github.com/alandtse/nexus-workflows/issues/11)) ([1b3453b](https://github.com/alandtse/nexus-workflows/commit/1b3453b563cf520521682572f050ac292da414ee))

## [1.6.1](https://github.com/alandtse/nexus-workflows/compare/v1.6.0...v1.6.1) (2026-07-19)


### Bug Fixes

* decouple file and changelog existence checks ([#10](https://github.com/alandtse/nexus-workflows/issues/10)) ([ca73623](https://github.com/alandtse/nexus-workflows/commit/ca736232a808e39837945925ae92cba2fd54c587))

# [1.6.0](https://github.com/alandtse/nexus-workflows/compare/v1.5.2...v1.6.0) (2026-07-07)


### Features

* convert changelog BBCode ([#9](https://github.com/alandtse/nexus-workflows/issues/9)) ([f662f70](https://github.com/alandtse/nexus-workflows/commit/f662f7013950a83a6535100db417ad11c55c65bf))

## [1.5.2](https://github.com/alandtse/nexus-workflows/compare/v1.5.1...v1.5.2) (2026-07-06)


### Bug Fixes

* gate Nexus changelog repost on version-exists to prevent duplicate entries ([#8](https://github.com/alandtse/nexus-workflows/issues/8)) ([2b63b8e](https://github.com/alandtse/nexus-workflows/commit/2b63b8ea2ee1834b63c42f582759a9624221d1e2))

## [1.5.1](https://github.com/alandtse/nexus-workflows/compare/v1.5.0...v1.5.1) (2026-06-28)


### Bug Fixes

* persist refreshed Nexus cookie back to the source secret ([#7](https://github.com/alandtse/nexus-workflows/issues/7)) ([2162fd9](https://github.com/alandtse/nexus-workflows/commit/2162fd91180441086388694e5ff8de2fce8b44d7))

# [1.5.0](https://github.com/alandtse/nexus-workflows/compare/v1.4.1...v1.5.0) (2026-06-14)


### Features

* add official Nexus upload reusable workflow (optional files / file groups) ([#5](https://github.com/alandtse/nexus-workflows/issues/5)) ([07dbd58](https://github.com/alandtse/nexus-workflows/commit/07dbd58f8723bc8780450d8a472580229fe5e9ba))

## [1.4.1](https://github.com/alandtse/nexus-workflows/compare/v1.4.0...v1.4.1) (2026-06-10)


### Bug Fixes

* make Nexus changelog upload retriable ([#4](https://github.com/alandtse/nexus-workflows/issues/4)) ([26905e7](https://github.com/alandtse/nexus-workflows/commit/26905e7bd05bf0a2ec6488ce365527215cc71acf))

# [1.4.0](https://github.com/alandtse/nexus-workflows/compare/v1.3.0...v1.4.0) (2026-05-01)


### Features

* add GH_TOKEN_MAP for per-owner PAT routing to org repos ([370b4c8](https://github.com/alandtse/nexus-workflows/commit/370b4c81125d1a18d52a3481c8477743620945a9))

# [1.3.0](https://github.com/alandtse/nexus-workflows/compare/v1.2.1...v1.3.0) (2026-05-01)


### Features

* support multi-owner secret distribution via GH_TOKEN_MAP ([f9c2244](https://github.com/alandtse/nexus-workflows/commit/f9c22440da484b78d383594d37051e7fa1a874b0))

## [1.2.1](https://github.com/alandtse/nexus-workflows/compare/v1.2.0...v1.2.1) (2026-04-19)


### Bug Fixes

* stabilize Nexus discovery CI pipeline and Pester 5 verification ([721021a](https://github.com/alandtse/nexus-workflows/commit/721021aa456e66c53917798c79752464f60d6e60))

# [1.2.0](https://github.com/alandtse/nexus-workflows/compare/v1.1.0...v1.2.0) (2026-04-19)


### Features

* add Pester tests and CI/CD integration ([3d065ce](https://github.com/alandtse/nexus-workflows/commit/3d065ce37f1d0b35df79e4a65905a7d8dd6e7cfd))

# [1.1.0](https://github.com/alandtse/nexus-workflows/compare/v1.0.0...v1.1.0) (2026-04-19)


### Features

* improve repo discovery, visibility, and variable/secret support ([af5e313](https://github.com/alandtse/nexus-workflows/commit/af5e3134053b15977b58b5f6923fdd6db819d7ef))

# 1.0.0 (2026-02-07)


### Features

* initial release ([b2085e2](https://github.com/alandtse/nexus-workflows/commit/b2085e2868e6c939e1b1dd6b988faa28aebed802))
