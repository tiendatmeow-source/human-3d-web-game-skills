# 🎮 human-3d-web-game-skills

**Bộ Agent Skills hoàn chỉnh giúp AI làm game 3D web edition siêu đẹp — và như NGƯỜI làm.**
**v2.0.0** — cả 70 skills đạt chuẩn chất lượng chung (validate: 70/70 pass, 0 warnings).

> 70 skills cho Claude Code · Cursor · Codex · Gemini CLI · GitHub Copilot · Windsurf · Cline · Kiro…
> Kết hợp tinh hoa của các repo skills game 3D web tốt nhất hiện nay với lớp **humanizer/human** để game tạo ra không chỉ chạy tốt mà còn có **gu, có hồn, không mang dấu vết AI**.

```bash
npx skills add <owner>/human-3d-web-game-skills        # mọi agent (Node 22.20+)
./install.sh --global --agent claude-code              # hoặc cài thủ công
```

---

## Vì sao repo này khác biệt?

Hầu hết skills AI làm game dừng ở "code chạy được". Repo này thêm **hai lớp bắt buộc** trước khi gọi là hoàn thành:

| Lớp | Skill | Làm gì |
| --- | --- | --- |
| 🧠 **Router** | `game-router` | Tự nhận diện stack (Three.js / R3F / Phaser / PixiJS), nạp đúng 2–5 skill theo thứ tự, và **luôn** ghép lớp human vào mọi task |
| 🎨 **Human craft** | `human-game-craft` | Xóa "dấu vết game AI": placement đều tăm tắp, material mặc định, ánh sáng phẳng, palette hỗn tạp, thiết kế theo checklist tính năng… Thay bằng art direction, bố cục có chủ đích, biến thể cố ý, 1 set-piece đáng nhớ, và **Human Review** 10 câu hỏi trước khi ship |
| ✍️ **Humanizer** | `game-humanizer` + `humanizer` / `humanizer-voices` / `humanizer-score` | Mọi dòng chữ người chơi đọc (menu, HUD, tutorial, dialogue, quest, mô tả item, trang itch/store, patch notes) được viết lại như người thật: giữ nguyên sự kiện, thêm chi tiết cụ thể, đúng giọng từng bề mặt, quét 12+ dấu hiệu AI-writing, chấm điểm 0–100 |

**Định nghĩa "hoàn thành" của pack này** (do `game-router` áp đặt):
1. **Chơi được** — core loop chạy, input thật, console sạch
2. **Đẹp & có gu** — qua Human Review trong `human-game-craft`
3. **Chữ như người viết** — mọi string qua `game-humanizer`
4. **Có bằng chứng QA** — screenshot + canvas check desktop/mobile (`playwright-game-testing` / `threejs-qa-release`)

---

## 🚀 Cài đặt

```bash
# Cách 1 — skills CLI (khuyên dùng, hỗ trợ mọi agent)
npx skills add <owner>/human-3d-web-game-skills
npx skills add <owner>/human-3d-web-game-skills --only game-router,human-game-craft,game-humanizer   # chỉ lớp human + router

# Cách 2 — script có sẵn
./install.sh                                    # .claude/skills trong project hiện tại
./install.sh --global                           # ~/.claude/skills (mọi project)
./install.sh --agent cursor --global            # agent khác
./install.sh --only threejs-fundamentals,game-feel

# Cách 3 — Claude Code plugin
claude plugin marketplace add <owner>/human-3d-web-game-skills
claude plugin install gamecraft@human-3d-web-game-skills
```

Sau khi cài, chỉ cần nói: *"Build a 3D endless runner web game"* — `game-router` tự lo phần còn lại.

---

## 🆕 Nâng cấp v2.0.0 — "the human layer is not optional"

Toàn bộ 70 skills được nâng cấp theo một chuẩn chất lượng chung (xem [CHANGELOG.md](CHANGELOG.md)):

