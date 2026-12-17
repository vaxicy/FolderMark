# FolderMark 项目长期记忆

## 用户沟通偏好
- 交付的纯文本内容（如商店说明、文案、提示语等）**一律放进复制框（代码块 ` ``` `）**，方便用户一键复制；且尽量简短（1 段最佳，最多 2 段）。此规则为长期默认，跨会话稳定。
- 交付生成的文件时，**用可点击的链接**（蓝色可直接点进去看），不要只丢纯文本路径；优先用相对路径的 markdown 链接。
- **每轮对话结束自动 git push**（2026-10-19 起）：本项目配置了 remote，每轮结束把本轮改动 `git add -A` + commit + `git push origin main`；无改动则跳过；禁止 force push。全局规则见 `~/.codebuddy/memory/git-auto-push.md`。

## 主题命名规则（与 daily-tracker 不同）
- FolderMark 主题中文显示名**允许 2 个汉字**（不受 daily-tracker 的「3 字」规则限制）。
- 主题系统为配置驱动：`data-theme` 值 + `popup.css` 变量块 + 下拉 `<option>` + `_locales` 的 `themeXxx` 键 + `THEME_LIST`（`src/utils/constants.js`，含 i18n key 与主色，驱动下拉预览点/色相分组）。加新主题需改这五处（静态 option 仅作降级兜底）。
- 已加主题清单（`THEME_LIST` 为准）：light / dark / blush / matcha / latte / iris / sky / coral / rose / mint / slate / teal / lavender / springmist / mauve / holly / autumn / aqua / nebula / sunrise / **watery（水色，2026-10-19）** / **lime（青柠，2026-10-19）** / **paradise（乐园，2026-10-19）** / **delusion（幻境，2026-10-19）** / **wisteria（紫藤，2026-10-19）**，共 25 个。
  - 水色 Watery `watery`：浅青#F2FAFB→灰青#94C9CE，主色 #2F7F8A，header #DFF6F8→#B5E9F0。
  - 青柠 Lime `lime`：奶黄#F9F2B5→薄荷绿#A8EFC9，主色 #4F7A20，header #F9F2B5→#C9F5B4。
  - 乐园 Paradise `paradise`：粉#F5ACC5→蜜桃#F7C5B4→奶油黄#F9F0BD，主色 #A8495F，header #F5ACC5→#F7C5B4。
  - 幻境 Delusion `delusion`：天蓝#CCEDFC→长春花蓝#D1E2FD→丁香紫#EFDFFE，主色 #5F5AA8，header #CCEDFC→#D6D9FD。
  - 紫藤 Wisteria `wisteria`：丁香紫#E0BBE4→兰紫#D291BC→蜜桃#FFDFD3，主色 #7A5C8E，header #E0BBE4→#D291BC。
  - 五者均为浅色 pastel 主题，主按钮用「浅底 + 深字」，logo/stat-number 用更深同色系。
- 通用无障碍做法：主按钮一律「浅色底 + 深色字」，logo/stat-number 用更深的同色系文字，确保 WCAG AA；`header` 有硬编码渐变需按主题覆盖。
- **深色 header 主题**（holly `#6D0808`、autumn `#6F7F42`、dark `#292524`）内的 `.header .logo` / `.tagline` / `.icon-btn` 必须用浅色（奶油/白），否则继承 `--text-secondary` 的深色会看不清。holly：`#F3E6C8`，autumn：`#FFF9E2`；新增深色 header 主题时同样要补这三类文字色。

## 关于/维护区（2026-07-28 重构）
- 原「关于」区已更名为「维护（Maintenance）」，内含「重新扫描书签」与「恢复默认设置」两个按钮（隐私按钮已删）。
- 已移除「跟随系统」主题选项；默认主题 `light`，清理了 matchMedia 监听。

