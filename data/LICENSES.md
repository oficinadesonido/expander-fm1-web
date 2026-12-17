# Licenses of the firmwares that ship with the Expander

Generated on 2026-12-17 with `firmware-cargador/catalogo/armar_licencias.py`, which reads GitHub with `gh`. The license in each row is the one declared by the source repo, checked against the `LICENSING.md` or `LICENSE` in its root when present.

## How each firmware is delivered

The Expander installs each firmware as its author published it: the content of the `.fwsc` (or its folder equivalent, `image.bin`) reaches the FM-1 unchanged. Each author publishes the source code of every version in their repository, and the links in the tables lead to the code of the exact version. This document says where to get that code. It ships with the device (`LICENSES.md` in internal memory and on the SD card) and with the Expander repository.

Each firmware keeps its own license and credits. FM-1 and M-VAVE are trademarks of their owners. The firmwares are independent and are not endorsed by M-VAVE.

## Official M-VAVE firmware

- **Official FM-1 firmware V15 (recovery)**, file `FM-1_015.fwsc` (SHA-256 `db1642b2b6fa5c2cccb11ffd13878068bb28601678d3644049f99dc40e7edb8a`).
- License: Apache-2.0. M-VAVE publishes it in `m-vave/fm1_open` and allows redistribution, including commercial use, as long as the Apache-2.0 license and the NOTICE are included. The file ships with those two texts (`LICENSE-Apache-2.0.txt`, `NOTICE.txt`) and with `THIRD_PARTY.md`.
- Exact origin: <https://github.com/m-vave/fm1_open/blob/b178ac43c25f010c60a878056fb5331fe693fd62/sdk/firmware/FM-1_015.fwsc>. Full terms: <https://github.com/m-vave/fm1_open/blob/main/THIRD_PARTY.md>.
- GitHub shows the `fm1_open` repo license as `NOASSERTION` because it combines several; the part that covers this file is in the section "Boot/update resources and recovery firmware" of `THIRD_PARTY.md`.
- It is used to go back to the official firmware before installing another one. V16 is not included, because `THIRD_PARTY.md` names only V15 under that license.

## Preloaded in internal memory

