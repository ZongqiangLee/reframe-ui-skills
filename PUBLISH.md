# 从本地发布到 GitHub

建议仓库名为 `reframe-ui-skills`。一个仓库维护两个技能，发布时可分别下载。首版 `v1.0.0`。以下命令在仓库根目录执行，示例中的 OWNER 要替换为你的 GitHub 用户名或组织名。

## 1. 发布前确认

1. 使用包含 README.md、LICENSE、PUBLISH.md、install.py、skills/ 的目录。只发布这个目录，不要把上级应用项目、录屏、安装包、用户资料或服务配置加进来。
2. 核对 MIT 许可、年份和署名。当前署名是 Reframe UI Skills contributors。确认拥有所发布文本、代码和媒体的使用权。
3. 在浏览器分别打开两个 assets/demo.html。检查收藏、提交成功与失败、开关、长按中断、深色主题、长标题和密度切换。
4. 用下列命令试装到一个空的临时目录。Windows 示例使用 Python 3，其他系统将 py -3 改为 python3 并自选临时目录。不要把试装目录放进仓库。

```powershell
py -3 install.py --dest "$env:TEMP/reframe-skills-v1-test"
Get-ChildItem "$env:TEMP/reframe-skills-v1-test/*/SKILL.md"
```

应列出两份文件。重复执行安装预期会拒绝覆盖。安装到正式位置后，在新会话分别用 README 中的两条示例验证触发效果。

## 2. 选择一种发布方式

### A. GitHub 网页，无需命令行

1. 登录 [GitHub 新建仓库](https://github.com/new)，选择所有者，填写仓库名，选 Public。根目录已带 README 与 LICENSE，创建时不要重复生成。
2. 使用上传已有文件入口，拖入解压目录中的四个根文件和 skills 目录。不要仅上传 ZIP。检查预览中直接出现 skills/motion-controls/SKILL.md 和 skills/ui-refinement/SKILL.md。确认提交至默认分支。
3. 进入 Releases，创建新版本，输入 v1.0.0，从默认分支创建标签。填写标题、说明，上传两个单独的技能 ZIP，可选上传完整包。预览后点击 Publish release。进入下方第 3 节验收。

### B. Git 与 GitHub CLI

本机需安装 Git 与 GitHub CLI。先确认登录的是正确账号。仅在新建的独立仓库使用如下首次发布命令。若已有 .git，先检查 git status 和 git remote -v，避免推错远端。首次提交前检查 user.name、user.email，建议使用 GitHub 提供的 noreply 邮箱。

```powershell
git --version
gh --version
gh auth login
gh auth status
git init -b main
git add README.md LICENSE PUBLISH.md install.py skills
git diff --cached --stat
git diff --cached --check
git status --short
```

确认文件清单后继续。若已有 GitHub 空仓库，跳过 gh repo create，改用下方已有仓库流程。

```powershell
git commit -m "Release motion-controls and ui-refinement"
gh repo create OWNER/reframe-ui-skills --public --source=. --remote=origin --push
```

若已在网页创建空仓库，完成 git commit 后只执行下面两行连接并推送。已有 origin 时先核对地址，不重复添加。

```powershell
git remote add origin https://github.com/OWNER/reframe-ui-skills.git
git push -u origin main
```

任选一种方式完成首次推送后，再创建发布标签和附件。下列 PowerShell 命令在仓库外生成单技能压缩包。若文件已存在，先核对版本并换用新输出路径。

```powershell
git tag -a v1.0.0 -m "Reframe UI Skills 1.0.0"
git push origin v1.0.0
git archive --format=zip --prefix=motion-controls/ -o ../motion-controls-v1.0.0.zip v1.0.0:skills/motion-controls
git archive --format=zip --prefix=ui-refinement/ -o ../ui-refinement-v1.0.0.zip v1.0.0:skills/ui-refinement
gh release create v1.0.0 ../motion-controls-v1.0.0.zip ../ui-refinement-v1.0.0.zip --verify-tag --title "Reframe UI Skills 1.0.0" --notes "首发：按钮与图标反馈、界面精修。含两个离线实验、中文指南和验收表。"
```

## 3. 发布后验收

退出登录或开隐私窗口访问仓库和 Release，确认公开可下载。使用新目录克隆指定版本，核对目录结构并试装。

```powershell
git clone --branch v1.0.0 --depth 1 https://github.com/OWNER/reframe-ui-skills.git ../reframe-verify-v1
Set-Location ../reframe-verify-v1
py -3 install.py --dest "$env:TEMP/reframe-release-check-v1"
```

给用户的安装口令如下，转发前替换 OWNER。

```text
$skill-installer 从 https://github.com/OWNER/reframe-ui-skills 的 v1.0.0 标签安装 skills/motion-controls 和 skills/ui-refinement。
```

如果提示目标存在，先按 README 备份原目录。标签找不到时确认已推送标签。遇到认证错误，检查 gh auth status、仓库所有者和写入权限。不要把访问令牌写进文档或 Git 地址。

## 4. 后续版本

更新说明与演示，再做安装与交互验证。修复用 v1.0.1，增加向后兼容能力用 v1.1.0，破坏兼容性才升主版本。提交并推送新改动，替换标签和文件名重复发布。不覆盖已有标签。出现回归时让用户切回上一标签并发布修复版本。

参考 [GitHub 本地代码发布](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github)、[管理 Releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository)、[CLI 发布参数](https://cli.github.com/manual/gh_release_create)、[Codex 技能位置](https://developers.openai.com/codex/skills/)。
