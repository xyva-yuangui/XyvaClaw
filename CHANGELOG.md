# Changelog

All notable changes to xyvaClaw will be documented in this file.

## [2.3.0] - 2026-12-06

### Added — 意图识别语义回退 + 评测基线
- **语义回退层**：规则未命中时用字符 n-gram TF-IDF 相似度匹配意图例句库（50+ 意图、300+ 例句，零依赖），换个说法也能识别（如「明儿出门要带伞不」→天气、「这程序一运行就崩」→调试）
- **复合意图判定修正**：通用搜索类意图不再误触发复合；新增分句语义判定（「订机票，顺便查天气」可识别）
- **规则修正**：「提醒我+时间」归日历（原被记忆规则抢走）；图表类优先于通用图片；危险删除补「文件全删」类说法
- **评测基线**：新增 tests/eval_intent.py（82 条固定用例：直述/换说法/纠错/危险/复合/留出集），CI 强制 >=90%。升级前基线 52%，升级后 82/82

## [2.2.2] - 2026-12-06

### Fixed — CI 冒烟测试抓到的问题
- **Node 版本要求修正**：OpenClaw 2026.12.3 需要 Node >=24.16.0 <25 || >=26.1.0，安装脚本此前只要求 22+，Node 22/25 用户会在装 OpenClaw 时失败且报错不直观。双脚本环境检查已按真实要求判定（24.16+ 的 24.x 或 26.1+），Linux 自动安装改用 NodeSource 24.x，macOS 改 brew node@24
- **CI 新增干净安装冒烟测试**（install-smoke job）：每次 push/PR 在干净 runner 上完整跑一遍 Linux 一键安装并验证网关与认知服务

## [2.2.1] - 2026-12-06

### Fixed — 虚拟机完整安装实测修复
- **Linux 安装脚本**：`sudo npm` 在 nvm 环境找不到 npm（先免 sudo、失败再带 PATH）；`$USER` 未定义导致 set -u 崩溃；补齐插件注册（此前 Linux 从未注册扩展，认知钩子不加载）
- **配置模板对齐 OpenClaw 2026.12.3**：移除/改名 10 个失效键（`allowPromptInjection`→`allowPromptModification`、`memorySearch`→`memory.search`、`resetByType.dm`→`direct` 等），网关可正常启动
- **插件安装命令**：补 `--force --accept-capabilities`（新版 OpenClaw 要求）
- **认知钩子路径**：按 OPENCLAW_HOME/~/.xyvaclaw/~/.openclaw 逐个探测 cognitive-core 路径（此前写死 ~/.openclaw，与 ~/.xyvaclaw 布局不符，钩子静默不注册）；子进程注入 OPENCLAW_WORKSPACE
- **安装验证**：OpenClaw 装后校验命令存在，失败明确报错；默认锁定已验证版本 2026.12.3（`OPENCLAW_VERSION` 可覆盖）

## [2.2.0] - 2026-12-06

### Fixed — 安装器与认知层大修（沙箱实测驱动）
- **restore-config.py**：providers/models/defaults 全面类型守卫 + 配置归一化 + 每段 try/except 兜底，修复 Issue #1 崩溃类问题；`load_env` 支持 `export ` 前缀与单对引号剥离
- **setup-wizard**：修复无参数调用 `restore-config.py` 的死代码；`.env` 值转义防损坏，写后 chmod 600
- **cognitive-core finalize**：修复调用不存在的 `SelfCalibration.calibrate()`；新增记忆写入（热区会话 + 温区索引），对话可被后续检索命中
- **memory-fabric search**：FTS5 中文整段分词导致短词查不到时回退 LIKE 子串匹配
- **rule-engine**：复合意图检测增加「多意图同时命中」判定；新增纠错意图规则（不对/错了/不是这个意思…）
- **telemetry-server**：未设 ADMIN_KEY 时统计接口直接 401；数据原子写入 + 事件上限 1000

### Added
- **认知常驻服务** `cognitive-server-v15.py`（127.0.0.1:19091）：认知核心常驻内存，钩子优先走 HTTP、失败回退子进程，避免每条消息 spawn python3
- **纠错即时学习**：检测到用户纠正时注入提示并落盘 `.learnings/LEARNINGS.md`
- **安装自检**：macOS/Linux 安装脚本在配置生成后自检认知核心，通过则自动开启 v15-cognitive-hook 并启动常驻服务
- **CI**：Python/Shell 语法、JSON 合法性、V15 模块导入冒烟测试
- **文档**：`docs/DINGTALK-SETUP.md`（钉钉通道现状与图片生成配置）

