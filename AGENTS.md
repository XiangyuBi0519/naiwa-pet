# Working with this pet

This repository distributes an already finished Naiwa pet. For requests to use or reproduce this exact pet, read `pet.json` and `skills/install-naiwa-pet/SKILL.md`, then import `assets/spritesheet.png` without regenerating images.

- Resolve paths relative to this repository, not the original author's machine.
- Download or clone the actual binary file. A GitHub blob HTML page is not a PNG.
- Run `python3 tools/verify_pet.py` before import. It checks the manifest and `SHA256SUMS`.
- Use the target application's supported custom-pet import mechanism and validate its v2 support. Do not guess private application directories or undocumented APIs.
- When using ChatGPT Pets tools, run the current sprite-sheet validator, prepare an upload, create a pet from that returned upload session, and verify the returned durable identity. Upload-session IDs and signed image URLs are temporary transport data.
- Check existing pets when practical to avoid creating duplicates. Select or overwrite an existing pet only when the user requests that action.
- Never treat a locally verified PNG as proof of a successful account-side import. Confirm the returned pet and list/read it back.
- If the integration is unavailable, provide the exact PNG and the missing capability. Do not silently substitute a static image or claim the pet is installed.
- For requested edits, preserve the provided reference identity and validate the changed atlas again. The original PNG checksum must remain unchanged unless the user is intentionally creating a revision.

The original pet includes 73 required animation/look frames plus a neutral compatibility frame at row 0, column 6. The 14 other unused cells must stay fully transparent. Per-cell layouts and durations are in `pet.json`.

Version 1.1.0 intentionally maps the native `jumping` slot (row 4, five frames) to belly laughter at the user's request. Keep that mapping when importing the default atlas; do not add airborne motion as a repair. `variants/classic/spritesheet.png` preserves the previous jumping version. The other ten rows are pixel-identical between these versions, as recorded in `reports/laughter-update-preservation.json`.
