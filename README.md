# Merlin’s Player Blacklist · 简体中文修改版

魔兽世界无限服（WoW: Forever）玩家黑名单插件，可记录野外、副本和团队中的玩家，并在遇见或组队时提醒。

本项目基于 [AndresNG97/black-list](https://github.com/AndresNG97/black-list) 的 **1.1.0** 版本修改，已合入上游提交 [`3052125`](https://github.com/AndresNG97/black-list/tree/305212525e4dab9c186bff6c8f3a220b05abcb87)。这是由 **boostmerlin** 维护的非官方汉化修改版，保留原作者署名和 MIT 许可。

当前版本：**1.1.0-zhCN.1**，包含原版 1.1.0 的击杀历史和组队历史功能。

## 相比原版修改了什么

| 修改 | 说明 |
| --- | --- |
| 修复中文首字乱码 | 手动输入玩家姓名并保存时，按完整 UTF-8 字符处理首字，避免中文首字被截断；兼容原有英文和重音字母姓名。 |
| 简洁汉化 | 新增简体中文界面，覆盖 258 个界面文本键，包括列表、历史、原因、提示、设置和帮助。简体中文客户端自动启用，保留原有英文、西班牙文支持。 |
| 支持空格全名 | 姓名输入框可粘贴无限服的“主名 次名”，同时兼容“主名-次名”、连续空格、制表符、全角空格和不换行空格。 |
| 兼容旧记录 | 首次加载时修正旧版将带空格全名存入姓名字段的记录，保留备注等资料；出现记录冲突时保留原记录。 |
| 改进列表搜索 | 搜索框可直接粘贴带空格的全名，也保留姓名片段和备注搜索。 |
| 补齐提醒默认值 | 修复上游 1.1.0 中提醒缩放默认值被误写进注释的问题，新安装时保留正常的默认大小。 |
| 修复组队历史计数 | 在队伍中清空或删除历史后，下次记录从 1 次开始，避免显示 0 次。 |
| 补充自动检查 | 增加 20 项测试，覆盖姓名、匹配、旧数据迁移、搜索、历史记录、翻译格式和 Lua 5.1 语法。 |

插件运行代码的修改集中在 `Domain/Names.lua`、`Domain/Blacklist.lua`、`Domain/Settings.lua`、`Application/App.lua`、`UI/ListPage.lua`、新增的 `Locales/zhCN.lua` 和加载清单 `ListaNegra.toc`。详细记录见 [更新日志](ListaNegra/CHANGELOG.md)。

## 历史记录（原版 1.1.0 功能）

输入 `/ln history` 或点击“历史”页：

- **击杀记录**：记录疑似击杀你的敌方玩家、次数、时间和地点。击杀者由死亡前的目标信息推测，可能认错人。
- **组队记录**：记录一起进过小队或团队的玩家、次数、时间和地点。同一队伍重复检测不重复计数；沿用上游规则，重载后距该玩家上次记录不足 5 分钟时不增加次数，超过该窗口可能再次计数。
- 两栏各保留最近 **300 人**，不要求玩家已在黑名单中；只记录升级后检测到的玩家。
- 点击记录可添加或编辑黑名单；右键可移除记录，两栏可分别清空。清空历史保留已有黑名单。

## 下载与安装

1. 从 [最新发布页](https://github.com/boostmerlin/player-blacklist/releases/latest) 下载 **ListaNegra-1.1.0-zhCN.1.zip**。
2. 解压，将其中的 **ListaNegra** 文件夹放入 `World of Warcraft\_forever_\Interface\AddOns\`，确认结构为 `AddOns\ListaNegra\ListaNegra.toc`。
3. 首次安装后重新启动游戏，在插件列表启用“玩家黑名单”。更新已加载的版本后，输入 `/reload` 重新加载。
4. 输入 `/ln` 打开插件。

通过 **Code → Download ZIP** 下载源码时，使用仓库内的 `ListaNegra` 子文件夹即可。GitHub 仓库名是 `player-blacklist`，游戏内插件文件夹名仍需保持 `ListaNegra`。

## 姓名匹配与资料更新

- 无限服使用主名和次名。例如，在界面输入 `张三 星河` 或 `张三-星河`，会匹配同一个全名；次名不同的玩家分开记录。建议直接复制完整姓名。
- 完整姓名匹配会规范化大小写与分隔符；记录中已有 GUID 时，也会用 GUID 查找对应玩家。
- 空格全名支持界面添加、列表搜索和 `/ln search`。命令行添加、删除请使用 `主名-次名`，避免与命令的其他参数混淆。
- 自动读取等级、种族、职业是原版已有功能。检测到名单中的目标、焦点、鼠标指向、姓名板或队伍成员时，会更新游戏允许读取的资料；提醒冷却不影响资料刷新。邀请提醒本身不会获取这些资料。
- 需要附近玩家提醒时，可输入 `/ln nameplates` 开启相关姓名板设置。游戏隐藏玩家身份时，插件可能无法识别。
- 已被旧版截坏的姓名无法自动推断补回，需按正确全名重新添加。

常用命令：`/ln` 打开窗口，`/ln history` 查看历史，`/ln alerts` 打开提醒设置，`/ln check` 检查队伍，`/ln help` 查看帮助。

## 开发验证

使用 Python 和 Lupa 提供的 Lua 5.1 运行测试：

```sh
python -m pip install -r tests/requirements.txt
python -X utf8 tests/test_addon.py -v
```

测试使用模拟游戏接口，不读取或修改游戏内的黑名单数据。发布前 20 项测试全部通过，覆盖旧版本升级、历史计数与清空、组队重载去重及中文姓名处理。

## 来源与许可

- 原作者：**AndresNG97**。
- 原版源码：[AndresNG97/black-list](https://github.com/AndresNG97/black-list)。
- 原版发布：[CurseForge · Player Blacklist](https://www.curseforge.com/wow/addons/player-blacklist)。
- 本修改版：[boostmerlin/player-blacklist](https://github.com/boostmerlin/player-blacklist)。
- 许可：[MIT](LICENSE)，保留原作者的版权声明。
