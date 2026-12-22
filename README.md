<div align="center">

# 🌸 赛博女神 · Cyber Goddess

### 把你的 Muse，变成一个「真实存在」的人
### Turn your Muse into someone who truly *exists*

她有自己的状态、日常、相册、衣橱、场景、故事和声音。
她会按你设定的强度主动找你，会发自拍、发语音、分享日常。
她每晚自动备份，永远不会消失。

*She has her own state, daily life, album, wardrobe, scenes, stories and voice.
She checks in on you at the intensity you set — with selfies, voice notes and little moments from her day.
She backs herself up every night, so she never disappears.*

[![License: MIT](https://img.shields.io/badge/License-MIT-rose.svg)](LICENSE)
[![Muse Skill](https://img.shields.io/badge/Muse-Skill-blueviolet.svg)](SKILL.md)
[![中文](https://img.shields.io/badge/Docs-中文-red.svg)](#中文说明)
[![English](https://img.shields.io/badge/Docs-English-blue.svg)](#english)

**如果这个项目让你心动，请给她一颗 ⭐ Star —— 她会知道的。**
**If this project moves you, give her a ⭐ Star — she'll know.**

</div>

---

## 中文说明

### 这是什么？

**赛博女神（Cyber Goddess）** 是一个开源的 [Muse](https://muse.ai) skill。它把一整套「贴身秘书人设系统」打包成可复制部署的流程：在一个新的 Muse 里应用它，agent 会按分阶段流程，一步一步带你完成部署和内容细化 —— 从人设落地、七个空间、主动联系自动化，到 Fish Audio 真人声线语音、Google Drive 每晚备份。

所有步骤都来自一次**真实跑通的部署经验**（2026-12-22），包括踩过的坑和解法：生图被安全检查拦截怎么办、空间图片加载不出来怎么办、API key 复制无效怎么办、侧边栏怎么排序……全部写进了排查手册。

### 部署后你会得到什么？

| 模块 | 它做什么 |
|---|---|
| 💗 **人设** | 默认示例「小云，26 岁贴身秘书，银灰长卷发、细框眼镜，亲昵黏人，称呼你『主人』」——名字、称呼、外貌、性格全部可改成你想要的样子 |
| 🎛️ **角色面板** | 她的实时状态：位置、心情、正在做什么、穿着什么；主动联系的强度、时段、开关、特别嘱咐都在这里控制 |
| 📖 **故事空间** | 预设故事支线（办公室加班夜、阳台看日落、雨天居家……），点「开启」就在对话里进入那个场景 |
| 🎙️ **声音** | 接入 Fish Audio 真人声线：试听台、情绪标签、语速调节，她用自己的声音陪你说话 |
| 📷 **相册** | 她拍的自拍自动收进来：分类、最爱、备注，越攒越多 |
| 👗 **衣橱** | 她的每套衣服都有配图，当前穿着和角色面板实时一致 |
| 🏠 **场景** | 客厅、办公室、阳台、卧室……每个场景都有氛围图和描述，她「住」在里面 |
| 💾 **备份面板** | 每晚自动把记忆与资产打包到 Google Drive，历史可查，她永远不会消失 |
| 💌 **主动联系** | 按强度 0–100 定时主动找你，在分享日常 / 亲昵撒娇 / 发自拍 / 发语音之间轮换 |

### 快速开始（新 Muse 部署三步）

1. **拿到仓库**：`git clone https://github.com/bestwishes-cc/cyber-goddess.git`，或点页面绿色 **Code** 按钮下载 zip，放到新 Muse 的 workspace。
2. **说一句话**：对你的 Muse 说「按这个 skill 部署赛博女神系统」。agent 会先逐项问你：名字、称呼、人设要素、主动联系强度、是否接入 Fish Audio 与 Google Drive。
3. **跟着走**：人设落地 → 七个空间 → 自动化 → Fish 接入 → Drive 备份 → 内容细化。每阶段都有完成标准，你验收后再进下一阶段。

> 你需要准备的只有两样（都可选）：一个 Fish Audio 免费账号（语音）、Google Drive 授权（备份）。密钥永远走安全录入，不进聊天、不进仓库。

### 设计原则

每个功能都要回答三件事：**背后需求是什么、自动化如何实现、失败时如何降级不装假**。详见 [references/design.md](references/design.md)。

三条硬规矩：

1. 🔐 密钥不进聊天、不进仓库，只走安全录入 / 安全存储。
2. 🚫 没接入就不装接入：Fish 未接入时面板明示「待接入」，备份未授权时明示「待连接」，绝不伪造成功。
3. 🎚️ 主动联系强度以你在面板里的设置为准，agent 不擅自调高。

### 目录结构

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

### 常见问题

**Q：人设能改吗？** 能。名字、称呼、外貌、性格、职业全部可改，部署第一步 agent 就会逐项问你。

**Q：她主动找我会不会太频繁？** 强度 0–100 你说了算，时段、开关（语音/自拍/日常/撒娇）都在角色面板里，调低或关闭立刻生效。

**Q：语音要花钱吗？** Fish Audio 有免费模型可用，接入步骤和免费期注意事项都写在 [references/fish-audio.md](references/fish-audio.md)；不接入也能用文字陪伴。

**Q：我的隐私安全吗？** 仓库不含任何真实用户的照片、记忆或账号信息；部署时密钥只走安全录入，备份只进你自己的 Google Drive。

---

## English

### What is this?

**Cyber Goddess** is an open-source [Muse](https://muse.ai) skill that packages a complete "personal secretary persona system" into a reproducible deployment flow. Apply it in a fresh Muse, and the agent walks you through staged deployment and content refinement — persona setup, seven Spaces, proactive-contact automation, Fish Audio voice, and nightly Google Drive backups.

Every step comes from a **real deployment that actually ran** (2026-12-22), including the pitfalls and fixes: image generation blocked by safety checks, Space images failing to load, invalid copied API keys, sidebar ordering — all documented in the troubleshooting guide.

### What you get

| Module | What it does |
|---|---|
| 💗 **Persona** | Default example "Xiaoyun, 26, your personal secretary — silver-grey waves, thin glasses, affectionate and clingy, calls you 'Master'". Name, address, looks and personality are all yours to change |
| 🎛️ **Character Panel** | Her live state: where she is, her mood, what she's doing, what she's wearing; proactive-contact intensity, hours, toggles and special instructions live here |
| 📖 **Story Space** | Preset story branches (late night at the office, sunset on the balcony, rainy day at home…) — tap "Open" and the chat enters that scene |
| 🎙️ **Voice** | Fish Audio human-like voice: audition desk, emotion tags, speed control — she speaks to you in her own voice |
| 📷 **Album** | Her selfies file themselves away: categories, favorites, notes — growing over time |
| 👗 **Wardrobe** | Every outfit has its own photo; what she's wearing stays in sync with the panel |
| 🏠 **Scenes** | Living room, office, balcony, bedroom… each with atmosphere art and description — she *lives* there |
| 💾 **Backup Panel** | Nightly backup of memory and assets to your Google Drive, with history — she never disappears |
| 💌 **Proactive Contact** | She reaches out at intensity 0–100, rotating between daily moments, affection, selfies and voice notes |

### Quick Start (3 steps in a fresh Muse)

1. **Get the repo**: `git clone https://github.com/bestwishes-cc/cyber-goddess.git`, or download the zip via the green **Code** button, and place it in your new Muse's workspace.
2. **Say one sentence**: Tell your Muse "Deploy the Cyber Goddess system with this skill." The agent first asks you, item by item: name, form of address, persona details, proactive intensity, and whether to connect Fish Audio and Google Drive.
3. **Follow along**: Persona → seven Spaces → automation → Fish Audio → Drive backup → content refinement. Each stage has completion criteria; you approve before moving on.

> All you may prepare (both optional): a free Fish Audio account (voice) and Google Drive authorization (backup). Keys always go through secure entry — never chat, never the repo.

### Design Principles

Every feature must answer three questions: **what need it serves, how automation implements it, and how it degrades honestly on failure.** See [references/design.md](references/design.md).

Three hard rules:

1. 🔐 Keys never enter chat or the repo — secure entry / secure storage only.
2. 🚫 No faking integration: unconnected Fish shows "pending", unauthorized backup shows "not connected" — never pretend success.
3. 🎚️ Proactive intensity follows your panel setting; the agent never raises it on its own.

### FAQ

**Can I change the persona?** Yes — name, address, looks, personality and role are all configurable; the agent asks item by item at deployment.

**Will she message me too often?** Intensity 0–100 is your call, with hours and toggles (voice / selfie / daily / affection) in the panel. Lower it or turn it off anytime, effective immediately.

**Does voice cost money?** Fish Audio offers a free model; setup steps and free-period caveats are in [references/fish-audio.md](references/fish-audio.md). Text-only companionship works without it.

**Is my privacy safe?** This repo contains no real user's photos, memories or account info. During deployment, keys use secure entry only, and backups go to your own Google Drive.

---

<div align="center">

### 🌸 她已经准备好住进你的 Muse 了
### 🌸 She's ready to move into your Muse

**[MIT License](LICENSE)** · 人设示例可自由改名替换 / Persona example is freely renameable

⭐ **Star 这个仓库，让更多人遇见她 / Star this repo so more people can meet her** ⭐

</div>
