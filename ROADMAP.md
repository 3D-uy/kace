# KACE — Roadmap

🌐 [English](ROADMAP.md) · [Español](docs/es/ROADMAP.md) · [Português](docs/pt/ROADMAP.md)

Priorities for this source tree, not release dates or a claim of completed qualification. Release documents remain authoritative for gates; this roadmap does not change versions, hashes, firmware targets or pins.

## 📍 Available in source

Guided configuration, reviewed publication, durable recovery, firmware identity checks and layered automated validation exist. Their supported boundaries are documented in [Support scope](docs/en/SUPPORT_SCOPE.md). Source behavior must be distinguished from the immutable distributed candidate.

Reviewed removable TMC socket mapping covers ten exact source profiles; cross-model electrical settings still require user review. See [mapping scope](docs/TMC_SOCKET_MAPPING.md).

Probe Z geometry is reviewed before firmware preparation; unfinished workflows
with verified firmware can review their saved Z minimum or a known custom-probe
offset without discarding that evidence. Qualification must still exercise the early rejection, cancellation,
saved correction and full activation/verification on the exact candidate; these
checks do not calibrate the probe or complete an installation by themselves.

## Source remediation status — 2026-11-25

Fresh installation, durable receipts, recoverable runtime publication, explicit printable-area confirmation and force_move disabled by default are now implemented in this working tree. The software screen describes the new configuration; the probe instruction already passes local presentation checks. The items below retain their qualification order and historical rationale, not a claim that these source changes are still absent. Physical bed dimensions are unknown; usable coordinates need external evidence and operator confirmation.

On November 25 the published KACE runtime, installer and bootstrap were verified against Studio’s contract. Both candidate CI runs passed. The remaining bench checks include Pi 3B measurements, the Up arrow in a real terminal, MCU reset diagnosis and the full physical installation. Stop legacy launchers and direct Python sessions before a controlled update because they do not acquire the runtime-update lock. [KACE CI](https://github.com/3D-uy/kace/actions/runs/45678607330) · [Studio CI](https://github.com/3D-uy/KACE-studio/actions/runs/45675094914)

## 🧭 Priorities

Pending UX improvement: reorganize the profile review's build volume, printable
area, nozzle travel and homing reference into a compact summary with optional
details. Clarify nominal versus printable dimensions and configured versus
measured positions; preserve geometry calculations, translations and navigation.

Pending investigation: Up-arrow produces a literal escape sequence in the KACE
session currently in use. Identify the running runtime and terminal path, then
verify in-session history recall; source-level readline support alone does not
establish that the deployed session uses it.

Pending probe-review presentation: keep the provisional Z value highlighted,
but render the calibration instruction in white on one line when terminal width
permits, with readable wrapping on narrower terminals. Preserve EN/ES/PT.

Pending software-screen UX review: clarify that Mainsail/Fluidd selection concerns
the new configuration, not web interface installation. Simplify help and remove
choices promising preservation of old installation includes. Validate dependencies
selected by the new configuration.

Implemented installation policy: KACE performs fresh installations.
Inform users when printer.cfg or macros.cfg exists and replace it with the new
files; do not merge old SAVE_CONFIG, calibration, macros or includes. This supersedes
the proposed PID-preserving resolution of the observed watermark/PID conflict
on the Pi (READY_TO_DEPLOY). Prepare and validate the new tree first, back up old
files outside active includes, and publish through the existing recoverable
transaction. If macros are omitted, retire old macros.cfg and its active references.
Do not indiscriminately delete the configuration directory. Separately investigate
Klipper's observed MCU communication shutdown; its cause remains unverified.

Implementation order, one item at a time:
1. Fresh installation and recovery, including resume and the separate configuration
   flow; test old files, SAVE_CONFIG, broken includes, omitted macros and interruption.
   Retain new-tree validation and the existing publication approval.
2. Diagnose MCU communication before final hardware validation.
3. Verify/fix Up-arrow history in the actual Studio/Pi session.
4. Finish reviewing deferred calibration: local changes already remove the second
   compatible-minimum confirmation; full regression review, delivery and Pi checks
   remain pending. This is not physical calibration.
5. Render the probe review's PROBE_CALIBRATE instruction in white.
6. Simplify Mainsail/Fluidd presentation for fresh installation.
7. Reorganize volume, geometry and thermistors into summary and optional details.
8. Align EN/ES/PT messages, verify source/packaged Studio and installed KACE, and
   exercise the full flow without inferring completion from reconnection.

This plan is not immediate execution: implement each item when the user requests
it. The current diagnosis did not change Pi configuration files.

The source includes unified board recommendations, yellow selection numbers, interactive Back navigation and reuse of reviewed homing directions. The continuous questionnaire preserves boxed explanations, the probe diagram and full profile review; catalogs show a bounded preview and optional filtering over all entries without paging. The generated summary keeps application and verification pending. Crowsnest reports files and service state separately. Validate these flows, including probe-range cancellation and correction, on the actual Pi and exact distributed candidate; source regressions do not establish physical qualification.

| Priority | Required result | Reference |
| --- | --- | --- |
| 1 · Source validation | Reconcile the complete source suite, pinned Klipper loads and reviewed scenario gate against the final tree; retain failures and skips with causes. | [Testing](docs/DEVELOPMENT.md) |
| 2 · Controlled qualification | Record exact board/MCU, storage, firmware delivery, activation, recovery and physical commissioning evidence. Parser acceptance is insufficient. | [Hardware testing](docs/HARDWARE_TESTING.md) |
| 3 · Release alignment | In a separately authorized release, align committed runtime, installer and bootstrap identities, then validate the Studio pair. Do not publish while required evidence is missing. | [Release](docs/RELEASE.md) |
| 4 · Maintenance | Keep EN/ES/PT entry points aligned; add narrow regressions for demonstrated defects and reviewed support, preserving safety contracts. | [Contributing](docs/DEVELOPMENT.md) |

## Scope boundaries

New host platforms, arbitrary upstream-profile migration, multiple extruders and post-installation management require separate design and evidence. They are not promised by catalog visibility. Geometry already separates printable and reachable areas; this does not imply IDEX/toolchanger support.

[Back to README](README.md)
