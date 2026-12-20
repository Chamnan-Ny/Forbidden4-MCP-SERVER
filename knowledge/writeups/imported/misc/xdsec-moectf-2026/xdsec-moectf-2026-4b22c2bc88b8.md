# The Biding of the Isaac

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-C5DFB2C5E0656E50`
> Repository: XDSEC/MoeCTF_2026
> Original path: challenges/game/以撒的出价/doc.md
> Source: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/game/以撒的出价/doc.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: miscellaneous

**Category:** `miscellaneous`
**Subcategory:** `encoding`
**Platform:** MoeCTF 2026
**Difficulty:** 

## Description

浏览器打开 http://localhost:8000。 本地开发（不接真实平台）可以开 mock 模式： 浏览器打开 http://localhost:8000。Mock 模式下接受任意识别码并返回固定假身份。

## Concept

浏览器打开 http://localhost:8000。 本地开发（不接真实平台）可以开 mock 模式： 浏览器打开 http://localhost:8000。Mock 模式下接受任意识别码并返回固定假身份。

## Objective

Reproduce the documented solution for The Biding of the Isaac and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- 运行
- 运行 (command 2)
- systemd 持久化部署（Linux 服务器）
- WebSocket 协议（`/ws`）

## Tools

curl, python, openssl

## Phases

### analysis: 运行

浏览器打开 http://localhost:8000。 本地开发（不接真实平台）可以开 mock 模式： 浏览器打开 http://localhost:8000。Mock 模式下接受任意识别码并返回固定假身份。

```bash
uv sync
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

### analysis: 运行 (command 2)

浏览器打开 http://localhost:8000。 本地开发（不接真实平台）可以开 mock 模式： 浏览器打开 http://localhost:8000。Mock 模式下接受任意识别码并返回固定假身份。

```bash
R2S_MOCK=1 uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

### analysis: systemd 持久化部署（Linux 服务器）

项目自带 deploy/ 模板：tboi.service、tboi.env.example、nginx.example.conf。游戏状态在内存中，必须单 worker（uvicorn 默认即单 worker，禁止 --workers）。 升级代码后：sudo -u tboi -H sh -c 'cd /opt/the-biding-of-the-isaac && uv sync'，再 sudo systemctl restart tboi。 对外暴露（二选一）： 经 nginx 反向代理（推荐）：用 deploy/nginx.example.conf。/ws 需要升级头；对局中 WS 长连接可能持续一局 6~7 分钟，超时设长一些。 直接公网：把 tboi.service 里 --host 127.0.0.1 改成 --host 0.0.0.0，并自行上 TLS（如 caddy）。注意此时 SESSION_SECRET 必须改，且 https_only=False 的 cookie 不经 HTTPS 也只是明文加密的签名 cookie，仍建议上 HTTPS。 说明：session c

```bash
# 1. 专用低权限运行用户 + 目录（-m 建家目录，uv 缓存要用）
sudo useradd -r -m -s /usr/sbin/nologin tboi
sudo mkdir -p /opt/the-biding-of-the-isaac /etc/tboi
# 把整个项目（main.py / public/ / data/ / pyproject.toml 等）放到 /opt/the-biding-of-the-isaac
sudo chown -R tboi:tboi /opt/the-biding-of-the-isaac

# 2. 环境变量（先拷模板，填好后 chmod 600）
sudo cp deploy/tboi.env.example /etc/tboi/tboi.env
sudo chown root:tboi /etc/tboi/tboi.env && sudo chmod 600 /etc/tboi/tboi.env
sudoedit /etc/tboi/tboi.env   # 填 SESSION_SECRET（openssl rand -hex 32）、FLAG_KEY 等

# 3. 安装 uv 并同步依赖（以 tboi 用户建 .venv）
curl -LsSf https://astral.sh/uv/install.sh | sh
sudo cp ~/.local/bin/uv /usr/local/bin/
sudo -u tboi -H sh -c 'cd /opt/the-biding-of-the-isaac && uv sync'

