# EarQuest V0.3 — release6 候选版
将 v03 目录完整上传到 GitHub Pages；建议先命名 v03-release 测试，再覆盖正式 v03。显示版本仍为 V0.3。保留 earquest-v2 本地存储键；同源不同路径共享记录，测试可能改变正式进度。先备份记录（浏览器开发者工具 localStorage）。
测试：node verify.cjs；python audio_check.py（需 ffmpeg、numpy、scipy）；启动本地 HTTP 服务端口8765 后 python browser_check.py（需 playwright、Chromium）。浏览器测试在当前环境被策略阻止。音频检测为预期频率附近的自相关估计，不是完整播放链验证。未完成教材逐章审查、iPhone 真机及完整视觉动画验收。不可视为正式验收完成。
