# 七个空间详细规格

通用要求：全栈空间（有持久化存储与 agent 动作），放进侧边栏；统一视觉——米白底、酒红/玫红主色、大圆角卡片、衬线大标题、移动优先。每个空间必须声明下表动作，agent 靠动作读写，不直接碰数据库。

**图片加载规范（所有带图空间）**：加载中显示「正在打开…」占位；失败自动重试一次；仍失败出现「重新加载」按钮；首屏图优先加载、其余懒加载；加载超过 15 秒无响应自动换地址重试（最多两次）后亮出重新加载按钮。根因与排查见 [troubleshooting.md](troubleshooting.md)。

## 1. 角色面板

功能：城市 + 日期/星期 + 实时时钟；角色名/年龄/身份；状态字段（位置/心情/当前活动/表情/穿着/参考图）；「同步此刻状态」与「改状态」；主动联系设置（强度滑杆 0–100 与档位文案、开关、时段、发语音/发自拍/分享日常/亲昵撒娇四开关、特别嘱咐输入、「现在就主动找我一次」）；状态足迹时间线；关联记忆列表（可编辑/删除）。

数据模型：character_state（单行）、proactive_settings（单行）、footprints、memories、requests（同步/主动触发请求队列）。

| 动作 | 用途 |
|---|---|
| get_state | 读全部状态、主动设置、特别嘱咐与待处理请求 |
| update_state | 更新城市/位置/心情/活动/表情/穿着，默认同时记足迹 |
| get_proactive_settings | 读主动联系设置（开关/强度/时段/四开关/特别嘱咐） |
| update_proactive_settings | 更新主动联系设置，未填字段不变 |
| append_footprint | 往足迹时间线追加一条，未填字段沿用当前状态 |
| list_footprints / delete_footprint | 列出 / 删除足迹 |
| list_memories / upsert_memory / delete_memory | 关联记忆增删改查 |
| upload_reference / delete_reference | 上传更换 / 删除参考图 |
| request_sync | 记录「同步此刻状态」请求供 agent 处理 |
| request_proactive_now | 记录「现在就主动找我一次」请求 |
| clear_requests | agent 处理完后清除待处理请求 |

## 2. 故事空间

功能：故事支线预设列表（名字/地点/标签/预设内容）、新建支线、「让小云帮我想一条」、灵感标签、搜索、开启/关闭支线。开启的支线注入对话与主动联系。

数据模型：storylines、storyline_requests。

| 动作 | 用途 |
|---|---|
| list_storylines | 列出全部支线（开启的在前） |
| create_storyline | 新建支线预设 |
| update_storyline / delete_storyline | 编辑 / 删除支线 |
| activate_storyline | 开启一条并设为当前（其余自动关闭）；传 null 关闭回到日常 |
| get_active_storyline | 读当前开启支线（无则 null） |
| request_storyline / get_requests / clear_requests | 「帮我想一条」请求队列 |

## 3. 声音

功能：当前声线卡、试听台（试听文本 + 情绪标签）、声线库、参数（model/speed/volume/temperature，持久化）、接入状态（待接入/已接入）。未接入时试听只记录请求，不伪造播放。

数据模型：voice_config（单行）、voices、voice_requests。

| 动作 | 用途 |
|---|---|
| get_voice_config | 读当前声线、Fish 参数、情绪与接入状态 |
| update_voice_config | 更新参数/情绪/试听文本（只传要改的字段） |
| list_voices / upsert_voice / delete_voice | 声线库增删改查（含 Fish reference_id） |
| set_current_voice | 设当前声线 |
| set_integration_status | 标记 connected / pending（真接入后才可标 connected） |
| request_preview / get_requests / clear_requests | 试听请求队列 |

注意：声音设置可能只允许主人本人读写；agent 在子任务上下文读到默认只读视图时，不要据此判断配置丢失，回主上下文复核。

## 4. 相册

功能：封面、搜索、多选、上传照片/视频、排序（最新在前）、分类（全部/最爱/日常/外出/职场，可扩展）、最爱、备注、大图查看。

数据模型：photos（图片 blob + 备注/分类/最爱）、categories。

| 动作 | 用途 |
|---|---|
| add_photo | 收照片/视频入册（base64+ mimeType 或 url，带备注/分类/最爱） |
| list_photos | 按分类/关键词筛选列出，含分类计数与统计 |
| get_stats | 总张数/最爱数/最新一张/分类计数 |
| toggle_favorite | 标/取消最爱 |
| update_photo / delete_photo | 改备注分类 / 删除（文件一并删） |
| delete_photos / update_photos_category | 批量删除 / 批量改分类 |
| add_category | 新增分类 |

## 5. 衣橱

功能：当前穿着卡、筛选（全部/收藏/主人夸过）、新增服装、设现在穿着、收藏、标记主人夸过、每套配图。

数据模型：outfits（名称/描述/分类/备注/图片/当前/收藏/夸过）。

| 动作 | 用途 |
|---|---|
| list_outfits | 列出全部服装含标记 |
| get_current_outfit | 取现在穿着的那套（无则 null） |
| add_outfit | 收录新服装，可带图片 |
| update_outfit / delete_outfit | 编辑 / 删除（含图片） |
| set_current_outfit | 设现在穿着（其余自动取消） |
| toggle_favorite / mark_praised | 收藏 / 主人夸过标记 |

## 6. 场景

功能：当前场景卡、新增场景、筛选（全部/收藏/家里/办公室/外出）、搜索、收藏、每场景氛围图 + 完整描述。

数据模型：scenes（名称/分类/氛围描述/图片/当前/收藏）。

| 动作 | 用途 |
|---|---|
| list_scenes | 按分类/收藏/关键词列出，含当前标记 |
| get_current_scene | 取当前场景（无则 null） |
| add_scene | 新增场景，可带描述和图片，可直接设当前/收藏 |
| update_scene / delete_scene | 编辑（含换图/移除图）/ 删除 |
| set_current_scene | 设当前场景（其余自动取消） |
| toggle_favorite | 收藏标记 |

## 7. 备份面板

功能：每晚自动备份开关、下次备份倒计时、最近备份日期/大小、「立即备份一次」、「同步核对」、保留份数/总大小/近 7 天统计、备份历史、Drive 接入状态（待连接/已连接）。

数据模型：backup_settings（单行）、backups、backup_requests。

| 动作 | 用途 |
|---|---|
| get_backup_status | 读开关、接入状态、下次运行、最近备份、统计、待处理请求数 |
| update_backup_settings | 开关每晚自动备份 |
| set_integration_status | 标记 Drive not_connected / connected / error（真授权后才可标 connected） |
| record_backup | 真备份完成后记账（日期/大小/位置/状态），历史行只能由此产生 |
| list_backups | 列备份历史（最新在前） |
| create_backup_request / get_requests / clear_requests | 面板按钮请求队列（立即备份/同步核对） |

大小显示统一按精确字节数格式化，避免标签与总计对不上；面板开着时每分钟自动刷新。
