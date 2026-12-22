#!/usr/bin/env python3
"""Verify the distributed pet's exact bytes and import geometry."""
import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image


def verify(root: Path) -> dict:
    manifest = json.loads((root / 'pet.json').read_text(encoding='utf-8'))
    errors = []
    sums = (root / 'SHA256SUMS').read_text(encoding='utf-8').splitlines()
    for line in sums:
        digest, relative = line.split('  ', 1)
        path = (root / relative).resolve()
        if not path.is_relative_to(root.resolve()):
            errors.append(f'Unsafe checksum path: {relative}')
        elif not path.is_file():
            errors.append(f'Missing file: {relative}')
        elif hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            errors.append(f'Checksum mismatch: {relative}')
    atlas = root / manifest['asset']['path']
    raw = atlas.read_bytes()
    if hashlib.sha256(raw).hexdigest() != manifest['asset']['sha256']:
        errors.append('Atlas differs from pet.json checksum')
    if len(raw) > 20 * 1024 * 1024:
        errors.append('Atlas exceeds 20 MiB')
    with Image.open(atlas) as image:
        if image.format != 'PNG' or image.mode != 'RGBA':
            errors.append('Atlas must be encoded PNG with native RGBA')
        if image.size != (1536, 2288):
            errors.append(f'Wrong atlas size: {image.size}')
        alpha = image.convert('RGBA').getchannel('A')
        for xy in [(0, 0), (1535, 0), (0, 2287), (1535, 2287)]:
            if image.size == (1536, 2288) and alpha.getpixel(xy) != 0:
                errors.append(f'Nontransparent corner: {xy}')
        expected = {(state['row'], c) for state in manifest['states'] for c in range(state['frames'])}
        expected.add((0, 6))
        nonempty = 0
        for row in range(11):
            for col in range(8):
                cell = alpha.crop((col*192, row*208, (col+1)*192, (row+1)*208))
                present = cell.getbbox() is not None
                nonempty += present
                if present != ((row, col) in expected):
                    errors.append(f'Unexpected occupancy: row {row}, column {col}')
    for preview in manifest['previews'].values():
        if not (root / preview).is_file():
            errors.append(f'Missing preview: {preview}')
    return {'ok': not errors, 'errors': errors, 'sha256': hashlib.sha256(raw).hexdigest(),
            'encoded_bytes': len(raw), 'nonempty_cells': nonempty, 'checksummed_files': len(sums)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args()
    try:
        result = verify(args.root.resolve())
    except (OSError, ValueError, KeyError) as exc:
        result = {'ok': False, 'errors': [str(exc)]}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['ok'] else 1)


if __name__ == '__main__':
    main()
