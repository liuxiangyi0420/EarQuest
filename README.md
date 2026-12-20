# EarQuest 听音进阶 V0.1
中文、无依赖的 PWA 练耳应用。首批20关，每关随机5题，答对4题解锁下一关。音级题先播放主三和弦的分解音及主音，再播放目标音。首调音级训练不是绝对音高训练。

## 本地运行
在项目目录运行 `python3 -m http.server 8000`，浏览器访问 http://localhost:8000 。无需 npm。直接打开 index.html 可体验基础功能，但离线缓存需要 HTTP localhost 或 HTTPS。

## GitHub 发布
创建公开仓库 EarQuest，将本目录全部文件（包括隐藏的 .github 目录）提交到 main 分支。仓库 Settings → Pages → Build and deployment → Source 选择 GitHub Actions。在 Actions 中运行 Deploy EarQuest（如尚未自动运行）。成功后使用 Pages 显示的实际地址。

## iPhone 安装
Safari 打开部署后的 HTTPS 地址，点击分享 → 添加到主屏幕（若显示作为网页 App 打开，请开启）。首次联网加载并等待缓存安装后可离线练习。音频需用户主动点击播放。学习记录本地保存，清除网站数据可能导致丢失。

## 当前范围及限制
20个基础关卡、随机题、XP、星级、关卡级错误计数、钢琴白键及吉他前五品参考。后六章仅为规划。使用三角波合成音，不是真实乐器采样。无账号、云同步、打卡、间隔复习或录音识别。课程为原创初步规划，尚未与具体教材逐课核对。尚未进行 iPhone 真机验证。修改静态资源后请更新 sw.js 中的缓存版本。
