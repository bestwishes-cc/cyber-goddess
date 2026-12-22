# Fish Audio 接入手册

目标：给角色接上真人声线语音。以下为 2026-12-22 真实跑通的步骤。

## 1. 注册账号

- 打开 fish.audio 注册免费账号，邮箱验证。可用 agent 自己的邮箱代注册（用户授权时），验证码由用户从邮箱读出提供——**提前告诉用户验证码要他本人读**，不要承诺能替他读码。
- 密码由用户通过安全录入自己设定并保存，agent 不索要、不经手明文。
- 不绑卡、不充值、不订阅付费计划即可用免费模型。

## 2. 创建 API key

- 登录后打开 `fish.audio/app/api-keys`，点 Create API Key。
- 选 Scoped key，权限至少含 `tts:write`（可另含 models:read 等），消费限额不限额或设上限，过期选 Never。
- **key 只显示一次。** 点弹窗里的「复制 API 密钥」按钮完整复制，不要手动框选——手动复制少几位或混入空格是实测最常见的 Invalid Token 原因。丢了就新建一把。

## 3. 安全录入

- key 走 Muse 安全录入存入连接：provider `fish-audio`，auth_scheme `api_key`，placement `bearer_header`，api_hosts `["api.fish.audio"]`。
- key 不进聊天、不进文件、不进仓库。连接存的是凭证，脚本通过 Muse 凭证代理调用（见 scripts/fish.py）。

## 4. 验证与选声线

```bash
python3 scripts/fish.py voices --title "INFJ高冷御姐" --page-size 5
python3 scripts/fish.py tts --text "[gentle] 主人，我是小云。这个声音你喜欢吗？" \
  --reference-id 6d3b9742ddb841088cb9ff2dd43fa1a2 --out audition.mp3
```

- 示例声线：INFJ高冷御姐，reference_id `6d3b9742ddb841088cb9ff2dd43fa1a2`（中文，已训练）。备选示例：高冷御姐 `50ed986f07ca48c5a0fc18f77f1f5b20`、清冷御姐 `d219015f347d4d6aa2fe31cb7ba5315f`。都可替换为用户喜欢的声线，`voices` 命令按标题搜公开声线库。
- 返回 401 `Invalid Token`：先确认请求确实带了凭证，再怀疑 key 复制不完整——回 API Keys 页用复制按钮重抄，重新安全录入替换。不要原样重试同一请求。

## 5. 模型与费用红线

- 默认模型 `s3-pro-free`：与付费 S3 Pro 同模型、$0、零余额可用（2026-12-22 实测），有未公布的合理使用限制，无低延迟模式。
- **必须显式传 model 头**：缺失或不识别的 model 会默认走付费 `s3-pro`。
- 免费期可能有截止日（发布材料曾称至 2026-12-31）。到期或收费前必须先告诉用户，**不得擅自切换付费模型或充值**。

## 6. 试听调速

依次生成 1.0 / 1.2 / 1.1 倍速同一句试听让用户选（实测用户选了 1.1）。选定后写入声音空间：model、speed、volume 0 dB、temperature 0.70、情绪默认「温柔」，并把接入状态标 connected。情绪标签写在文本开头，如 `[gentle]`。

## 脚本说明

`scripts/fish.py` 三个命令：`self`（查 key 信息，未用有效 key 实测过，标注未验证）、`voices`（搜声线，已验证）、`tts`（合成 MP3，已验证）。两种凭证模式：

- Muse 环境：走 `dynamic_credentials` 代理，key 不落盘。
- 独立环境：设环境变量 `FISH_API_KEY` 直接调用（key 只放环境变量，不写进代码或仓库）。