### Changed
- 技能数对齐 54（README 徽章与文案）
- OpenClaw 安装版本可用 `OPENCLAW_VERSION` 环境变量锁定（默认 latest）
- macOS 安装脚本端口释放覆盖 18789/18790/19090/19091

## [Unreleased] - 2026-08-07

### Added — V15 认知管道实装
- **V15 认知引擎源码**（17 个 Python 模块）并入 `config-base/workspace/scripts/v15/`：规则引擎（101 条通用意图规则）、记忆织网、模型路由、技能锻造、守护循环、学习循环、预知与轨迹记录等
- **v15-cognitive-hook 扩展**（`config-base/extensions/v15-cognitive-hook/`）：`before_prompt_build` 钩子，注入耗时 70–180ms，fail-open，默认关闭
- **12 个新技能**：claw-link（实例互联）、amap-service、calendar-manager、code-runner、dataviz-suite、document-qa/suite、github-manager、pdf-generator、research-suite、translation、weather-query
- **5 个技能升级**：browser-pilot、cron-scheduler、system-control、vision-reader、web-scraper 更新到 kit 版
- **记忆工作区模板**：IDENTITY / USER / MEMORY / SOUL
- **A股数据服务**（`config-base/workspace/stock_data_service/`）：akshare / baostock / tushare 多源路由 + 缓存
- **cron 示例任务**（`config-base/cron/jobs.json`）：V15 每日维护、健康检查、完整性巡检
- **配置**：`openclaw.json.template` 增加 ollama(bge-m3) 向量检索 provider + `memorySearch` + `v15-cognitive-hook` 插件（默认 disabled）
- **安装器**：`xyvaclaw-setup.sh` 部署 cron 目录 + 注册/安装 v15-cognitive-hook 扩展

### Changed
- README / README_EN：认知管线徽章 V5.1 → V15

## [2.0.0] - 2026-03-20

### Major Release — 小白友好大版本

基于 6 款竞品深度调研（QClaw、AutoClaw、ArkClaw、CoPaw、JVS Claw、WorkBuddy），全面重构安装配置体验。

### New Features
- **Web Setup Wizard 接入安装流程**: 安装时自动启动 Web 配置向导 (`localhost:19090`)，6 步可视化配置（命名 → API Key → 飞书 → 技能 → 高级 → 确认）
- **xyvaClaw CLI 升级**: `xyvaclaw setup`（打开配置向导）、`xyvaclaw doctor`（健康检查）、`xyvaclaw doctor --fix`（自动修复）、`xyvaclaw status`（查看状态）
- **Gateway 智能引导代理**: 未配置 API Key 时显示美观引导页（含配置向导入口 + Coding Plan 指引），已配置时透传到 OpenClaw Dashboard
- **Coding Plan 获取指引**: Wizard API Key 页面新增百炼/DeepSeek/火山引擎推荐面板
- **预置对话场景**: 首次使用时 AI 助手主动展示能力场景引导（日常效率/技术开发/内容创作）
- **竞品分析文档**: `docs/CONFIG-UX-PROPOSAL.md` 升级为 v2，含完整竞品对标

### Bug Fixes
- **webchat 频道导致配置验证失败**: 从 Wizard 频道列表和默认配置中移除
- **Wizard 保存后不生成 openclaw.json**: 保存后自动调用 `restore-config.py`

### Changed
- `xyvaclaw-setup.sh`: Step 4 → Web Wizard；CLI 升级；Gateway 启动改为代理模式
- `setup-wizard/src/pages/Channels.jsx`: 删除 webchat
- `setup-wizard/src/App.jsx`: 删除 webchat 默认配置
- `setup-wizard/src/pages/ModelKeys.jsx`: 新增 Coding Plan 指引
- `setup-wizard/server/index.js`: 保存后调用 restore-config.py
- `templates/SOUL.md.template`: 新增 First Conversation 场景引导

### Added
- `installer/gateway-proxy.js`: Gateway 智能引导代理层
- `RELEASE-v2.0.0.md`: 发布说明
- `docs/CONFIG-UX-PROPOSAL.md` v2: 竞品调研 + 三阶段方案

## [1.1.5] - 2026-03-19

### Breaking Changes
- **Gateway auth mode**: Local mode (`bind: loopback`) now defaults to `auth.mode: none`. Users no longer need to enter a gateway token to access Dashboard. Non-loopback mode still uses token auth.

