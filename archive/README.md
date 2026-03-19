# 📁 文档归档说明

**项目**: 建筑工程知识底座
**归档日期**: 2026-03-14
**归档人**: 三德子 🐈

---

## 📋 归档原因

### Phase 2-3技术栈调整

#### 原方案（已归档）

| 项目 | 原方案 | 文档 |
|------|--------|------|
| Phase 2 | 本地部署（vLLM、Ollama） | PHASE2_DEPLOYMENT_GUIDE.md |
| Phase 3 | AgentX框架 | MULTI_AGENT_ARCHITECTURE_V2.md |

#### 新方案（当前使用）

| 项目 | 新方案 | 文档 |
|------|--------|------|
| Phase 2 | 云端API（Qwen、智谱、百川） | PHASE2_CLOUD_API_DEPLOYMENT.md |
| Phase 3 | CrewAI（主）+ LangGraph（辅） | AGENT_FRAMEWORK_COMPARISON.md |

---

## 📁 归档文档清单

### Phase 2相关

| 文件 | 大小 | 归档原因 |
|------|------|---------|
| PHASE2_DEPLOYMENT_GUIDE.md | 9.4KB | 原方案：本地部署，改为云端API |
| PHASE2_STARTUP_REPORT.md | 3.4KB | 原方案报告，已过时 |
| PHASE2_STARTUP_CLOUD_API_REPORT.md | 3.6KB | 中间方案报告，已过时 |

### Phase 3相关

| 文件 | 大小 | 归档原因 |
|------|------|---------|
| MULTI_AGENT_ARCHITECTURE_V2.md | 15KB | 原框架：AgentX，改为CrewAI（主）+ LangGraph（辅） |

### 其他

| 文件 | 大小 | 归档原因 |
|------|------|---------|
| （暂无） | - | - |

---

## 📋 新文档清单

### Phase 2相关

| 文件 | 大小 | 说明 |
|------|------|------|
| PHASE2_CLOUD_API_DEPLOYMENT.md | 12KB | 云端API部署完整指南 |
| MULTIMODAL_LLM_CLOUD_SERVICE.md | 11KB | 多模态模型服务 |
| OCR_CLOUD_SERVICE.md | 8KB | OCR服务 |
| GRAPHRAG_CLOUD_SERVICE.md | 10KB | GraphRAG服务 |
| .env.template | 1.2KB | 配置文件模板 |
| PHASE2_COMPLETION_REPORT.md | 5.1KB | Phase 2完成报告 |
| CHINESE_LLM_SERVICE.py | - | 中文大模型服务代码（待补充） |
| MULTIMODAL_LLM_SERVICE.py | - | 多模态模型服务代码（待补充） |
| OCR_SERVICE.py | - | OCR服务代码（待补充） |
| GRAPHRAG_SERVICE.py | - | GraphRAG服务代码（待补充） |

### Phase 3相关

| 文件 | 大小 | 说明 |
|------|------|------|
| AGENT_FRAMEWORK_COMPARISON.md | 6.4KB | 多Agent框架对比报告 |
| PHASE3_STARTUP_REPORT.md | 3.6KB | Phase 3启动报告（已更新框架） |

---

## 🔄 文档更新记录

### PROJECT_PLAN_V2.md

**更新内容**:
- Agent框架：AgentX/LangGraph → CrewAI（主）+ LangGraph（辅）
- Phase 2部署方式：本地部署 → 云端API

**更新日期**: 2026-03-14

### PHASE3_STARTUP_REPORT.md

**更新内容**:
- Agent框架选择：基于AGENT_FRAMEWORK_COMPARISON.md的调研结果

**更新日期**: 2026-03-14

---

## 📋 参考文档

### 框架对比

| 文档 | 说明 |
|------|------|
| AGENT_FRAMEWORK_COMPARISON.md | 详细的多Agent框架对比（LangGraph、CrewAI、AutoGen、AgentX） |
| PROJECT_PLAN_V2.md | 更新后的项目规划（使用CrewAI + LangGraph） |

### 部署指南

| 文档 | 说明 |
|------|------|
| PHASE2_CLOUD_API_DEPLOYMENT.md | 云端API部署完整指南 |
| .env.template | 配置文件模板 |

---

## 💡 使用归档文档

### 查看归档文档

```bash
cd /home/songkl/.nanobot/workspace/construction-knowledge-base/archive
ls -l
```

### 恢复归档文档

如需恢复某个归档文档：

```bash
cp archive/文档名.md ./
```

---

**归档说明创建人**: 三德子 🐈
**创建日期**: 2026-03-14
**状态**: ✅ 已完成