# 4. 安装并启动服务
sudo cp deploy/tboi.service /etc/systemd/system/tboi.service
sudo systemctl daemon-reload
sudo systemctl enable --now tboi
sudo systemctl status tboi
journalctl -u tboi -f          # 看日志；鉴权成功与 FLAG 发放也记在 data/info.log
```

### analysis: WebSocket 协议（`/ws`）

服务端 → 客户端： 客户端 → 服务端： 鉴权（/api/auth）与加入（/api/join）走 HTTP，因为 session 写入只会在 HTTP 响应时持久化。 断线后前端指数退避重连（1s 起、上限 15s）；WS 断开时保留 2s 一次的 HTTP 兜底轮询。

**Expected:** {"type": "state", "data": { ...完整公开状态，含本连接的 me / my_bid / my_flag... }}
{"type": "error", "message": "..."}
...
{"type": "bid", "value": 42}
{"type": "refresh"}
{"type": "ping"}

### analysis: 目标值与得分

每个 Room 结算时，先取所有出价的平均值 A，再算目标值： 常量 C 和得分公式中的 σ 由房间出价量级决定（实现见 room_config()）： 单轮得分： 出价越接近目标 T 得分越高，上限 100 分；道具倍率、固定加分、Boss 双倍在此基础上叠加。目标值 T 会被限制在 1 ~ range_max 之间。每轮有 MIN_SCORE_PER_ROOM（5）分保底：当目标远离所有出价（如反转房全场低出价）时，指数衰减会把全员得分压到 0.x，保底分保证参与出价的玩家至少拿到一个可读的分数。

**Expected:** T = 2/3 × A + C
...
score = 100 × e^(-|出价 − T| / σ)

### analysis: 反转目标（特殊房）

特殊 Room 有 45% 概率携带「反转目标」规则（room_modifiers()）。反转房会把目标值在整个出价范围上镜像翻转： 仍限制在 1 ~ range_max 内。注意：反转房的目标与平均值负相关——大家出价越低，目标反而越接近上限。例如平均出价 100 时，反转目标约为 999 − (2/3×100 + 50) ≈ 882。房间开始时会在 modifiers 中标注 reverse，看清规则再出价，别一律追低。

**Expected:** T = range_max − (2/3 × A + C)

### analysis: 赛事定榜（排行榜冻结）

比赛结束后排行榜需要定榜——榜单不再变化，但服务器通常还要继续开着，让选手照常参赛、打完一局仍然拿到 FLAG。把 main.py 顶部的开关置位并重启即可： 冻结后： 生涯数据停止累加：games_played / total_score / scores 停在冻结时刻，排行榜名次与分数不再变化；leaderboard_snapshots 与审计表（game_rankings / flags / rooms）照常写入。 参赛与 FLAG 完全不受影响：自动开局、对局结算、动态 FLAG 发放一切照旧。冻结后首次参赛的选手打完一局照样在「当前房间」看到自己的 FLAG——FLAG 的展示门槛用的是独立的「已完成局数」计数，与生涯局数解耦，所以冻结不会把它掐掉。 定榜存档：进程启动与每局结束时都会检查一次，首次观察到冻结就把当时的榜单落库到 leaderboard_snapshots（一个玩家一行，含名次、生涯分、局数），并记入 data/info.log（排行榜已冻结: 冻结时间=... 入榜人数=...）。同一份存档只落一次；若冻结时无人打满 MIN_GAMES_FOR_RANK 局

```python
LEADERBOARD_FROZEN = True   # main.py 顶部常量区
```

### analysis: 赛事定榜（排行榜冻结） (command 2)

比赛结束后排行榜需要定榜——榜单不再变化，但服务器通常还要继续开着，让选手照常参赛、打完一局仍然拿到 FLAG。把 main.py 顶部的开关置位并重启即可： 冻结后： 生涯数据停止累加：games_played / total_score / scores 停在冻结时刻，排行榜名次与分数不再变化；leaderboard_snapshots 与审计表（game_rankings / flags / rooms）照常写入。 参赛与 FLAG 完全不受影响：自动开局、对局结算、动态 FLAG 发放一切照旧。冻结后首次参赛的选手打完一局照样在「当前房间」看到自己的 FLAG——FLAG 的展示门槛用的是独立的「已完成局数」计数，与生涯局数解耦，所以冻结不会把它掐掉。 定榜存档：进程启动与每局结束时都会检查一次，首次观察到冻结就把当时的榜单落库到 leaderboard_snapshots（一个玩家一行，含名次、生涯分、局数），并记入 data/info.log（排行榜已冻结: 冻结时间=... 入榜人数=...）。同一份存档只落一次；若冻结时无人打满 MIN_GAMES_FOR_RANK 局

```bash
sudo systemctl restart tboi      # 或重启 uvicorn
```

### analysis: 赛事定榜（排行榜冻结） (command 3)

比赛结束后排行榜需要定榜——榜单不再变化，但服务器通常还要继续开着，让选手照常参赛、打完一局仍然拿到 FLAG。把 main.py 顶部的开关置位并重启即可： 冻结后： 生涯数据停止累加：games_played / total_score / scores 停在冻结时刻，排行榜名次与分数不再变化；leaderboard_snapshots 与审计表（game_rankings / flags / rooms）照常写入。 参赛与 FLAG 完全不受影响：自动开局、对局结算、动态 FLAG 发放一切照旧。冻结后首次参赛的选手打完一局照样在「当前房间」看到自己的 FLAG——FLAG 的展示门槛用的是独立的「已完成局数」计数，与生涯局数解耦，所以冻结不会把它掐掉。 定榜存档：进程启动与每局结束时都会检查一次，首次观察到冻结就把当时的榜单落库到 leaderboard_snapshots（一个玩家一行，含名次、生涯分、局数），并记入 data/info.log（排行榜已冻结: 冻结时间=... 入榜人数=...）。同一份存档只落一次；若冻结时无人打满 MIN_GAMES_FOR_RANK 局

```bash
sqlite3 data/game.db "SELECT rank, name, career, games_played FROM leaderboard_snapshots \
  WHERE frozen_at = (SELECT MAX(frozen_at) FROM leaderboard_snapshots) ORDER BY rank"
```

## Source

- Repository: `XDSEC/MoeCTF_2026`
- Path: `challenges/game/以撒的出价/doc.md`
- Commit: `2142bcfa264b78022aeb44c6eb187a6e2956c071`
- URL: https://github.com/XDSEC/MoeCTF_2026/blob/2142bcfa264b78022aeb44c6eb187a6e2956c071/challenges/game/以撒的出价/doc.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
