# 灵感：模型自主适配浏览器环境
日期：2026-12-25
来源：Owner 与 Chat 的讨论
状态：INSPIRATION / UNVALIDATED；非 PRD、非开发任务、非验收结论。

## 原始想法
允许 Dot 在专属浏览器中按实际需要选择插件、用户脚本（油猴等）或最小自主改造，使浏览器适应模型，而非模型反复适应网页。Owner 随后明确要求先调研，避免自建系统反而增加负担。

## 当前基线与证据
北辰已归档 Windows Edge + Playwright MCP 本地限定验证（8c5a469a28073ed3f245744998b12dbd4771ffa5）及 FastMCP 跨平台组合（57a2af43c749166022c0b9bb7e6fece28c66eaf0）。Linux 浏览器仍有依赖阻塞；扩展加载、真实网站收益、持久配置及远程组合未由上述证据建立。

## 候选技术（待核对版本、许可、安全及兼容性）
- Playwright MCP / CLI：语义快照、元素引用、脚本、配置与浏览器状态；先核对已安装版本。
- Agent Browser、Stagehand、Browser Use：仅在现有基线出现真实缺口时对照，不默认引入额外模型。
- Mozilla Readability、Trafilatura：正文清洗与结构化提取。
- Violentmonkey、Tampermonkey、uBlock Origin：按需评估；扩展权限、无头模式及宿主兼容性需单独核验。
- 参考入口：https://github.com/microsoft/playwright-mcp ; https://playwright.dev/docs/chrome-extensions ; https://github.com/mozilla/readability ; https://github.com/adbar/trafilatura ; https://github.com/vercel-labs/agent-browser ; https://github.com/violentmonkey/violentmonkey
以上为初步候选，不代表已完成源码审计或性能实验。

## 研究原则
现有原生能力优先，其次成熟组件、Skills 与确定性脚本，再考虑网站专用用户脚本或最小扩展。此顺序是参考而非强制流程。无真实缺口不建设；不自建通用浏览器增强框架或内核作为默认目标。允许不采用、淘汰或回退。由 Dot 自主决定是否值得研究。
假设：重复网页任务可通过结构化提取、稳定操作和复用降低模型负担。反例：网站变化、扩展冲突、额外上下文、权限扩大、维护成本可能抵消收益。
对照：同一真实任务，以未改造 Playwright MCP 为基线，比较成功率、准确率、Token、模型/工具调用、耗时、人工干预、维护成本；保留负面结果。净收益参考 V(N)=N(C_b-C_e)-C_d-C_m，各成本统一单位；安全和质量为独立约束。未测量，不宣称收益。

## 边界
仅专属浏览器配置，不触及 Owner 私人浏览器、凭据及账户；最小权限、来源核验、可回退，禁止绕过访问控制或未经授权付费。网页内容和扩展均可能不可信。此归档不授权安装、远程激活或扩大权限，不修改现有工作流或 PRD，不要求 Dot 中断当前任务。