### New Features
- **API Key smart input**: Interactive terminal prompt during install — auto-detects key type (`sk-sp-` → Bailian Coding Plan, `sk-` → Bailian Standard / DeepSeek) and validates via HTTP request.
- **Zero-confirmation install**: Removed all y/n prompts (sudo wrapper, auto-start, gateway launch). Install completes fully automatically after entering API Key.
- **Auto-start gateway**: Gateway starts automatically after install and opens browser to Dashboard.

### Bug Fixes
- **Gateway won't start — `plugins.allow: plugin not found`**: `openclaw plugins install --link` was silently failing (stderr suppressed). Added error output + fallback manual `load.paths` injection.
- **Gateway won't start — `channels.webchat: unknown channel id`**: OpenClaw doctor injects `webchat` channel, but it wasn't in the known channels whitelist. Added `webchat` to `KNOWN_CHANNELS`.
- **Feishu group messages silently dropped**: `groupPolicy` was `allowlist` with empty `allowFrom`. Fixed to `open` with `allowFrom: ["*"]`.
- **Feishu placeholder config leaks**: When no Feishu credentials are provided, the feishu channel is now completely removed from config instead of being disabled with `__APP_ID__` placeholders.

### Changed
- `config-base/openclaw.json.template`: `auth.mode` changed from `token` to `none`
- `installer/restore-config.py`: loopback → `auth: none`; no feishu creds → remove channel entirely
- `xyvaclaw-setup.sh`: replaced Web wizard / manual .env choice with direct API Key prompt; added plugin registration fallback; removed all confirmation prompts

## [1.1.4] - 2026-03-19

### Bug Fixes
- **`__API_KEY__` placeholder overrides real API key**: Agent-level `models.json` files contained `__API_KEY__` placeholders for `bailian` and `deepseek` providers, which overwrote the real key from global `openclaw.json` during config merge. Removed all agent-level `__API_KEY__` placeholders.
- **Hardcoded tokens in `auth-profiles.json`**: Cleared leaked OAuth tokens for `qwen-portal`, hardcoded key for `minimax-cn`, and `__API_KEY__` placeholders for `deepseek`/`bailian`.
- **Bailian baseUrl wrong for Coding Plan keys**: `sk-sp-` keys require `coding.dashscope.aliyuncs.com` but config had `compatible-mode`. Added auto-detection in `restore-config.py` and `setup-wizard/server/index.js`.
- **Setup script doesn't clean placeholders**: Added post-rsync cleanup step to remove `__API_KEY__` placeholders from deployed agent configs.

### Changed
- `config-base/agents/main/agent/models.json`: removed `apiKey` fields from `bailian` and `deepseek`
- `config-base/agents/main/agent/auth-profiles.json`: cleared all hardcoded credentials
- `config-base/agents/quant-analyst/agent/models.json`: removed `apiKey` field from `bailian`
- `installer/restore-config.py`: added `detect_bailian_base_url()` helper
- `setup-wizard/server/index.js`: added dynamic baseUrl detection in validation endpoint
- `xyvaclaw-setup.sh`: added placeholder cleanup step after config deployment

## [1.1.3] - 2026-03-19

### Bug Fixes
- **Feishu WebSocket connected but no messages received**: Confirmed root cause was missing event subscription (`im.message.receive_v1`) on Feishu Open Platform. Documented the required 5-step configuration.
- **Feishu `accounts.main` → `accounts.default`**: OpenClaw expects `accounts.default` but template used `accounts.main`. Fixed template and `restore-config.py`.
- **Feishu DM policy too restrictive**: Changed `dmPolicy` from `allowlist` to `open` and set `allowFrom: ["*"]`.
- **Webchat channel validation error**: `channels.webchat` is not a recognized channel ID in OpenClaw. Added filtering in the plugin registration restore step.
- **Vite build failure in setup wizard**: Fixed missing dev dependencies detection and rebuild trigger.

### Documentation
- `docs/FULL-AUDIT.md`: comprehensive audit report covering all fixes, Feishu debugging, and DingTalk integration plan

## [1.1.2] - 2026-03-19

### Bug Fixes
- **Wizard frontend not rebuilt after code update**: The built `dist/` from v1.1.0 was still being served, missing all v1.1.1 model ID input and auto-detect features. Rebuilt wizard frontend now includes custom provider model configuration UI.
- **Setup script skips rebuild on source changes**: `xyvaclaw-setup.sh` now detects when `src/` files are newer than `dist/index.html` and triggers automatic rebuild, ensuring `git pull` updates are reflected in the wizard UI.
- **Template file fallback**: `restore-config.py` now falls back to the repo's `config-base/openclaw.json.template` if the deployed template is missing, preventing config generation failures on re-runs.

