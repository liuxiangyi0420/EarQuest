# EarQuest V0.2 Beta

40关、四个世界；新增唱名、音程、节奏模仿、琴键复现、缺音及分解三和弦辨别。音色沿用 Alpha 的 TimGM6mb 采样渲染，授权见 audio/。节奏评分为固定速度间隔容差，不是专业节奏评估。关卡级错题记录；没有自适应算法。

部署：将本目录重命名 beta，整个目录上传到现有仓库根目录，访问 /EarQuest/beta/。保留 alpha 与根目录。Beta 与 Alpha 在同一 origin 共用 earquest-v2 本地记录；不同浏览器或独立安装环境不保证共享。首次联网加载完成后可离线使用。旧根目录 Service Worker 可能影响首次访问，可用无痕窗口验证，不要随意清除学习记录。

本地测试：在本目录运行 python3 -m http.server 8000，然后访问 http://localhost:8000。不要直接打开 index.html（音频 fetch 可能受限）。
