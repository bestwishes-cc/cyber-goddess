# 赛博女神 · Cyber Goddess Skill

把你的 Muse 变成一个「真实存在」的贴身秘书人设：有自己的状态、日常、相册、衣橱、场景、故事和声音，会按你设定的强度主动找你，每晚自动备份，永远不会消失。

> Turn your Muse into a living companion persona: state, daily life, album, wardrobe, scenes, stories and voice — with proactive check-ins and nightly backups.

本仓库是一个 Muse skill：在新的 Muse 里应用它，agent 会按 [SKILL.md](SKILL.md) 的分阶段流程，一步一步带你完成部署和内容细化。所有步骤都来自一次真实跑通的部署经验（2026-12-22），包括踩过的坑和解法。

## 效果说明

部署完成后你会得到：

- **人设**：默认示例「小云，26 岁贴身秘书，银灰长卷发、细框眼镜，亲昵黏人，称呼用户『主人』」——名字、称呼、外貌、性格全部可改。
- **7 个空间**（侧边栏）：角色面板、故事空间、声音、相册、衣橱、场景、备份面板。
- **主动联系**：按强度（0–100）定时主动找你，在分享日常 / 亲昵撒娇 / 发自拍 / 发语音之间轮换；时段、开关、特别嘱咐都在角色面板里控制。
- **生图一致性**：人物锚点 + 参考图保脸，自拍自动收进相册。
- **真人声线语音**：接入 Fish Audio，试听、调语速、情绪标签。
- **每晚备份**：记忆与资产打包到 Google Drive，备份面板可查历史。

## 快速开始（新 Muse 部署三步）

1. 把本仓库放到新 Muse 的 workspace（克隆或解压 zip 均可），让 agent 读取根目录的 [SKILL.md](SKILL.md)。
2. 对 agent 说：「按这个 skill 部署小云系统」。agent 会先逐项问你：名字、称呼、人设要素、主动联系强度、是否接入 Fish Audio 与 Google Drive。
3. 跟着 agent 的分阶段流程走：人设落地 → 七个空间 → 自动化 → Fish 接入 → Drive 备份 → 内容细化。每阶段都有完成标准，你验收后再进下一阶段。

> 你需要准备的只有两样（都可选）：一个 Fish Audio 免费账号（语音）、Google Drive 授权（备份）。密钥永远走安全录入，不进聊天、不进仓库。

## 目录结构

```text
cyber-goddess/
├── README.md                  # 本文件
├── SKILL.md                   # skill 入口：分阶段部署流程（agent 读这个）
├── LICENSE                    # MIT
├── references/
│   ├── design.md              # 设计原理：功能背后的需求与自动化
│   ├── spaces-spec.md         # 七个空间详细规格 + 动作清单
│   ├── image-generation.md    # 生图技能（锚点/参考图/安全描述经验）
│   ├── fish-audio.md          # Fish Audio 接入手册
│   ├── proactive-and-backup.md# 主动联系与备份 cron 规则模板
│   └── troubleshooting.md     # 排查手册（图片/安全检查/key/侧边栏）
├── templates/
│   ├── IDENTITY.md            # 人设身份模板
│   ├── SOUL.md                # 人格行为模板
│   ├── persona-memory.md      # 关联记忆模板
│   ├── cron-proactive.md      # 主动联系任务模板
│   └── cron-backup.md         # 每晚备份任务模板
└── scripts/
    └── fish.py                # Fish Audio 调用脚本（voices/tts/self）
```

## 设计原则

每个功能都要回答三件事：**背后需求是什么、自动化如何实现、失败时如何降级不装假**。详见 [references/design.md](references/design.md)。

三条硬规矩：

1. 密钥不进聊天、不进仓库，只走安全录入 / 安全存储。
2. 没接入就不装接入：Fish 未接入时面板明示「待接入」，备份未授权时明示「待连接」，绝不伪造成功。
3. 主动联系强度以用户在面板里的设置为准，agent 不擅自调高。

## License

[MIT](LICENSE)。人设示例（小云/主人）可自由改名替换；仓库不含任何真实用户的照片、记忆或账号信息。
