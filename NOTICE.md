# Provenance and licensing

The Naiwa character reference in `assets/reference.png` was supplied by the requester. The canonical image and animation artwork were produced from that reference with AI image generation and assembled into the included sprite sheet. This repository does not claim ownership of the underlying character or grant rights held by third parties.

The original Python utilities in `tools/` are licensed under the MIT License in `LICENSE`. That code license does not apply to the character artwork, reference images or animation assets. No separate artwork license is granted here.

The 1.1.0 belly-laughter motion was guided by a user-selected [Tenor GIF](https://tenor.com/zh-CN/view/nailong-nailongdaxiao-nightlong-%E5%A5%B6%E9%BE%99-gif-4493063382390488787). The external GIF itself is not redistributed here. The requester explicitly chose to replace the native jumping slot with laughter. Accordingly, the quality gate used `--minimum-jump-lift 0` for that remapped slot; no airborne jump is claimed for this version. The original jump edition remains in `variants/classic/`.

The reports are exported verification results. Original machine-specific filesystem paths were replaced with repository-relative paths; image bytes and their recorded checksums were preserved. Natural space between the character's feet triggered some alpha-gap warnings; visual review recorded those as normal foot spacing. Near-vertical look directions have subtle horizontal cues. Structural validation, the final quality gate and the independent direction check passed for the included atlas.

This is a community asset package, not an official OpenAI or character-owner release. No proprietary plugin implementation scripts are redistributed in this repository.