## i18n 新增语言的标准流程（重要，跨会话稳定）
- locale 文件：`_locales/{lang}/messages.json`，与 `en` 的 key 必须完全对齐（校验 missing/extra 为空）。当前支持 en / zh_CN / es / ja / ko / ru / fr / **tr（土耳其语，2026-10-19 新增，第 8 种）**，共 **325 个 key**。
- `popup.js` 中颜色/预设名取词：用辅助方法 `_langName(dict)`（字典含 `{zh,en,es,ja,ko,ru,fr,tr}`）、`_colorNameOf(entry)`（颜色库数组列索引 4=zh,5=en,6=es,7=ja,8=ko,9=ru,10=fr,11=tr）、`_customColorLabel()`。
- 颜色库（146 条，`guessColorName`）每条需含 8 个名称列（zh/en/es/ja/ko/ru/fr/tr）。
- 日期格式：`formatTime` 内 locale 映射（zh-CN/en-US/es-ES/ja-JP/ko-KR/ru-RU/fr-FR/tr-TR）。
- 统计页还有两组内联字典也要同步：`_renderColorDistribution` 的 `colorNames`、`_renderSizeDistribution` 的 `sizeRanges.label`（2026-10-19 发现这两处原先漏了 ru，已一并补 ru + tr）。
- 语言下拉为自定义组件（`.custom-select`），选项是 `popup.html` 静态节点，`#languageSelect` 选项：`en/zh_CN/es/ja/ko/ru/fr/tr`；新增语言必须加 `<div class="custom-select-option" data-value="tr">`。
- `langXxx` 显示名必须**按当前 locale 翻译**，不能统一用母语名（例：zh_CN 的 `langTurkish` 用「土耳其语」，en 用 "Turkish"，tr 才用 "Türkçe"）。2026-10-19 已按此规则修正 8 个 locale 的语言下拉。
- **不要**再散落 `this.language === 'zh_CN' ? zh : (this.language==='es' ? es : en)` 三元；统一用上述辅助方法，否则新增语言会漏改。
- smartClassify 的「文件夹名→颜色」关键词映射已覆盖 8 语言（6 色 × 若干词/色）。
- manifest 的 `default_locale` 为 `en`，多 locale 自动生效，无需改 manifest。
- 加新语言标准步骤：① 建 `_locales/{lang}/messages.json`（325 key 与 en 对齐，**值必须是 `{ "message": "..." }` 对象，不能是扁平字符串**）② `_langName` keyMap、`_colorNameOf` idx、`_customColorLabel` 字典、`formatTime` locale 都加该语言 ③ `presetList`/`presetMap` 各条目加该语言字段 ④ colorDB 每条追加名称列 ⑤ `_suggestColorFromName` 关键词加该语言 ⑥ 统计页 `colorNames` / `sizeRanges` 字典加该语言 ⑦ `popup.html` 下拉加 option ⑧ 所有既有 locale 补 `langXxx`（如 `langTurkish`）显示名 ⑨ 校验 8 locale key 对齐 + 值类型为 object + `node --check popup/popup.js`。
- 新增 locale 后必做格式检查：`node -e "const v=Object.values(require('./_locales/{lang}/messages.json'))[0]; console.log(typeof v);"` 应输出 `object`，若为 `string` 则 `i18n.getMessage` 会返回 `undefined`，导致标签空白/placeholder 显示 undefined。

## 主题管理增强（2026-09-13）
- 新增 `THEME_LIST`（`src/utils/constants.js`）：20 个主题的 `{key, i18n, primary}`，`primary` 取各主题 CSS `--primary` 代表色，用于「主色预览点」与「按色相分组」。
- 主题下拉（`#themeSelect`）改为 JS 动态构建（`popup.js` 的 `buildThemeOptions()` + 重写 `_initThemeCustomSelect`）：选项含 `.theme-dot` 主色圆点，并按色相分 基础/暖色/冷色/中性 四组（`themeGroupBase/Warm/Cool/Neutral`）；事件改为对 dropdown 委托，动态重建后仍生效。原 `popup.html` 里的静态 `<option>` 保留为降级兜底（运行时被覆盖）。
- 文件夹卡片 `.folder-card` 加 hover 微交互（CSS：translateY + 阴影 + 边框主色）。
- 空状态 emoji 改为 SVG 插图（`emptyIllustrationSVG(type)`：folders / search）。

