# Reframe UI Skills

两个可独立安装的中文 Codex 技能，适用于已有代码库。每个技能附一份实践检查表和一个离线 HTML 实验。无模型绑定、无运行时依赖、无遥测。

| 技能 | 用途 | 离线示例 |
| --- | --- | --- |
| [motion-controls](skills/motion-controls/SKILL.md) | 设计收藏、提交、弹性开关和可取消的长按反馈 | [四种动作](skills/motion-controls/assets/demo.html) |
| [ui-refinement](skills/ui-refinement/SKILL.md) | 提炼视觉规则、调整密度、主题与信息层级，保留原操作路径 | [密度试验](skills/ui-refinement/assets/demo.html) |

在仓库下载 ZIP 并解压，进入包含 install.py 的目录。直接双击各目录下的 assets/demo.html 即可体验。GitHub 的文件页面默认显示源码。

## 安装

任选一种。对不熟悉的来源先检查 SKILL.md 和脚本。

- Windows 运行 `py -3 install.py`。macOS 或 Linux 运行 `python3 install.py`。使用 Python 3.9 或更高版本。默认写入用户主目录下的 `.agents/skills`，不覆盖同名目录。加 `--only motion-controls` 或 `--only ui-refinement` 可单独安装。加 `--dest "项目路径/.agents/skills"` 可指定项目。
- 无 Python 时，把所需技能文件夹直接复制进 `~/.agents/skills/`。路径应为 `~/.agents/skills/motion-controls/SKILL.md`，不要多套一层 skills。
- 已发布到 GitHub 后，也可将浏览器中的本仓库地址连同下面一句发给 Codex。

```text
$skill-installer 请从我提供的 GitHub 仓库安装 skills/motion-controls 和 skills/ui-refinement，使用 v1.0.0 标签。
```

重开 Codex 或新建会话，在技能选择器中查找对应名称。项目级安装需要打开对应项目。两种安装位置选一个即可。

## 试用

```text
$motion-controls 给收藏按钮加短回弹，保留现有计数和接口，失败时恢复原状态。测试键盘和减少动态效果。
$ui-refinement 保留所有操作，在 1280×800 的工具列表里多显示两行。检查窄窗、长名称和明暗配色，给我改前改后对照。
```

## 更新与卸载

关闭相关会话，将已安装的同名文件夹移到技能扫描目录外备份。更新时安装新版本，回滚时移走新版本并放回备份。卸载时只移走对应文件夹。若找不到技能，核对项目路径、目录层级和 SKILL.md 的大小写，检查是否出现重名。

[发布与验收流程](PUBLISH.md) · [Codex 技能文档](https://developers.openai.com/codex/skills/) · [MIT 许可](LICENSE)

只包含原创说明与示例。技能不会自动添加项目依赖、读取账户或调用远程接口。
