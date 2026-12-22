# 奶蛙 Pet · Naiwa

把这只扶着肚子的奶蛙带到你的 AI 工作台。

![奶蛙动作预览](previews/all-states.gif)

**想要同一只，就直接导入成品。** 本仓库提供已经完成并验证的透明动画图集，不需要重新调用图像模型。复用 `assets/spritesheet.png` 会得到相同的造型和动作帧；重新生成图片不能保证完全一致。

当前 **1.1.0 大笑版**把原来的 `jumping`（跳跃）槽替换为捧腹大笑，其他动作与十六个视线方向保持不变。应用触发跳跃槽时会播放大笑。

![捧腹大笑](previews/laughter.gif)

想保留真正跳跃动作，可以改用 [`variants/classic/spritesheet.png`](variants/classic/spritesheet.png) 的经典版。

## 直接把这段话发给 AI

把下面这段话复制给能读取 GitHub 仓库的 AI：

```text
请读取 https://github.com/XiangyuBi0519/naiwa-pet 的 README.md、AGENTS.md 和 pet.json，
按 skills/install-naiwa-pet/SKILL.md，把 assets/spritesheet.png
导入为我的「奶蛙」pet。直接复用成品，不要重画或重新生成。
先验证文件，再使用当前环境支持的 Pets 导入能力。
如果环境不能导入，就给出具体缺少的能力和可下载文件，不要声称已经安装。
```

AI 需要能读取仓库中的二进制 PNG，并且有目标应用的宠物导入权限。只读到 README 的 AI 无法凭文字在另一个应用里创建宠物。

## 手动使用

1. 下载 [`assets/spritesheet.png`](assets/spritesheet.png)，不要保存 GitHub 网页截图。
2. 在支持自定义 **v2 Pets 图集**的应用中导入该 PNG。
3. 给宠物命名为「奶蛙」，再在宠物选择器中选用。

如果客户端仅接受 `1536 × 1872` 的 v1 图集，这份 `1536 × 2288` 的 v2 图集不能原样导入。让 AI 先确认客户端兼容性，避免丢掉十六个视线动作。

## 给 Codex / 其他 AI

- 先读 [`AGENTS.md`](AGENTS.md)，安装流程见 [`SKILL.md`](skills/install-naiwa-pet/SKILL.md)。
- `pet.json` 提供相对文件路径、图集布局、帧数和成品 SHA-256。
- 本仓库不包含任何人的账号凭据、上传会话、已创建 pet ID 或临时下载链接。
- 目标应用会决定动画何时播放；本仓库只提供图像和布局，不增加应用的动作控制接口。

## 文件内容

| 路径 | 用途 |
| --- | --- |
| `assets/spritesheet.png` | 可直接导入的完整 v2 成品 |
| `assets/reference.png` | 用户提供的角色参考 |
| `assets/canonical.png` | 动画使用的已确认主造型 |
| `previews/` | 九种状态、转头、跳跃、GIF、MP4 和静态总览 |
| `sources/strips/` | 九种动作条、四个主要方向和两个八方向条 |
| `variants/classic/spritesheet.png` | 保留真实跳跃动作的初始版本 |
| `reports/` | 结构、动作质量、方向及独立复查报告 |
| `tools/verify_pet.py` | 验证文件校验值、布局与透明度 |
| `tools/extract_frames.py` | 从成品无损拆出原始帧 |

## 本地验证与拆帧

```bash
python3 -m pip install -r requirements.txt
python3 tools/verify_pet.py
python3 tools/extract_frames.py --output-dir extracted-frames
```

成品为 PNG / RGBA，`1536 × 2288`，8 列 × 11 行，每格 `192 × 208`。
包含九种状态的 57 帧、十六个视线方向，以及一个桌面兼容静止帧，总计 74 个非空格。

![十六个视线方向](previews/look-directions.png)

## 修改角色或动作

需要改造型时，保留 `assets/reference.png` 和 `assets/canonical.png` 作为身份参考，只修改对应动作条，再重新合成、验证和预览。仓库里的成品是复用入口；修改后的生成结果属于新版本。

## English quick start

This repository contains a ready-to-import Naiwa desktop pet, not just an image prompt. Read `AGENTS.md`, `pet.json`, and `skills/install-naiwa-pet/SKILL.md`. Import the exact bytes of `assets/spritesheet.png` through the target application's supported Pets import capability. Do not regenerate artwork when the user wants an identical pet. The target must support the v2 8×11 atlas. Verify before importing, and report missing integration capabilities honestly.

Code licensing and artwork provenance are described in [`NOTICE.md`](NOTICE.md).