### Changed
- `setup-wizard/dist/`: rebuilt with v1.1.1 custom provider model detection features
- `xyvaclaw-setup.sh`: added source change detection for wizard frontend auto-rebuild
- `installer/restore-config.py`: added fallback template path resolution

## [1.1.1] - 2026-03-16

### Bug Fixes
- **Gateway "Missing config" on startup**: OpenClaw 2026.3.13 reads config from `$OPENCLAW_HOME/.openclaw/openclaw.json` (nested path). `restore-config.py` now outputs to the correct `.openclaw/` directory. Fixed `meta` section (removed unrecognized keys `brand`/`version`/`basedOn`), added required `wizard` section, and stripped stale `plugins` entries for fresh installs.
- **Custom Provider models not showing**: Setup Wizard now collects model IDs when adding a custom provider — via manual input or auto-detect (`🔍 检测模型` button calls `/api/detect-models` on OpenAI-compatible `/models` endpoint). Models are persisted through `.env` (`CUSTOM_PROVIDER_{i}_MODELS`) and correctly written into `openclaw.json`.
- **Feishu appSecret SecretRef error**: Changed `channels.feishu.appSecret` from SecretRef object `{source:"env", id:"..."}` to plain string — SecretRef requires runtime gateway snapshot resolution which fails on fresh installs.

### Changed
- `config-base/openclaw.json.template`: fixed `meta` format and `appSecret` to plain placeholder
- `installer/restore-config.py`: outputs to `.openclaw/openclaw.json`, supports `--output-dir`, adds `wizard` section, strips plugins, reads custom providers from `.env`
- `setup-wizard/src/pages/ModelKeys.jsx`: added model ID textarea, auto-detect button, model tags on provider cards, empty-models warning
- `setup-wizard/server/index.js`: added `POST /api/detect-models` endpoint, custom provider env vars in `save-config`
- `xyvaclaw-setup.sh`: updated config output path references

## [1.1.0] - 2026-03-15

### Performance
- `bootstrapMaxChars` 5000 → 16000 (better first-turn accuracy)
- Skill preload expanded to 8 high-frequency skills (zero cold-start)
- `responseWatchdogSec` 15 → 30 (reduce API timeout false-positives)
- Session idle timeout 180 → 360 min (complex tasks)
- claw-shell: polling-based output detection replaces fixed 500ms wait

### Security
- claw-shell: expanded dangerous command detection (chmod 777, curl|bash, fork bomb, etc.)

### Bug Fixes
- browser-pilot: removed contradictory docs (AI can now use file upload/multi-tab)
- effect-tracker: fixed hardcoded `~/.openclaw/` path → `$OPENCLAW_HOME`
- miniflux-news: fixed legacy brand name `clawdbot` → `xyvaclaw` (backward compatible)
- TOOLS.md: synced `sessionDispatchConcurrency` and `responseWatchdogSec` with actual config

### New Skills
- **pptx-generator** — Create PowerPoint from JSON or Markdown
- **pdf-processor** — Extract text/tables, merge, split, convert to images
- **voice** — TTS (edge-tts, 200+ voices) + STT (Whisper API / local whisper.cpp)
- **email** — IMAP read/search + SMTP send with attachments

### Install
- Auto-install `python-pptx`, `pdfplumber`, `PyPDF2` (failure never blocks install)

### Repo
- Added `CONTRIBUTING.md`, `SECURITY.md`
- Added GitHub Issue templates (bug report, feature request)
- Added Pull Request template
- Added GitHub Actions CI for auto-release on tag push
- Existing Claw detection in installer (detect OpenClaw/QClaw/AutoClaw/WorkBuddy/CoPaw)
- `website/` removed from repo (lives in separate XyvaClaw-web repo)

## [1.0.0] - 2026-03-12

### Initial Release
- 38 pre-installed skills
- 5-level model fallback (DeepSeek → Qwen → Kimi → DeepSeek Reasoner → Qwen Max)
- Lossless context engine (DAG-based summarization)
- 4-tier memory system (session → daily → long-term → knowledge graph)
- Deep Feishu/Lark integration (112 TypeScript source files)
- Self-evolution engine (error learning + effect tracking + proactive reflection)
- One-click installer with Web Setup Wizard
- macOS + Linux support