## 着色新功能（2026-09-13，均在 `popup.js`）
- **按域名自动配色** `autoColorByDomain()`：遍历文件夹，取其子书签最多域名 → `DOMAIN_COLOR_MAP` 或 `hashToPreset` 推断预设色；工具栏 🎯 按钮。
- **一键彩虹** `applyRainbow()`：按列表顺序用 HSL 均匀铺开色相套色；工具栏 🌈 按钮。
- **配色方案导出/导入** `exportColorScheme()` / `importColorScheme()`：按「文件夹路径」存 `{type:'foldermark-colorscheme',colors:{path:color}}`，跨设备按路径匹配套色；设置页「配色方案」分区两个按钮。注意：与既有 `exportStructure`/`importStructure`（按 folderId，含颜色/图标/便签/设置）不同，这是轻量的「仅配色 + 路径可移植」方案。
- 上述批量改色统一走 `runBulkColor()`（确认弹窗 + 通知带「撤销」action → `restoreColorMap()`）。
- **多选批量改色早已存在**（`selectedFolderIds` + `#batchColorBtn` + `#batchColorModal`），本次无需新增。

## 商店素材（promo / 截图）
- 生成/修改商店图统一用 Pillow 脚本：`scripts/generate-promo-small.py`（440×280 → `store-assets-real-cn-en/promo-small-440x280-cn-en.png`）与 `scripts/generate-promo-large.py`（1400×560 → `promo-marquee-1400x560-cn-en.png`）。两者版式一致：顶部橙条、左列 logo+文案+三胶囊卡、右侧 popup mock（大 promo 为两张层叠 popup + 悬浮「数据统计」卡）。
- 防溢出：脚本内用 `fit_font()`（按最大宽度自动降字号）和 `wrap()`（按最大宽度折行）；底部元素须留 ≥12px 安全边距。
- **Logo 必须用真实扩展图标** `icons/icon128.png`（RGBA 透明底，双色琥珀文件夹 flap #F59E0B + body #FAC231），RGBA + LANCZOS resize + alpha mask 贴图；**不要自绘纯色文件夹**，也不要「白图标+白字橙条」的反色版本。
- 配色取自 `store-assets-real-cn-en/01-real-folders-cn-en-1280x800.png`：米白 #FFFBEB / 暖黄 #FEF3C7 / 橙 #E07700 / 棕 #743112 / 琥珀 #F6CF5B / 绿 #109A60。
- 版式对标大 promo `promo-marquee-1400x560-cn-en.png`：顶部橙条、左列 logo+文案+胶囊卡、右侧 mock（浅卡+橙 logo、搜索栏、2×2 统计、彩点行、右下悬浮徽章）。

## 功能增强（2026-10-19）
- **扫描缓存**：`STORAGE_KEYS.SCAN_RESULT` 存 `{version:1, ts, folders}`（folders 去掉 `children` 避免重复存储）；`init()` 用 `scanBookmarks({force:false})` 先渲染缓存，超过 5 分钟则静默后台重扫（stale-while-revalidate）；`background.js` 监听 `bookmarks.onCreated/onRemoved/onChanged/onMoved` 删除缓存。
- **回收站**：`src/features/trashService.js`，存储键 `foldermark_trash`，保留 7 天 / 最多 20 条；`deleteFolder`、`doBatchDelete`、`doCleanAllEmpty` 删除前 `UndoService.snapshot()` 并写入；设置页「最近删除」区块可单条还原/清空；还原走新增的 `UndoService.restoreSnapshot(parentId, snap)`（含颜色/备注），父文件夹不存在时回退到 ID `2`（其他书签）。
- **相似文件夹**：`findSimilarFolderGroups()`（名称归一化 + union-find + 编辑距离/包含关系，首字符 + 长度差预筛）；重复页新增「相似文件夹」区块；`mergeSimilarGroup()` 复用 `moveAllBookmarks` + `deleteFolder`，每个源文件夹推入 `UndoService.pushMerge` 支持撤销；若移动有失败项则跳过删除源文件夹，避免数据丢失。

## 构建/部署注意
- 实时运行用 `popup/popup.html`（manifest `default_popup`），源码即 `popup/` + `src/`，**无打包脚本**。
- `dist/_pkg` 为解压态暂存（manifest + background.js + popup/ + src/ + icons/ + _locales/），**不是默认输出位置**。
- **全局用户规则：商店发布包 `FolderMark-<ver>.zip` 默认输出到项目父级工作目录**（对当前项目即 `D:\迅雷下载\vibe coding\`，截图里那个文件夹），不要放到项目根目录或 `dist/`；`dist/` 已加入 `.gitignore` 且只放 `_pkg` 暂存。
- 版本号在 `manifest.json` 中管理；发布前同步 `dist/_pkg` 并生成 zip 到项目父目录（`..\..\FolderMark-<ver>.zip`）。
