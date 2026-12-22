---
name: install-naiwa-pet
description: Import the finished Naiwa pet from this repository into a supported custom-Pets application when the user wants this exact character and animations.
---

# Install Naiwa Pet

The repository root is two directories above this skill folder. Read `pet.json` there. The authoritative asset is `assets/spritesheet.png`; reuse its exact bytes rather than generating artwork.

The default atlas is the belly-laughter edition: the application's native `jumping` slot plays laughter. This is intentional. Use `variants/classic/spritesheet.png` only if the user specifically wants the earlier real-jump version; verify that variant against its manifest checksum. Do not change action mapping during import.

1. Obtain a local checkout or download the actual PNG and manifest. Run `python3 tools/verify_pet.py` from the repository root. Do not upload when verification fails.
2. Inspect the target application's available import tools. This atlas requires v2: 1536×2288, 192×208 cells, 8 columns and 11 rows. If the target cannot import v2, explain that limit rather than silently discarding directions.
3. For ChatGPT Pets, use the currently exposed tools by their actual names: `validate_pet_spritesheet(file=<absolute PNG path>)`, then `prepare_pet_upload(file=<same PNG path>)`, then `create_pet(name="奶蛙", description=<pet.json description>, upload_session_id=<returned upload.upload_session_id>)`. A local checksum does not replace the service validator. These are supported tool operations, not standalone shell commands.
4. Verify the durable returned pet ID and metadata with the collection/list capability. Reuse an existing matching pet when the user's request permits it. Do not create duplicates after an uncertain response; inspect the collection first.
5. Select the new pet only if activation was requested. If no supported importer is available, provide `assets/spritesheet.png` and explain what capability is missing.

For another application's documented importer, follow that importer instead of pretending the ChatGPT tool names are universal. Do not copy the source author's account IDs, temporary URLs or upload sessions. The repository intentionally contains none.

Preview links: `previews/all-states.gif`, `previews/look-loop.gif` and `previews/all-states.mp4`. They show the same atlas artwork; they are not the file to upload as a pet.