- **Mọi skill** (70/70): metadata chuẩn hóa (license MIT/Apache-2.0 theo nguồn), section **Pack integration** riêng theo từng loại skill (engine giữ version discipline, creative giữ anti-tell rules, genre "template là mặc định không phải số phận", workflow giữ ship gate), trigger rõ ràng trong description.
- **`game-router` v2**: phân tầng task (T1 fix nhanh / T2 feature / T3 whole game) với giới hạn skill nạp theo tầng; `references/routing-table.md` (ma trận route đầy đủ); `references/project-memory.md` (file `GAME-NOTE.md` mang trạng thái qua session — không bao giờ làm lại việc đã xong).
- **`human-game-craft` v2**: catalog **40 tells / 5 họ** (visual · design · motion · audio · flow) kèm detect+fix; canvas art direction mẫu đã điền sẵn 3 phong cách; **rubric Human Review chấm điểm** 10×0–5, ngưỡng ship ≥40/50.
- **`game-humanizer` v2**: 30 mẫu tell có rule detect + restraint; voice sheets cho 6 bề mặt; cookbook 12 cặp before/after; **script `tell_scan.py`** quét deterministic + chấm điểm 0–100 (CI-ready); bộ evals fixture.
- **Repo tooling**: `scripts/validate.py` (quality gate toàn repo — chạy lúc này: **70 ok, 0 warnings, 0 failures**), CHANGELOG.

---

## 📚 Danh mục 70 Skills

### 🧭 Điều phối & lớp Human (original — "linh hồn" của pack)
| Skill | Vai trò |
| --- | --- |
| `game-router` | Router tổng: nhận diện stack → nạp skill đúng thứ tự → luôn ghép lớp human → định nghĩa hoàn thành |
| `human-game-craft` | Craft "như người làm": art direction 1 đoạn, anti-AI-tells (visual/design/audio), bố cục, biến thể cố ý, set-piece, Human Review 10 câu |
| `game-humanizer` | Humanizer chuyên game: 12+ tells máy + 8 tells riêng của game (tên generic, tutorial kiểu manual, store page liệt kê tính năng…) + voice per surface |
| `humanizer` *(blader/humanizer)* | Humanizer văn bản tổng quát chuẩn Wikipedia's Signs of AI Writing |
| `humanizer-voices` *(Aboudjem)* | 55 patterns + 5 giọng (casual/professional/technical/warm/blunt) + chấm điểm |
| `humanizer-score` *(HarshithNayakaL)* | Script chấm điểm 0–100 + sửa deterministic, chạy CI được (`--check`, `--fix`, `--narrative`) |

### 🌐 Engine web (nền tảng kỹ thuật)
`threejs-fundamentals` · `threejs-geometry` · `threejs-materials` · `threejs-lighting` · `threejs-textures` · `threejs-animation` · `threejs-loaders` · `threejs-shaders` *(kèm TSL/WebGPU)* · `threejs-postprocessing` · `threejs-interaction` · `threejs-performance` · `threejs-react-three-fiber` · `threejs-asset-pipeline` *(Draco/meshopt/KTX2)* — *CloudAI-X, verify trên three.js r186–r187*

`threejs-scene-setup` · `threejs-materials-lighting` · `threejs-gltf-loading` · `phaser-core` · `phaser-arcade-physics` · `pixijs-rendering` — *awesome-gamedev-agent-skills*

### 🕹️ Làm game Three.js "AAA" (gameplay → ship)
`threejs-game-director` *(entrypoint tự route 9 skill em)* · `threejs-gameplay-systems` · `threejs-aaa-graphics-builder` · `threejs-aaa-vfx-builder` · `threejs-game-ui-designer` · `threejs-3d-generator` *(Tripo API)* · `threejs-image-generator` · `threejs-audio-generator` · `threejs-debug-profiler` · `threejs-qa-release` *(Playwright + visual regression)* — *majidmanzarpour/threejs-game-skills*

