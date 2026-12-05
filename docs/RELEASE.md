# KACE release engineering guide

KACE `0.10.0-rc.1` is available on `candidate/e2e-2026-11-25` for controlled hardware qualification. The published installer and runtime use `7cd66e7`, the bootstrap uses `d3a980e`, and the tested KACE branch head is `ac4c6b2`. Studio `05c2118` pins and verifies these inputs. Both candidate CI runs passed. Physical qualification and a tagged GitHub Release remain pending. [KACE CI](https://github.com/3D-uy/kace/actions/runs/45678607330) · [Studio CI](https://github.com/3D-uy/KACE-studio/actions/runs/45675094914) · [Hardware qualification](HARDWARE_TESTING.md)

## Version source

`VERSION` is the project version source. `kace.py` reads it at runtime. A release commit must update `VERSION` and `CHANGELOG.md` together; ordinary maintenance work must not change either value unnecessarily.

KACE uses semantic versioning:

- Major: incompatible schema, workflow, installation, or generated-output contract.
- Minor: backward-compatible capability or supported hardware family.
- Patch: backward-compatible correction or documentation-only release.

Use an explicit prerelease suffix (for example `-rc.1`) when physical qualification
is still pending. Publish the validation gaps with the candidate; do not describe
unexecuted CI, firmware builds or hardware checks as passed.

## Pre-release gates

Prepare clean pinned Klipper sources as described in [Testing](DEVELOPMENT.md),
then run complete source validation with a fresh scenario output directory:

```bash
python -m pytest tests --ignore=tests/results -q -rs
python tests/run_tests.py --verbose
python tests/run_tests.py --yaml-check
python -m tests.sweep.scenario_contract --artifacts tests/results/reviewed-scenarios
python tests/matrix/run_matrix.py --profile full
```

The reviewed-scenario gate retains raw sweep failures and proves supported loads,
concrete boundaries and required input separately. See the [sweep contract](../tests/sweep/README.md);
raw failures are not relabeled as passes.

Confirm the containerized MCU build job passes, review all matrix JSON/Markdown results, and verify there are no `KACE_ERROR`, `KLIPPER_ERROR`, or `INFRA_ERROR` results. Expected safe rejections are not passes and must match the intended unsupported combinations.

Automated validation does not replace documented physical qualification on representative supported hardware.

## Cross-repository publishing order

KACE must be published before KACE Studio:

1. Commit runtime fixes, tests and version metadata. This immutable runtime commit
   is `candidate_ref` and `installer_ref` in Studio's `release-contract.json`.
2. Hash `install.sh` from that commit's Git bytes. Update bootstrap and every public
   installer example to that commit/hash pair, then commit the bootstrap separately.
   A bootstrap cannot embed the hash of its own commit.
3. Publish KACE's commits; record the second commit as Studio's `bootstrap_ref` and
   calculate `bootstrap_sha256` from that commit's exact bytes.
4. Synchronize Studio's bootstrap and required-runtime-file hashes. Verify the
   local committed candidate, remote installer, every required remote runtime file
   and bootstrap before changing `runtime_status` from `pending_commit` to `pinned`.
5. Validate and publish the final Studio source/contract commit before its final
   build. Keep source mode and packaged mode resource checks.
6. Build from a clean checkout with the contracted Python/PyInstaller/dependency
   lock and environment, then verify bundled bytes, PE metadata and renderer smoke.
7. Write an external manifest identifying the published Studio/KACE commits and
   executable SHA-256. Signing and independent reproduction are separate claims;
   a single local build cannot attest either of them.

Inside `scripts/bootstrap.sh`, `KACE_INSTALL_URL`, `KACE_INSTALL_REF`, and `KACE_INSTALL_SHA256` form a second indivisible contract. The referenced KACE commit must already exist remotely, and the remote `install.sh` bytes must match before Studio pins the bootstrap.

Never construct a release contract from a mutable `main` URL plus a checksum calculated at a different time.

## Release commit and tag

After every gate passes:

1. Move the relevant `CHANGELOG.md` entries from Unreleased into the dated release section.
2. Update `VERSION`.
3. Commit only the release metadata.
4. Create a signed or annotated tag from that exact commit.
5. Push the commit first, then the tag.
6. Confirm the remote tag resolves to the locally validated commit.

Do not rewrite or move a published release tag.

## Installer checksum

Generate the installer checksum from the tagged bytes:

```bash
git show <release-tag>:install.sh | sha256sum
```

Publish that value through the release metadata and verify it again from the raw GitHub URL for the immutable tag or commit. The checksum must not be obtained solely from the same mutable location as the file being verified.

## GitHub release

### Visual presentation

Use [KACE Studio 0.5.0-rc.2 - Windows x64](https://github.com/3D-uy/KACE-studio/releases/tag/v0.5.0-rc.2) as the visual reference for future releases in both projects. Keep the title clear (product, version and platform where applicable), a prominent normal-download link, a short product summary and EN/ES/PT guide links. Organize the body with descriptive emoji headings, parallel bullets, numbered installation steps and a verification table. Adapt platform and installation sections to the actual project.

Follow the reference's order: release heading, download link and summary; highlights; download and installation; requirements; KACE integration where relevant; limitations; verification; source/changes links; acknowledgments. The verification table and checksum blocks must identify the actual version, exact tag target/source commit, platform, build toolchain where relevant, signature status, verified reproduction and CI links. Link separately published checksums and show a suitable verification command. Describe the contents actually distributed and distinguish automated validation from pending physical qualification. Use current facts and hashes; never copy the reference candidate's claims or values into a new release.

The exclusive emoji/type catalog applies to commit subjects (including tag annotation subjects). Release prose may follow the reference's presentation icons. Review both commit prefixes and release layout before publishing; visual formatting does not replace any release gate.


The release page should contain:

- The immutable tag and commit.
- The matching `CHANGELOG.md` section.
- The SHA-256 of the tagged `install.sh`.
- Supported environments and known limitations.
- Hardware-validation scope.
- Upgrade and rollback notes.

CI installs the committed dependency locks with `--require-hashes`, pins third-party Actions to full commits, and pins the firmware-validation container base by digest. These controls make inputs auditable; they do not by themselves demonstrate that an output is signed or bit-for-bit reproducible. Do not make either claim without separate evidence.

## Rollback

Prefer a forward corrective release. If a published commit must be undone on `main`, use a normal revert commit so the history and contract remain auditable. Existing installations can be diagnosed against their immutable commit or tag.

If KACE Studio has already pinned a bad KACE bootstrap, publish the corrected KACE commit first and then update Studio's reference/hash contract in a separate commit.

## Snapshot policy

Snapshots may change only when the generated-output contract changes intentionally:

```bash
python tests/run_tests.py --update-snapshots
git diff -- tests/fixtures
python tests/run_tests.py --verbose
```

Review and commit the generator change, regression test, and affected fixtures together.

## CI evidence

Record the URLs and conclusions for:

- KACE CI, quick matrix, full sweep, full manual matrix, and Docker firmware build.
- KACE Studio test matrix and Windows build.
- Remote installer and bootstrap SHA-256 verification.
- Packaged bootstrap verification.
- Any manual physical-hardware qualification.

A release is blocked if local and remote commits, hashes, generated reports, or packaged bootstrap bytes differ.
