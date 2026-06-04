# DummyOS UI/UX Design

## Visual Theme

- macOS-inspired interface with a simplified, modern appearance
- Transparent dock and UI accents where possible
- Red and black checkerboard default wallpaper
- Centered overlay text: `dummyOS — A testing OS`
- Always-visible watermark at 60% opacity:
  - `ALEX MANOCHIO | dummyOS`
  - `github.com/ajm19826/dummyOS`
  - `Official Open Source Version`

## Desktop Layout

- Bottom dock-style taskbar with pinned shortcuts
- Right-side system tray for power, file explorer, clock, network, and sound
- Context menus available on desktop and dock icons
- Minimal desktop clutter with only core tools shown by default

## Default Pinned Items

- `Wipe This OS`
- `Testers`
- `Browser`
- `Notepad`
- `Calculator`
- `Shell`
- `3DEG`

## Module Workspaces

- `Testers` houses the main diagnostics workflow
- `Wipe This OS` is presented as a separate system utility
- `Settings` controls wallpaper and Lite Mode
- Basic apps are intentionally minimal to avoid unnecessary complexity

## Lite Mode Experience

- Solid teal background instead of custom wallpaper
- No visual effects or animations
- Simplified styling to reduce GPU/CPU load
- Watermark remains visible at all times
- Designed for low-overhead hardware validation

## Interaction Model

- Launch applications directly from the dock or desktop shortcuts
- Use the `Testers` app for all diagnostic operations and report generation
- Export reports to a mounted USB or local storage via the report dialog
- Use the shell for manual diagnostics and raw command-line access
- Maintain a focused, professional diagnostic workflow without distractions