### 🎓 Chuyên ngành (engine-neutral)
`game-feel` ⭐ *(juice: hit-stop, screen shake, squash & stretch — 25k lượt cài)* · `game-ui-ux` · `level-design` · `camera-systems` · `input-systems` · `audio-design` · `game-ai` · `ai-behavior-trees-utility-ai` · `shader-programming` · `performance-optimization` · `physics-tuning` · `procedural-gen` · `dialogue-systems` · `save-systems` · `create-game-assets`

### 🗺️ Thể loại
`fps-shooter` · `fps-arena` · `platformer` · `roguelike` · `tower-defense` · `tower-defense-3d` · `isometric-3d` · `puzzle` · `rpg` · `survival-crafting` · `visual-novel` · `card-game`

### 🔧 Workflow & QA
`vibe-game-workflow` *(idea → TinyPRD → build từng feature → test → ship)* · `game-asset-pipeline` *(assets.json manifest)* · `playwright-game-testing` · `partykit-multiplayer` *(multiplayer realtime)* · `prototype-fast` · `game-jam` · `itch-publish` · `game-docs`

---

## 🧪 Ví dụ sử dụng

```
Build a 3D tower defense game on the web, beautiful, and the text should feel
like a person wrote it.
```
→ `game-router` nạp: `tower-defense-3d` + `threejs-gameplay-systems` + `level-design` → `human-game-craft` (art direction + anti-tells) → `game-humanizer` (tên tháp, tutorial, trang itch) → `threejs-qa-release`.

```
The game runs but it looks like an AI made it. Fix that.
```
→ `human-game-craft` Part 1 (săn tells) → Part 2 (craft moves) → `game-feel` → Human Review.

```
/humanizer-score fix all UI strings and the store page, then score them.
```
→ `game-humanizer` viết lại → `humanizer-score --check` báo điểm.

---

## 📁 Cấu trúc repo

```
human-3d-web-game-skills/
├── README.md  CHANGELOG.md  LICENSE  THIRD_PARTY_NOTICES.md
├── install.sh                 ← cài vào mọi agent
├── scripts/validate.py        ← quality gate: 70 skills phải pass 100%
├── .claude-plugin/            ← Claude Code plugin marketplace
└── skills/                    ← 70 thư mục skill chuẩn Agent Skills
    ├── game-router/           (v2: routing-table.md + project-memory.md)
    ├── human-game-craft/      (v2: 40 tells · art-direction canvas · review rubric)
    ├── game-humanizer/        (v2: 30 tell patterns · voice sheets · tell_scan.py · evals)
    ├── humanizer/  humanizer-voices/  humanizer-score/     (humanizer suite)
    ├── threejs-*/ phaser-*/ pixijs-*/                      (engine + game AAA)
    ├── game-feel/ game-ui-ux/ level-design/ …              (disciplines)
    ├── fps-shooter/ roguelike/ tower-defense-3d/ …         (genres)
    └── vibe-game-workflow/ playwright-game-testing/ …      (workflows)
```

Mỗi skill là thư mục chuẩn **Agent Skills** (`SKILL.md` + `references/` + `scripts/` tùy skill) — chạy nguyên bản trên mọi agent hỗ trợ chuẩn này.

---

## 🙏 Credits & giấy phép

Nội dung original (router + lớp human): **MIT**. Các skill đóng gói giữ giấy phép gốc — xem [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md):

- [cloudai-x/threejs-skills](https://github.com/cloudai-x/threejs-skills) (MIT)
- [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills) (MIT)
- [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills) (Apache-2.0)
- [shipshitgames/skills](https://github.com/shipshitgames/skills) (MIT)
- [blader/humanizer](https://github.com/blader/humanizer) · [Aboudjem/humanizer-skill](https://github.com/Aboudjem/humanizer-skill) · [HarshithNayakaL/humanizer-claude-skill](https://github.com/HarshithNayakaL/humanizer-claude-skill) (MIT)

Cảm ơn các tác giả upstream. Star/fork các repo gốc nếu bạn thấy hữu ích!
