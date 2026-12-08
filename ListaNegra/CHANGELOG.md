# Changelog

## 1.1.0-zhCN.1 · 合入上游 1.1.0

- 合入上游提交 `305212525e4dab9c186bff6c8f3a220b05abcb87` 的全部运行代码更新。
- 新增“历史”页，分别记录疑似击杀者和组队玩家，以及次数、时间和地点；每栏保留最近 300 人。
- 支持从历史添加或编辑黑名单、移除单条历史、分别清空两栏；使用 `/ln history` 打开。
- 补齐历史页面和命令帮助的简体中文翻译。
- 保留中文首字修复、空格全名匹配、旧记录迁移和列表搜索改进。
- 恢复上游因注释拼接而遗漏的提醒缩放默认值，避免新安装时设置项缺少数值。
- 修复仍在队伍中清空或删除历史后，重新检测该队友会显示“组队 0 次”的问题。
- 增加历史计数、组队重载去重、旧数据保留、清空隔离和中文编辑入口的测试。

## 1.0.3-zhCN.2 · 非官方简体中文修改版

基于 AndresNG97 的 Player Blacklist 1.0.3，保留原作者署名和 MIT 许可。

- 修复手动保存中文姓名时，首字因 UTF-8 字节被截断而乱码的问题。
- 新增简体中文翻译，覆盖 238 个界面文本键，保持译文简洁。
- 姓名输入框支持“主名 次名”和“主名-次名”，兼容常见复制空格。
- 首次加载时修正旧版保存的空格全名，保留备注等资料；冲突记录保留，已损坏的姓名不自动猜测修复。
- 列表搜索支持直接粘贴空格全名，保留姓名片段和备注搜索。
- 新增 11 项自动测试，检查姓名处理、匹配、迁移、搜索、翻译和 Lua 5.1 语法。

下方为原版更新记录。

## 1.1.0

- **New History tab**, with two separate lists side by side:
  - **Killed me**: every enemy player who seems to have killed you, how many times, when and where. They don't need to be on a list.
  - **Grouped with**: everyone you were in a party or raid with, how many groups together, when and where.
- Click someone in the history to add them to a list (or edit them if they're already on it). Right-click for both lists and to remove them from the history. Each list has its own Clear button.
- New `/ln history` (`/ln historial`) opens it.
- Each history keeps the last 300 people; the oldest are dropped.

## 1.0.3

- **Fixed the "blocked action" popup on every alert.** WoW Forever (Midnight engine) no longer lets add-ons set raid markers, so the raid marker option is gone. The icon above the nameplate still works.
- **Open world: better nearby detection.** Players on the list are also detected when you focus them, and a nameplate that shows up before the player's name has loaded is checked again a moment later.
- New `/ln nameplates`: turns on enemy nameplates and Always show nameplates, which nearby detection needs (about 40 yards). If they're off, the add-on tells you once when you log in.
- Internal: the code is reorganized as a hexagonal architecture (Domain, Application, Adapters). Nothing changes in game, and your lists and settings are kept.

## 1.0.2

- **Dungeons / Raids: alert when you invite someone on the list.** Before, only invites you received alerted.
- When you join a group, everyone in it who is on the list alerts as soon as you're in (the game doesn't show a group's members before you accept).
- The "When they invite you" option is now **Invites** and covers both directions.
- New `/ln check`: shows what the add-on reads from each group member and whether they're on your lists.

## 1.0.1

- The add-on is now called **Player Blacklist** (it was ListaNegra). Your lists and settings are kept.
- Code comments in English.

## 1.0.0

First public release.

- **English by default.** Spanish clients (esES, esMX) get the Spanish translation automatically.
- English commands: `/ln alerts`, `/ln reasons`, `/ln remove`, `/ln search`, `/ln minimap`, `/ln test`, `/ln help`. The Spanish ones keep working.
- New `/blacklist` command (same as `/ln`).
- Reasons can be typed with English keywords too (`toxic`, `leaver`, `camper`...). `/ln reasons` lists them.
- The Open world list no longer alerts on group or invites: in the open world they're enemies. Only Dungeons / Raids alerts for those.

## 0.4.0

- Full UI/UX review: modern windows (scroll lists, menus, dropdowns), clearer settings, a movable and resizable alert, a minimap icon and an Options → AddOns entry.
- Alerts set up per list: when, how, icon, sound, color, duration and cooldown.
- Preset reasons for both lists.
- Fixes for raid markers in combat, accented names and duplicate alerts.
