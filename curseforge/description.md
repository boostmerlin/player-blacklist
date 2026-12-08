Merlin’s Player Blacklist keeps separate lists for open-world PvP and dungeon or raid groups in World of Warcraft: Forever. Add a player with a reason or a private note. The add-on can warn you when it detects a listed player nearby or when you group with someone on your list. Your lists, notes and encounter history are saved locally for your WoW account.

**What this fork changes**

The Simplified Chinese client automatically uses the translated interface, including the list editor, history and settings. Saving a Chinese name preserves its first character. You can paste a two-part name such as `明月 星河` into the editor or search box. It matches `明月-星河`, while a different second name stays a separate entry. On upgrade, older entries saved with a space are normalized when they can be matched without a conflict.

Type `/ln` to open your lists. Use `/ln history` for the history introduced in Player Blacklist 1.1.0. It shows who you grouped with and who may have killed you. The add-on estimates the killer from targeting information in the seconds before your death.

**Switching from Player Blacklist**

This is a standalone replacement for the original. Both editions install to `Interface/AddOns/ListaNegra` and use the same saved data. Keep only one edition installed and managed at a time. Before switching, exit WoW and back up `_forever_/WTF/Account/<account>/SavedVariables/ListaNegra.lua` if it exists. For manual installation, extract the ZIP so that `_forever_/Interface/AddOns/ListaNegra/ListaNegra.toc` exists, then restart WoW.

**简体中文**

Merlin’s Player Blacklist 是适用于《魔兽世界》无限服的玩家黑名单插件。野外和副本名单可以分别记录玩家、原因和备注，遇到名单中的玩家或与其组队时可以收到提醒。名单、备注和历史保存在本机账号存档里。

简体中文客户端会自动使用中文界面。手动保存中文姓名时能保留完整首字。在添加窗口或搜索框粘贴“明月 星河”，也能匹配“明月-星河”，次名不同的角色会分开记录。输入 `/ln` 打开名单，`/ln history` 查看原版 1.1.0 引入的组队与疑似击杀者历史。

本版和原版共用 `ListaNegra` 安装目录及存档，一次只安装和更新其中一个版本。切换前退出游戏，备份账号 `SavedVariables` 目录中的 `ListaNegra.lua`。

**Credits and support**

This unofficial fork is maintained by boostmerlin. It is based on Player Blacklist 1.1.0 by AndresNG97, published on CurseForge by CritikalOwen. Distributed under the MIT License.

[Original CurseForge project](https://www.curseforge.com/wow/addons/player-blacklist) · [Original source](https://github.com/AndresNG97/black-list) · [Fork source](https://github.com/boostmerlin/player-blacklist) · [Report a problem with this edition](https://github.com/boostmerlin/player-blacklist/issues)
