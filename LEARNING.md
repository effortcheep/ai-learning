# My AI Engineering Path
<!-- Managed by the ai-engineering-from-scratch learning skills.
     Repo: https://github.com/rohitg00/ai-engineering-from-scratch -->

## Mission
职业转型：想从零打好 AI 工程基础，把知识体系建扎实，为进入 AI 相关岗位做准备。最终目标是亲手构建并交付一个自主智能体（Agent）。

> 2026-08-12 路径调整：跳过 Phase 2-13，直接切入 Phase 14 Agent Engineering 以尽快实现 Agent 目标。后续按需补齐缺口。

## Placement
- Date: 2026-08-12
- Score: 2/10 — Math & Statistics 0/2, Classical ML 0/2, Deep Learning 0/2, NLP & Transformers 0/2, Applied AI 2/2
- Entry point: Phase 1 — Math Foundations
- Pace: ~5 hours/week

## Path
| Phase | Name | Status | Est. hours |
|-------|------|--------|------------|
| 0 | Setup & Tooling | Skip | -- |
| 1 | Math Foundations | Skip | -- |
| 2 | ML Fundamentals | Skip | -- |
| 3 | Deep Learning Core | Skip | -- |
| 4 | Computer Vision | Skip | -- |
| 5 | NLP — Foundations to Advanced | Skip | -- |
| 6 | Speech & Audio | Skip | -- |
| 7 | Transformers Deep Dive | Skip | -- |
| 8 | Generative AI | Skip | -- |
| 9 | Reinforcement Learning | Skip | -- |
| 10 | LLMs from Scratch | Skip | -- |
| 11 | LLM Engineering | Skip | -- |
| 12 | Multimodal AI | Skip | -- |
| 13 | Tools & Protocols | Skip | -- |
| 14 | Agent Engineering | Do | 42 |
| 15 | Autonomous Systems | Skip | -- |
| 16 | Multi-Agent & Swarms | Skip | -- |
| 17 | Infrastructure & Production | Skip | -- |
| 18 | Ethics, Safety & Alignment | Skip | -- |
| 19 | Capstone Projects | Skip | -- |

Your personalized path: ~1080.5 hours across 19 phases.

## Progress log
| Date | Lesson | Quiz | Note |
|------|--------|------|------|
| 2026-08-12 | 01-math-foundations/01-linear-algebra-intuition | 3/3 | 起点为 0（不清楚矩阵定义），通过手算点积/矩阵行与向量相乘/秩建立直觉；牢固掌握 LoRA 低秩思想
| 2026-08-12 | 01-math-foundations/02-vectors-matrices-operations | 2/3 | 熟练手算矩阵乘与形状推断；区分逐元素 vs 矩阵乘；初步理解逆=撤销、det=0 无逆；对 ReLU/max 概念生疏后经例算掌握
| 2026-08-12 | 14-agent-engineering/01-the-agent-loop | 3/3 | 理解 ReAct 三要素与轮次预算；掌握错误-as-observation 恢复机制；用手写 demo 验证幻觉工具恢复；分清 LLM=自动补全器 vs Agent=循环
| 2026-08-12 | 14-agent-engineering/02-rewoo-plan-and-execute | 2/3 | 掌握 Planner/Worker/Solver 三角色与 #E 引用替换；拓扑排序依赖理解到位；分清 ReWOO 省 token 原因；Q3 选型（ReWOO vs ReAct）混淆需复习
| 2026-08-12 | 14-agent-engineering/03-reflexion-verbal-rl | 2/3 | 理解 Actor/Evaluator/Self-Reflector 组件与 episodic memory=把反思注入下次 prompt；看懂 baseline 无记忆卡死 vs 有记忆收敛的对比；Q3 混淆 Reflexion 无效场景（已成功/外部失败）
| 2026-08-12 | 14-agent-engineering/04-tree-of-thoughts-lats | 3/3 | 用 Game of 24 手玩建立"搜索=多路径+换路"直觉；掌握树节点/展开/打分/剪枝概念；BFS=逐层展开+sort前8防组合爆炸；UTM MCTS 细节未深入（留待 Review 可选）
| 2026-08-12 | 14-agent-engineering/06-tool-use-and-function-calling | 1/2 | 生产实战线（deepseek-prod-agent 分支）：接入真实 DeepSeek API，模型自主调用 add/multiply/classify；验证器三态（坏枚举/缺字段/好调用）全部正确返回不崩溃；理解 messages 中 assistant+tool_calls 与 tool 关联机制；Q1 混淆 BFCL 2026 未解决问题（单轮已解决 vs 长链/记忆/动态决策未解决）
| 2026-08-12 | 14-agent-engineering/07-memory-virtual-context-memgpt | 2/2 | 重教后彻底掌握：RAM/磁盘/换页模型；驱逐≠删除（evicted 可检索）；记忆中毒（安全）vs 记忆腐烂（性能）已分清
| 2026-08-12 | 14-agent-engineering/08-memory-blocks-sleep-time-compute | 1/2 | 概念先行掌握三块便签/三层记忆/深夜保洁；代码读懂 Block 版本历史、invalidate 软删除（valid 置 False 可恢复）、sleep-time 只清归档不乱改便签；Q2 native reasoning/Thought标记 属未学概念，记入待学

## Review queue
- 02-vectors-matrices-operations：逆矩阵存在条件（det ≠ 0，方阵是必要非充分）
- 02-rewoo-plan-and-execute：Agent 模式选型——ReAct 适合短/未知环境/需响应式处理，ReWOO 适合结构化/已知工具/可并行
- 03-reflexion-verbal-rl：Reflexion 无效场景——已首次成功、外部失败（网络/工具）、反思变迷信
- 06-tool-use-and-function-calling：BFCL 2026 未解决问题——单轮函数调用已近解决，未解决的是记忆/动态决策/长链工具调用/幻觉检测
- 08-memory-blocks-sleep-time-compute：待学概念——原生推理（native reasoning）取代内联 Thought 标记；send_message/heartbeat 模式