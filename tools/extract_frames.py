#!/usr/bin/env python3
"""Extract original RGBA cells from the finished atlas without redrawing."""
import argparse
import json
from pathlib import Path

from PIL import Image

from verify_pet import verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, required=True)
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    result = verify(root)
    if not result['ok']:
        raise SystemExit(json.dumps(result, ensure_ascii=False))
    manifest = json.loads((root / 'pet.json').read_text(encoding='utf-8'))
    with Image.open(root / manifest['asset']['path']) as atlas:
        for state in manifest['states']:
            out = args.output_dir / state['name']
            out.mkdir(parents=True, exist_ok=True)
            for col in range(state['frames']):
                label = state.get('directions', [f'{i:02}' for i in range(state['frames'])])[col]
                box = (col*192, state['row']*208, (col+1)*192, (state['row']+1)*208)
                atlas.crop(box).save(out / f'{label}.png')
        args.output_dir.mkdir(parents=True, exist_ok=True)
        atlas.crop((6*192, 0, 7*192, 208)).save(args.output_dir / 'neutral.png')
    print(f'Extracted 73 animation/look frames plus neutral to {args.output_dir.resolve()}')


if __name__ == '__main__':
    main()
