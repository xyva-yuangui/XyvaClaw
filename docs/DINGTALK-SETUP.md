# 钉钉通道与图片生成配置说明

更新：2026-12-06

## 先说结论

- **钉钉通道**：安装向导里目前标记为「即将推出」（coming），还没有正式开放。配置管道（`restore-config.py` 的 channels 处理、`.env.template` 里的 `DINGTALK_APP_KEY` / `DINGTALK_APP_SECRET`）已经预留，等向导开放后可直接填。
- **图片生成能力**：已经内置，技能名 `qwen-image`（通义万相），走阿里云 DashScope 接口。也就是说，缺的只是钉钉这个入口，画图本身是通的。

## 现在想用图片生成，怎么做

1. 准备一个阿里云百炼（DashScope）API Key：https://bailian.console.aliyun.com/
2. 安装时在向导里把百炼 Key 填上（或写进 `.env` 的 `BAILIAN_API_KEY`）；`qwen-image` 技能依赖 `uv`，确保本机装了 uv。
3. 在已支持的通道里对话即可：飞书（向导里可用）或网页端。直接说「帮我画一张……」，技能会先跟你确认画面描述、尺寸比例和风格，确认后生成并返回图片。

## 钉钉什么时候能用

钉钉通道的配置字段已经预留（`DINGTALK_APP_KEY` / `DINGTALK_APP_SECRET`，见 `templates/.env.template`），向导界面开放后，在「通道」步骤填入钉钉应用凭证即可，图片生成会随通道一起可用。在此之前建议先用飞书通道，体验一致。

## 相关文档

- 飞书配置：`docs/FEISHU-SETUP.md`
- API Key 获取：`docs/API-KEYS-GUIDE.md`
- 常见问题：`docs/FAQ.md`