| Firmware | License | Repository | Exact version | License files | Notes |
|---|---|---|---|---|---|
| SLOOP 2.8.5 | GPL-3.0 | [isod89/sloop-fm1](https://github.com/isod89/sloop-fm1) | [release](https://github.com/isod89/sloop-fm1/releases/tag/v2.8.5) · [source code](https://github.com/isod89/sloop-fm1/archive/refs/tags/v2.8.5.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` | its LICENSING.md says the Hügelton Sample Pack is all rights reserved; SLOOP does not include it (CC0 kit) |
| JIANT FM V10.9.07 | GPL-3.0 | [juanjiant-bit/JIANT](https://github.com/juanjiant-bit/JIANT) | [release](https://github.com/juanjiant-bit/JIANT/commit/545a25b6) · [source code](https://github.com/juanjiant-bit/JIANT/tree/545a25b6) | `LICENSE`, `LICENSES`, `LICENSING.md` | fork of Felucca; the version is identified by commit 545a25b6 |
| Skiff 2.7.2 | GPL-3.0 | [illuminus5/skiff](https://github.com/illuminus5/skiff) | [release](https://github.com/illuminus5/skiff/releases/tag/v2.7.2) · [source code](https://github.com/illuminus5/skiff/archive/refs/tags/v2.7.2.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` | fork of Felucca 1.1.5; same third-party parts; its own samples are GPL-3.0-only |
| Felucca 1.8.5 | GPL-3.0 | [hugelton/Felucca](https://github.com/hugelton/Felucca) | [release](https://github.com/hugelton/Felucca/releases/tag/v1.8.5) · [source code](https://github.com/hugelton/Felucca/releases/download/v1.8.5/felucca-1.8.5-source.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` | the release includes the complete source code (with submodules); MIT parts (engines, DaisySP, Rings), Apache-2.0 (msfa) and MPL-2.0 (felucca-bsp); the whole is GPL-3.0-only |
| AMB-1 1.3.3 | MPL-2.0 | [charlesvestal/fm1-amb](https://github.com/charlesvestal/fm1-amb) | [release](https://github.com/charlesvestal/fm1-amb/releases/tag/v1.3.3) · [source code](https://github.com/charlesvestal/fm1-amb/archive/refs/tags/v1.3.3.tar.gz) | `LICENSE`, `LICENSING.md` | MPL-2.0 file by file; versions 0.9 and earlier were GPL-3.0 |

## SD card catalog

| Firmware | License | Repository | Exact version | License files | Notes |
|---|---|---|---|---|---|
| Felucca 1.7.0 | GPL-3.0 | [hugelton/Felucca](https://github.com/hugelton/Felucca) | [release](https://github.com/hugelton/Felucca/releases/tag/v1.7.0) · [source code](https://github.com/hugelton/Felucca/releases/download/v1.7.0/felucca-1.7.0-source.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` | the release includes the complete source code (with submodules) |
| SLOOP 2.8.4 | GPL-3.0 | [isod89/sloop-fm1](https://github.com/isod89/sloop-fm1) | [release](https://github.com/isod89/sloop-fm1/releases/tag/v2.8.4) · [source code](https://github.com/isod89/sloop-fm1/archive/refs/tags/v2.8.4.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| X0X 1.2.0 | GPL-3.0 | [charlesvestal/fm1-x0x](https://github.com/charlesvestal/fm1-x0x) | [release](https://github.com/charlesvestal/fm1-x0x/releases/tag/v1.2.0) · [source code](https://github.com/charlesvestal/fm1-x0x/archive/refs/tags/v1.2.0.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| X0X-RMX 1.1.0 | GPL-3.0 | [Mr-Roboto/fm1-x0x-rmx](https://github.com/Mr-Roboto/fm1-x0x-rmx) | [release](https://github.com/Mr-Roboto/fm1-x0x-rmx/releases/tag/v1.1.0) · [source code](https://github.com/Mr-Roboto/fm1-x0x-rmx/releases/download/v1.1.0/x0x-rmx-1.1.0-rfm1-source.tar.gz) | `LICENSE`, `LICENSING.md` | the release includes the complete source code (with submodules) |
| CTL-1 1.0 | MPL-2.0 | [charlesvestal/fm1-ctl](https://github.com/charlesvestal/fm1-ctl) | [release](https://github.com/charlesvestal/fm1-ctl/releases/tag/v1.0) · [source code](https://github.com/charlesvestal/fm1-ctl/archive/refs/tags/v1.0.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| AMB-1 1.3 | MPL-2.0 | [charlesvestal/fm1-amb](https://github.com/charlesvestal/fm1-amb) | [release](https://github.com/charlesvestal/fm1-amb/releases/tag/v1.3) · [source code](https://github.com/charlesvestal/fm1-amb/archive/refs/tags/v1.3.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| DUB-1 1.4.3 | GPL-3.0 | [sbegueria/fm1-dub](https://github.com/sbegueria/fm1-dub) | [release](https://github.com/sbegueria/fm1-dub/releases/tag/v1.4.3) · [source code](https://github.com/sbegueria/fm1-dub/archive/refs/tags/v1.4.3.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| Niagara Drift 0.2 | GPL-3.0 | [evanyerburgh/niagara-drift](https://github.com/evanyerburgh/niagara-drift) | [release](https://github.com/evanyerburgh/niagara-drift/releases/tag/v0.2) · [source code](https://github.com/evanyerburgh/niagara-drift/archive/refs/tags/v0.2.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| Clipper 1.3 | GPL-3.0 | [isod89/clipper-fm1](https://github.com/isod89/clipper-fm1) | [release](https://github.com/isod89/clipper-fm1/releases/tag/v1.3) · [source code](https://github.com/isod89/clipper-fm1/archive/refs/tags/v1.3.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| Skiff 2.1.1 | GPL-3.0 | [illuminus5/skiff](https://github.com/illuminus5/skiff) | [release](https://github.com/illuminus5/skiff/releases/tag/v2.1.1) · [source code](https://github.com/illuminus5/skiff/archive/refs/tags/v2.1.1.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| Melodee 1.6rc8 | GPL-3.0 | [keremimo/melodee](https://github.com/keremimo/melodee) | [release](https://github.com/keremimo/melodee/releases/tag/v1.6.0-rc.8) · [source code](https://github.com/keremimo/melodee/archive/refs/tags/v1.6.0-rc.8.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| Hortator 0.26 | GPL-3.0 | [DeadActive/hortator](https://github.com/DeadActive/hortator) | [release](https://github.com/DeadActive/hortator/releases/tag/drum-v0.26.0) · [source code](https://github.com/DeadActive/hortator/archive/refs/tags/drum-v0.26.0.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| LOOM-8 0.12.1 | MPL-2.0 | [charlesvestal/fm1-loom](https://github.com/charlesvestal/fm1-loom) | [release](https://github.com/charlesvestal/fm1-loom/releases/tag/v0.12.1) · [source code](https://github.com/charlesvestal/fm1-loom/archive/refs/tags/v0.12.1.tar.gz) | `COPYING`, `LICENSE`, `LICENSING.md` |  |
| Polly 0.6 | GPL-3.0 | [charlesvestal/fm1-polly](https://github.com/charlesvestal/fm1-polly) | [release](https://github.com/charlesvestal/fm1-polly/releases/tag/v0.6) · [source code](https://github.com/charlesvestal/fm1-polly/archive/refs/tags/v0.6.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| FoMni 0.4 | GPL-3.0 | [charlesvestal/fm1-fomni](https://github.com/charlesvestal/fm1-fomni) | [release](https://github.com/charlesvestal/fm1-fomni/releases/tag/v0.4) · [source code](https://github.com/charlesvestal/fm1-fomni/archive/refs/tags/v0.4.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| CS-1 0.3.2 | GPL-3.0 | [twochannels/CS-1](https://github.com/twochannels/CS-1) | [release](https://github.com/twochannels/CS-1/releases/tag/v0.3.2) · [source code](https://github.com/twochannels/CS-1/archive/refs/tags/v0.3.2.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| FM-106 beta7 | GPL-3.0 | [PatttF/fm-106](https://github.com/PatttF/fm-106) | [release](https://github.com/PatttF/fm-106/releases/tag/beta7) · [source code](https://github.com/PatttF/fm-106/archive/refs/tags/beta7.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| FMini-1 1.14.3 | GPL-3.0 | [ruppert/fmini-1](https://github.com/ruppert/fmini-1) | [release](https://github.com/ruppert/fmini-1/releases/tag/v1.14.3) · [source code](https://github.com/ruppert/fmini-1/archive/refs/tags/v1.14.3.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| Mocky 0.9.1 | GPL-3.0 | [charlesvestal/fm1-mocky](https://github.com/charlesvestal/fm1-mocky) | [release](https://github.com/charlesvestal/fm1-mocky/releases/tag/v0.9.1) · [source code](https://github.com/charlesvestal/fm1-mocky/archive/refs/tags/v0.9.1.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| BEETLE 1.8 | GPL-3.0 | [SikkenWorks/BEETLE](https://github.com/SikkenWorks/BEETLE) | [release](https://github.com/SikkenWorks/BEETLE/releases/tag/V1.8) · [source code](https://github.com/SikkenWorks/BEETLE/archive/refs/tags/V1.8.tar.gz) | `LICENSE`, `LICENSES` |  |
| ETCH 1.88 | GPL-3.0 | [SikkenWorks/ETCH](https://github.com/SikkenWorks/ETCH) | [release](https://github.com/SikkenWorks/ETCH/releases/tag/V1.88) · [source code](https://github.com/SikkenWorks/ETCH/archive/refs/tags/V1.88.tar.gz) | `LICENSE`, `LICENSES` |  |
| KARMA 3.0.3 | GPL-3.0 | [eatyourgreensstudio-dotcom/karma-fm1](https://github.com/eatyourgreensstudio-dotcom/karma-fm1) | [release](https://github.com/eatyourgreensstudio-dotcom/karma-fm1/releases/tag/v3.0.3) · [source code](https://github.com/eatyourgreensstudio-dotcom/karma-fm1/archive/refs/tags/v3.0.3.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| sloopDX 4.0 | GPL-3.0 | [zvenson/dxsloop](https://github.com/zvenson/dxsloop) | [release](https://github.com/zvenson/dxsloop/releases/tag/v4.0) · [source code](https://github.com/zvenson/dxsloop/archive/refs/tags/v4.0.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| OberVave 3.3 | GPL-3.0 | [zvenson/obervave](https://github.com/zvenson/obervave) | [release](https://github.com/zvenson/obervave/releases/tag/v3.3) · [source code](https://github.com/zvenson/obervave/archive/refs/tags/v3.3.tar.gz) | `LICENSE`, `LICENSES`, `LICENSING.md` |  |
| SID-1 1.0.0 | GPL-3.0 | [putchdev/sid-1](https://github.com/putchdev/sid-1) | [release](https://github.com/putchdev/sid-1/releases/tag/v1.0.0) · [source code](https://github.com/putchdev/sid-1/archive/refs/tags/v1.0.0.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| Chipbox 1.4.0 | GPL-3.0 | [pbarilla/chipbox](https://github.com/pbarilla/chipbox) | [release](https://github.com/pbarilla/chipbox/releases/tag/v1.4.0-helpfulharold) · [source code](https://github.com/pbarilla/chipbox/archive/refs/tags/v1.4.0-helpfulharold.tar.gz) | `LICENSE`, `LICENSING.md` |  |
| J6 1.4.0 | MPL-2.0 | [JackieAlacrity2373/fm1-j6](https://github.com/JackieAlacrity2373/fm1-j6) | [release](https://github.com/JackieAlacrity2373/fm1-j6/releases/tag/v1.4.0) · [source code](https://github.com/JackieAlacrity2373/fm1-j6/archive/refs/tags/v1.4.0.tar.gz) | `LICENSE`, `LICENSES` |  |
| NACHTFAHRT 1.0.0 | GPL-3.0 | [FartyPants/fm1-nachtfahrt](https://github.com/FartyPants/fm1-nachtfahrt) | [release](https://github.com/FartyPants/fm1-nachtfahrt/releases/tag/v1.0.0) · [source code](https://github.com/FartyPants/fm1-nachtfahrt/archive/refs/tags/v1.0.0.tar.gz) | `LICENSE`, `LICENSING.md` |  |

## Expander software

- USB host stack (`firmware-cargador/cargador/src/idfusb`): Espressif Systems, Apache-2.0.
- Flash loader for download mode (`mflr_loader.h`): m-bootloader v2.3 by Julius Vitkauskas, MIT.
- Libraries: U8g2 (BSD-2-Clause); the license of each one is in its repository.

