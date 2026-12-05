![KACE — Klipper Automated Configuration Ecosystem](docs/assets/kace_banner.png)

# KACE

### Klipper Automated Configuration Ecosystem

**Guided printer configuration, firmware preparation and deployment for Klipper.**

[![KACE version 0.10.0-rc.1](https://img.shields.io/badge/KACE-0.10.0--rc.1-e88c30?style=flat-square)](VERSION)

**KACE 0.10.0-rc.1 is available for controlled bench testing.** The pinned installer below installs runtime `7cd66e7`. The published candidate `ac4c6b2` passed CI, including the full Klipper configuration sweep. First boot on the Pi, MCU verification and printer commissioning still require a physical test. Applying a fresh configuration replaces the active root and can discard previous calibration and includes. Verify an external backup before applying it. [Candidate CI](https://github.com/3D-uy/kace/actions/runs/45678607330)
[![Status: pre-release](https://img.shields.io/badge/status-pre--release-d29b32?style=flat-square)](#project-status)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?style=flat-square&logo=python&logoColor=white)](docs/en/INSTALLATION.md)
[![License: GPLv3](https://img.shields.io/badge/license-GPLv3-2d718f?style=flat-square)](LICENSE)
[![GitHub Actions: KACE CI](https://img.shields.io/github/actions/workflow/status/3D-uy/kace/ci.yml?branch=main&style=flat-square&label=tests&logo=githubactions&logoColor=white)](https://github.com/3D-uy/kace/actions/workflows/ci.yml)<br>
[![Host: Linux](https://img.shields.io/badge/host-Linux-454545?style=flat-square&logo=linux&logoColor=white)](docs/en/INSTALLATION.md)
[![Host: Raspberry Pi](https://img.shields.io/badge/host-Raspberry_Pi-A22846?style=flat-square&logo=raspberrypi&logoColor=white)](https://www.raspberrypi.com/software/)
[![For Klipper](https://img.shields.io/badge/for-Klipper-e88c30?style=flat-square)](https://www.klipper3d.org/)
[![API: Moonraker](https://img.shields.io/badge/API-Moonraker-5965a8?style=flat-square)](https://moonraker.readthedocs.io/en/latest/)
[![GitHub stars](https://img.shields.io/github/stars/3D-uy/kace?style=flat-square&logo=github&label=stars&color=e3b341)](https://github.com/3D-uy/kace)

🌐 [English](README.md) · [Español](docs/es/README.md) · [Português](docs/pt/README.md)

KACE guides you through your printer's hardware choices to generate and review a Klipper configuration.
Its terminal wizard prepares MCU firmware where supported and takes you through applying and verifying the installation.

[Quick start](#quick-start) · [Hardware support](#hardware-and-platforms) · [KACE Studio](#kace-studio) · [Documentation](#documentation)

<a id="what-kace-does"></a>

## ✨ What KACE does

| Capability | What you get |
| --- | --- |
| 🔌 **Select hardware** | Board/MCU selection, motors, probes, thermistors and fans. |
| 📄 **Generate configuration** | `printer.cfg` and applicable macros in `~/kace/`, built from reviewed profiles and your answers. |
| ⚙️ **Prepare firmware** | Builds for declared MCU targets, with the available delivery method and any required manual steps. |
| 🔎 **Review changes** | Review the new configuration and backups before publication; fresh installation does not merge old calibration or includes. |
| ✅ **Apply and verify** | Host deployment, activation checks and required firmware identity checks. |

<a id="a-look-at-the-wizard"></a>
<a id="guided-setup"></a>

## 🧙 Guided setup

The terminal wizard offers **English, Spanish and Portuguese**, with **Beginner** and **Advanced** modes.

The profile editor lets you **keep or invert each motor's rotation** relative to
its board/socket `dir_pin`, including independent Z motors and the extruder. The
no-profile route offers the same choice. It changes only the leading `!`, keeps
homing and geometry separate, and still requires physical direction checks.

Editor options occupy one terminal line, with short hints and full explanations
when opened. Motor directions are selected individually. The brief probe-polarity
guide keeps the existing menu; an unknown signal stays provisional for later checks.

Initial installations place the selected `macros.cfg` beside `printer.cfg`, with
its include near the top after Mainsail. Guided probe comments align beside their
parameters. Deferred Z calibration keeps a brief travel review and explicit physical
confirmation when needed. Activation failures show their observed cause; restart
verification allows the previous Klipper error to clear within the existing timeout.

In the current source, selection numbers and inline recommendations use light yellow and turquoise questions use normal weight. Catalogs show a numbered preview sized to the terminal, a visible result count, optional filtering over the complete catalog and Back/Quit; printer selection requires an explicit choice. Menus retain their continuous layout, boxed explanations and probe diagram, with text wrapping to the terminal width. Profile and probe reviews explain the displayed parameters. Homing choices reviewed in the profile are reused unless the automatic direction remains ambiguous. Back returns to an interactive step. The generated-configuration summary identifies application and installation verification as pending. Crowsnest reports observed service state in aligned columns; presence alone does not establish who installed it.

Board selection starts with exact-MCU candidates; searching other boards is explicit. Printer search asks for a name first, then numbers visible matches from one. Fresh installation reviews and validates the new tree, backs up existing files outside active includes and does not merge old SAVE_CONFIG, calibration or includes. Unrelated files are not deleted. Legacy reconciliation APIs retain their preservation contract, but are not the default guided installation policy.

Fresh installation excludes previous probe branches from the active generated tree. Omitted macros become an inert file, with original bytes retained in the backup. Validation applies to the complete new tree; its calibration must be reviewed for that configuration. Firmware and generated summaries keep aligned white values, normal turquoise headings and spacing between groups.

> **Hardware selection** → **Guided configuration** → **Check geometry**<br>
> → **Firmware steps** → **Generate Klipper config** → **Review** → **Apply** → **Verify**

Firmware steps depend on the selected supported target and workflow.

With probe-based Z homing, KACE checks that the probe's trigger offset lies inside
the Z travel limits before preparing firmware. An incompatible imported minimum
requires an explicit review; KACE does not silently change it or invent a measured
offset. The same review can accept a known custom-probe Z offset without changing
travel limits, after validation and confirmation. A conflicting provisional zero
offers preparation of a compatible minimum of zero after explicit physical-clearance
confirmation. Unknown calibration remains pending; cancelling preserves accepted values.
If firmware is already verified in an unfinished installation, run `kace`
and choose **Review Z minimum** to correct the saved minimum while preserving the
firmware evidence. Continue the configuration and verification steps afterward;
this edit does not complete the installation. See [recovery details](docs/DEVELOPMENT.md).

The multi-Z review compares mechanics and assigned sockets side by side (with wrapping on narrow terminals). Choose Confirm and continue, Edit additional motors, or Back explicitly. Confirmation keeps the choices in the wizard; it does not write the printer configuration.

<!-- Insert a real wizard/configuration-review screenshot here: docs/assets/kace-wizard.png.
     Include descriptive alt text and the captured KACE version. Do not use a mockup as a product screenshot. -->

Removable TMC drivers use reviewed socket wiring even when the profile example names another chip. Cross-model mapping requires explicit motor currents; see [scope and supported profiles](docs/TMC_SOCKET_MAPPING.md).

<a id="quick-start"></a>

## 🚀 Quick start

On an existing **Raspberry Pi or Linux printer host**, open a terminal or connect over SSH.
You need **Python 3.11+**, Git, Bash, Python's venv support and internet access.
The installer may request sudo for missing system dependencies and the `kace` command.

```bash
git clone https://github.com/3D-uy/KACE.git kace-source &&
cd kace-source &&
KACE_SOURCE_REF="$(git rev-parse HEAD)" bash install.sh
```

This installs the revision you just cloned into `~/kace/` and opens KACE.
Run `kace` to open it again. This path follows the repository's current default branch; use the verified option below for the fixed candidate.

After reviewing the changes, confirm application and activation, then follow the [hardware checks](docs/HARDWARE_TESTING.md) before printing.

Applying and verifying the configuration requires a working Klipper/Moonraker host.
For a fresh Pi, start with [KACE Studio](#kace-studio) or the [manual host preparation guide](docs/en/INSTALLATION.md).

<a id="verified-installation-pinned"></a>

### 🔒 Verified / pinned installation

For a fixed candidate with installer checksum verification, use the command below.
The downloaded installer must match the SHA-256 shown in the command before it runs.

<details>
<summary>Show the pinned installer command</summary>

Requires `curl` and `sha256sum`. Review the script before running it.

```bash
KACE_COMMIT='7cd66e7985632670adb0c52fdaf5ad9f1ee16f84'
KACE_INSTALL_SHA256='8321a6c9706e459dbcd8e6e29b7f8a847e2cac2c9ffd5401f6ffe268281da452'
installer=$(mktemp)
trap 'rm -f "$installer"' EXIT
curl -fsSLo "$installer" "https://raw.githubusercontent.com/3D-uy/KACE/${KACE_COMMIT}/install.sh" &&
printf '%s  %s\n' "$KACE_INSTALL_SHA256" "$installer" | sha256sum -c - &&
KACE_SOURCE_REF="$KACE_COMMIT" KACE_EXPECTED_COMMIT="$KACE_COMMIT" bash "$installer"
```

</details>

<a id="kace-studio"></a>

## 🖥️ KACE Studio

[KACE Studio](https://github.com/3D-uy/KACE-studio) is the companion desktop app for preparing a Raspberry Pi from **Windows 10/11**.

- Write a Pi image to SD/USB and configure hostname, account, network and SSH for first boot.
- Discover the Pi and connect through an SSH workspace.
- Browse and download files over SFTP, then continue KACE setup on the Pi.

**Studio prepares the host; KACE configures the printer.** Studio requires Microsoft Edge WebView2 Runtime and is also a prerelease.
See its [setup instructions](https://github.com/3D-uy/KACE-studio#quick-start) for installation and current image/platform choices.

<a id="hardware-and-platforms"></a>

## 🔌 Hardware and platforms

| Area | Current scope |
| --- | --- |
| KACE host | Raspberry Pi / Linux with Python 3.11+; configuration activation uses Klipper and Moonraker. |
| Printer configuration | Cartesian and CoreXY, a primary extruder and heated bed, with supported motor, probe and fan paths. |
| Desktop provisioning | KACE Studio on Windows 10/11; Pi model and OS choices are validated by Studio. |

The current [board contracts](data/board_contracts/v1/) declare firmware runtime paths for these exact targets:

| Board | MCU variant | Host connection |
| --- | --- | --- |
| BTT SKR Mini E3 v3.0 | STM32G0B1 | Native USB |
| BTT SKR v1.4 / v1.4 Turbo | LPC1768 / LPC1769, respectively | Native USB |
| BTT SKR Pico v1.0 | RP2040 | Native USB |
| Creality v4.2.7 | STM32F103 | USB serial bridge, MCU USART1 |
| MKS Robin Nano V3 | STM32F407 | Native USB |

These are implemented software paths, **not a list of physically certified printers**.
Board revision, MCU, wiring, bootloader and delivery method must match the selected target.
Other entries may be provisional, configuration-only or preparation-only; a searchable Klipper profile does not establish full support.
Check the [support scope](docs/en/SUPPORT_SCOPE.md) and [firmware delivery profiles](data/firmware_deployments.yaml) for the boundaries.

<a id="project-status"></a>

## 🧪 Project status

KACE is **pre-1.0**. See [VERSION](VERSION) for the source version, [CHANGELOG](CHANGELOG.md) for changes and [ROADMAP](ROADMAP.md) for pending work.

- Physical hardware validation is still pending; sensors, endstops, motion and heating need commissioning on your printer.
- Multiple extruders, IDEX/toolchangers and general migration of arbitrary Klipper profiles are outside the current scope.
- Guided active display generation is not yet available for a qualified board/display pair; see [display support](docs/en/DISPLAYS.md).
- Some remote configuration changes require manual application. KACE covers initial setup and unfinished resumes; it does not monitor later edits.

<a id="documentation"></a>

## 📚 Documentation

| Looking for… | Read |
| --- | --- |
| Host preparation, installation and running from source | [Installation guide](docs/en/INSTALLATION.md) |
| Configuration review, deployment, concurrent edits and recovery | [Deployment guide](docs/en/DEPLOYMENT.md) |
| Detailed hardware and feature boundaries | [Support scope](docs/en/SUPPORT_SCOPE.md) · [Displays](docs/en/DISPLAYS.md) |
| Physical checks before using the printer | [Hardware testing](docs/HARDWARE_TESTING.md) |
| Architecture, contracts, tests and firmware build environments | [Development guide](docs/DEVELOPMENT.md) |
| Pinned versions, checksums and release validation | [Release guide](docs/RELEASE.md) |
| Planned work and recent changes | [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md) |

<a id="development-and-contributing"></a>

## 🛠️ Development and contributing

Bug reports, documentation improvements and contributions to reviewed hardware support are welcome.
Start with the [development guide](docs/DEVELOPMENT.md) for the source map, environment and relevant tests.
For a bug report, include the KACE revision, host environment, exact board/MCU and reproduction steps, with credentials removed.

Follow the [code of conduct](CODE_OF_CONDUCT.md). Report vulnerabilities through the [security policy](SECURITY.md).

<a id="community--acknowledgements"></a>

## ❤️ Community & Acknowledgements

**Special thanks to the Klipper project and its community** for the firmware, configuration examples, documentation and shared knowledge that make KACE possible.

| Project | Its role in KACE |
| --- | --- |
| [<img src="https://www.klipper3d.org/img/klipper.svg" width="24" height="24" alt="">&nbsp;Klipper](https://www.klipper3d.org/) | The firmware and configuration system KACE targets; reviewed upstream profiles and source underpin configuration generation and MCU builds. |
| [<img src="https://moonraker.readthedocs.io/en/latest/assets/images/favicon.png" width="24" height="24" alt="">&nbsp;Moonraker](https://moonraker.readthedocs.io/en/latest/) | The host API used for configuration access, activation and printer/firmware state checks. |
| [<img src="https://docs.mainsail.xyz/assets/logo.svg" width="24" height="24" alt="">&nbsp;Mainsail](https://docs.mainsail.xyz/) &<br>[<img src="https://docs.mainsail.xyz/assets/logo.svg" width="24" height="24" alt="">&nbsp;MainsailOS](https://docs.mainsail.xyz/mainsailos/) | A dashboard offered by the bootstrap, plus a preconfigured image base used by Studio. |
| [<img src="https://raw.githubusercontent.com/fluidd-core/fluidd/7a75e4857282a24d733540ebf07cf6b1bc7717e9/public/img/icons/favicon-32x32.png" width="24" height="24" alt="">&nbsp;Fluidd](https://docs.fluidd.xyz/) | An alternative dashboard installed by the bootstrap when selected, including its client configuration. |
| [<img src="https://downloads.raspberrypi.com/raspios_armhf/Raspberry_Pi_OS_(32-bit).png" width="24" height="24" alt="">&nbsp;Raspberry&nbsp;Pi](https://www.raspberrypi.com/software/) | The host ecosystem, Raspberry Pi OS image options and Imager for manual host preparation. |
| [<picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/mainsail-crew/crowsnest/436042452f564f3d737e3b980a213f849a8a0562/.github/crowsnest-logo-darkmode.png"><img src="https://raw.githubusercontent.com/mainsail-crew/crowsnest/436042452f564f3d737e3b980a213f849a8a0562/.github/crowsnest-logo-lightmode.png" width="24" height="24" alt=""></picture>&nbsp;Crowsnest](https://docs.mainsail.xyz/crowsnest/) | Optional webcam streaming installed through the bootstrap. |

Report bugs and suggest improvements through [KACE issues](https://github.com/3D-uy/kace/issues).

**KACE is an independent project and is not officially affiliated with or endorsed by Klipper or any other project mentioned here.**

<a id="license"></a>

## 📜 License

KACE is open source under the [GNU GPL v3](LICENSE).

Source corrections: Moonraker redirects are rejected. See [development contracts](docs/DEVELOPMENT.md) for remote-operation and validation limits. The downloadable candidate is unchanged until a new release is prepared.

## Restart diagnostics

New bootstrap runs configure a persistent Linux journal with a 64 MiB budget, seven-day retention and 30-second synchronization. After an interrupted boot, use `journalctl -b -1`; records not flushed before a hard lock or power loss can still be missing. This does not diagnose or fix the cause of a host freeze.

Source update: on the printer host, choose Moonraker to install and verify the configuration, including a first installation without an active printer.cfg. Folder export does not activate Klipper. Optional SSH is offered only when its dependency is available; KACE never installs it at runtime.

Configuration-only generation and resume now ask you to confirm the exact generated printable area and configured travel, including when the installation checkpoint is older. This review cannot edit the checkpoint or frozen recovery files; cancel and use a separate reviewed generation flow to change geometry. The physical bed size remains unknown. These source changes still require candidate qualification.
