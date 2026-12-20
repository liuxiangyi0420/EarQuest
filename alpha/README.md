# EarQuest V0.2 Alpha

将此目录内容部署到现有 GitHub Pages 仓库的 `alpha/` 子目录，访问 `/EarQuest/alpha/`。先保留 V0.1。也可在电脑运行 `python -m http.server 8000`，访问 localhost:8000。不要直接双击 HTML，采样需要 HTTP 服务。

包含森林10关、知识卡、5类题型、钢琴与尼龙弦吉他采样、XP、宝石、打卡、成就、错题复习。沿用旧版 localStorage 键读取记录，写入独立 v2 键；同源同存储环境才可迁移。旧版后10关保留但暂不可练习。采样源 TimGM6mb SoundFont，GPL-2，源文件、生成脚本及许可位于 audio/。音色为 SoundFont 渲染，不保证等同现场录音。音频预缓存完成后支持离线。没有云同步、完整40关、节奏敲击、真实录音验证或自适应算法。

部署时上传所有文件及 audio 文件夹；无需自定义 Actions。正式替换前备份旧版。每次修改资源应更新 sw.js 的 CACHE 名称。
