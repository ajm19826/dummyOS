# DummyOS

DummyOS is a custom Linux-based diagnostic live distribution for hardware validation, burn-in testing, and secure system wipe preparation.

## Purpose

- Test hardware before installing another OS
- Stress CPU, RAM, GPU, storage, and network
- Generate unified PASS / WARN / FAIL reports
- Provide a minimal interaction toolset
- Securely wipe disks for reinstall preparation

## Project Layout

- `build.sh` — live ISO build script
- `config/package-lists/dummyos.list.chroot` — package list for the live image
- `config/includes.chroot/` — custom runtime files and app launchers included in the live image
- `src/` — user-space application source code for the UI and diagnostics tools
- `design/` — architecture and UI/UX design documentation

## Build Instructions

1. Install live-build if missing:
   ```bash
   sudo apt-get update
   sudo apt-get install live-build
   ```

2. Run the build script from the repository root:
   ```bash
   sudo ./build.sh
   ```

3. The resulting ISO will be generated in the repository root as `binary.hybrid.iso`.

## Notes

- DummyOS is a dedicated diagnostic environment, not a general-purpose desktop OS.
- The desktop experience is designed to resemble a macOS-inspired testing shell.
- The `Testers` suite is the core feature set.
- `Wipe This OS` is a secure disk wipe utility with multiple confirmation steps.

## Design Documents

See `design/architecture.md` and `design/ui-ux.md` for the full system design.
