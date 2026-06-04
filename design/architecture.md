# DummyOS Architecture

## Overview

DummyOS is a live, ISO-booted diagnostic distribution designed to provide a hardware testing environment without persistent user state. It is optimized for quick boot, hardware validation, and secure pre-install system preparation.

## Core Components

- Live boot environment
  - Bootloader: `GRUB2` with UEFI and legacy support
  - Root filesystem: compressed `squashfs` overlay on RAM
  - Init: `systemd` to launch only essential services

- User interface
  - Desktop shell: GNOME/Plank hybrid with custom macOS-inspired theming
  - Bottom dock: `plank` for pinned app launchers
  - Right-side tray: system indicators for power, file explorer, clock, network, sound
  - Persistent watermark overlay launched on session start

- Diagnostics suite
  - `Testers` application as the unified core diagnostics module
  - CPU, RAM, storage, GPU, and network tests feed central PASS/WARN/FAIL results
  - Exportable JSON/hardware report

- Secure wipe utility
  - Root-only `Wipe This OS` application
  - Multi-step confirmation flow and operational logging

- Minimal productivity apps
  - Browser, Notepad, Calculator, Shell, Settings, 3DEG sandbox placeholder

## Live ISO Build Strategy

1. Base image: Debian Bookworm minimal live
2. Use `live-build` configuration to assemble packages and custom overlays
3. Copy custom application scripts under `/usr/local/share/dummyos`
4. Provide desktop entries and autostart behavior via `config/includes.chroot`
5. Build final hybrid ISO with `lb build`

## Runtime Behavior

- Boot from USB/CD into a transient live session
- `lightdm` handles graphical login and launches the session
- `plank` displays pinned shortcuts and a dock-style interface
- watermark is launched automatically to remain visible across the desktop
- diagnostics modules run on demand to avoid continuous background load
- only required services are active, maintaining a lightweight environment

## Hardware Reporting

- `Testers` aggregates system information, benchmark results, and health checks
- Reports include CPU, RAM, Storage, GPU, and Network findings
- Exported report includes basic hardware inventory and timestamped results

## Security and Reliability

- The live environment does not store persistent user data by default
- Secure wipe tool requires explicit text confirmation and root privileges
- Wipe operations are logged for verification and audit
- Lite Mode reduces visual effects and conserves system resources during tests
