# CurseForge 投稿资料

这套材料用于发布由 boostmerlin 维护的 Player Blacklist 简体中文修改版。当前安装包基于 `1.1.0-zhCN.1`，对应魔兽世界无限服。

| 后台字段 | 填写内容 |
| --- | --- |
| Project name | Merlin’s Player Blacklist |
| Summary | Keep personal player lists and get encounter or group alerts in WoW Forever, with a Simplified Chinese interface and support for Chinese two-part names. |
| Description | 复制 [description.md](description.md) 的全文，选择 Markdown 格式 |
| Project avatar | 上传 [logo.png](logo.png)，400 × 400 PNG |
| Game / Class | World of Warcraft / Addons |
| Main category / Additional category | PvP / Chat & Communication |
| License | MIT License |
| Source / Issues | [源码](https://github.com/boostmerlin/player-blacklist) · [问题反馈](https://github.com/boostmerlin/player-blacklist/issues) |
| File | 运行 [package.py](package.py) 后，上传本地生成的 `curseforge/ListaNegra-1.1.0-zhCN.1-CurseForge.zip` |
| Release type / Game version | Release / WoW Forever 1.60.1（Interface 16001） |
| Changelog | 复制 [changelog.md](changelog.md) 的全文 |

## 首次上传

1. 在作者后台创建项目，填写上表资料。项目页名称以后台可用为准。[创建项目](https://authors.curseforge.com/#/projects/create/choose-game)
2. 按下方命令生成本地 ZIP，在项目的 **Files → Upload File** 上传，填写游戏版本和更新日志。ZIP 内只有 `ListaNegra/`，清单位于 `ListaNegra/ListaNegra.toc`。项目 Logo 单独上传到 Project avatar。[官方提交流程](https://support.curseforge.com/support/solutions/articles/9000197241-creating-and-submitting-a-project)
3. 两个版本共用安装目录和账号存档。项目的 Relations 可将原版标为 **Incompatible**。发布前可在无限服添加“明月 星河”，重载后搜索“明月-星河”，再用 `/ln history` 和 `/ln test` 检查历史与提醒。[原版项目](https://www.curseforge.com/wow/addons/player-blacklist)

## 本地打包

在源码根目录运行以下命令。脚本使用 Python 3.9 及以上版本的标准库，读取当前 `ListaNegra/` 里的文件，将 ZIP 生成在 `curseforge/` 下。文件名中的版本取自清单，Git 会忽略生成的 ZIP。在发行包中，脚本更新显示名称、维护者和仓库地址，保留原版署名、MIT 许可和 `ListaNegraDB` 存档名。

```sh
python curseforge/package.py
```

脚本默认从 `ListaNegra/ListaNegra.toc` 读取 `X-Curse-Project-ID`。本项目的编号是 `1860316`。需要为另一个独立项目生成 ZIP 时，可用 `--project-id` 指定该项目的编号。

## CurseForge 自动打包

仓库根目录的 [`.pkgmeta`](../.pkgmeta) 将插件打包到 ZIP 顶层的 `ListaNegra/`。手动打包与自动打包共用同一份 TOC。

<details>
<summary>Logo 设计记录</summary>

使用内置 ImageGen 生成，再缩放为 400 × 400 PNG。生成提示词如下。

> 为玩家黑名单插件设计一枚原创无字方形 Logo。深墨蓝满版底色，中央一本打开的象牙白名册，左页用深色负形刻出人物半身剪影，右页两行粗墨线。一笔朱砂红斜线划过人物条目。用少量大色块和清晰的木刻轮廓，四周留出呼吸空间，缩至 32 像素仍能辨识。避免文字、游戏商标、水印和外框。

</details>
