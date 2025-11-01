# 反兴奋剂项目 - 实现计划

## 项目概述
构建一个专业的反兴奋剂信息平台，包括数据采集、知识抽取、比对分析和自动化报告生成。

## 技术架构建议

### 1. 后端框架与数据库
- **框架**：Python FastAPI（异步、轻量、易于扩展）
- **数据库**：
  - PostgreSQL（主数据库，存储结构化数据）
  - Redis（缓存、任务队列）
  - Elasticsearch（全文搜索，支持论文和新闻内容检索）
- **ORM**：SQLAlchemy + Alembic（数据库迁移）

### 2. 数据采集模块
- **爬虫框架**：Scrapy 或 Playwright（支持JavaScript渲染）
- **调度**：APScheduler（定时任务）
- **API集成**：
  - CrossRef API（论文数据）
  - News API（新闻采集）
  - 社交媒体爬虫（遵守各平台条款）
- **数据验证**：Pydantic

### 3. 内容分析与知识抽取
- **LLM集成**：
  - 调用 OpenAI/Claude API 进行摘要生成
  - 使用本地模型（Ollama + Llama 2/3）以降低成本和隐私风险
- **NER（命名实体识别）**：
  - Spacy + 自定义模型（针对化学物质名称）
  - 与目录数据库进行模糊匹配
- **文本处理**：NLTK、jieba（中文分词）

### 4. 数据比对与分析
- **模糊匹配**：FuzzyWuzzy、Levenshtein距离
- **化学信息**：RDKit（SMILES解析与相似度计算）
- **标准化**：规范化各类物质名称、别名、CAS号

### 5. 前端与报告生成
- **前端**：React + TypeScript（仪表板、数据浏览）
- **报告生成**：
  - Jinja2 模板（HTML生成）
  - Weasyprint 或 Puppeteer（HTML转PDF）
  - 支持定时导出和邮件发送（Celery + 邮件服务）

### 6. 部署与运维
- **容器化**：Docker + Docker Compose
- **CI/CD**：GitHub Actions
- **日志监控**：Python logging、ELK Stack

## MVP 实现步骤

### 第一阶段：核心数据模型与数据库
1. 设计 PostgreSQL Schema
   - substances 表（物质）
   - papers 表（论文）
   - products 表（药品/商品）
   - violation_cases 表（违规案例）
   - comparison_results 表（比对结果）
   - scraping_logs 表（采集日志）

2. 创建 Pydantic 数据模型
   - SubstanceModel
   - PaperModel
   - ProductModel
   - ViolationCaseModel
   - ComparisonResultModel

### 第二阶段：数据采集模块
1. 实现 CrossRef API 集成
   - 按关键词搜索论文
   - 存储 DOI、标题、作者、摘要、发表日期

2. 实现新闻/RSS 采集
   - 配置多个新闻源
   - 定时抓取，去重存储

3. 社交媒体关键词监测
   - 初期支持 X/Twitter API
   - 存储带时间戳和来源的帖子

### 第三阶段：LLM 内容分析
1. 集成 LLM API（Claude 或 OpenAI）
   - 论文摘要自动生成
   - 中英文双语总结

2. 命名实体识别
   - 使用 Spacy 提取化学物质名称
   - 与物质数据库进行匹配

### 第四阶段：数据比对
1. 上市药品成分比对
   - 从公开数据源导入国内上市药品
   - 自动比对成分与禁用物质列表
   - 生成风险标记

2. 模糊匹配算法
   - 处理别名、不同命名规范

### 第五阶段：自动化报告
1. 报告模板设计（Jinja2）
   - 重点论文摘要
   - 违规案例快讯
   - 疑似售卖线索
   - 可疑药品清单

2. 定时生成与发送
   - 月度报告自动生成
   - 导出为 PDF + HTML
   - 支持邮件订阅

### 第六阶段：前端仪表板
1. 数据查询界面
   - 物质搜索与详情
   - 论文与案例浏览
   - 比对结果查看

2. 管理后台
   - 数据导入/编辑
   - 采集配置管理
   - 日志查看

## 文件结构（建议）
```
反兴奋剂平台/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── database.py
│   │   ├── models/
│   │   │   ├── substance.py
│   │   │   ├── paper.py
│   │   │   ├── product.py
│   │   │   └── violation_case.py
│   │   ├── schemas/
│   │   ├── api/
│   │   │   ├── substances.py
│   │   │   ├── papers.py
│   │   │   └── ...
│   │   ├── scrapers/
│   │   │   ├── crossref.py
│   │   │   ├── news.py
│   │   │   ├── twitter.py
│   │   │   └── base.py
│   │   ├── analysis/
│   │   │   ├── llm_service.py
│   │   │   ├── ner.py
│   │   │   ├── comparison.py
│   │   │   └── normalizer.py
│   │   ├── reports/
│   │   │   ├── generator.py
│   │   │   └── templates/
│   │   └── tasks/
│   │       ├── scraping_tasks.py
│   │       └── report_tasks.py
│   ├── tests/
│   ├── requirements.txt
│   └── docker-compose.yml
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   └── ...
│   ├── package.json
│   └── Dockerfile
└── README.md
```

## 关键决策点

1. **LLM 选择**
   - 成本 vs 精度：OpenAI API(成熟但付费) vs 本地模型(Ollama)
   - 建议：初期使用本地模型，后期根据精度需求升级

2. **社媒数据采集**
   - 合规性：确保仅采集公开数据，遵守各平台ToS
   - 优先级：先从 X/Twitter 开始，再扩展

3. **数据库设计**
   - 关系型(PostgreSQL) vs 文档型(MongoDB)
   - 建议：PostgreSQL（结构化数据，易于复杂查询）

4. **部署方式**
   - 云服务(AWS/阿里云) vs 本地服务器
   - 建议：Docker 容器化，便于迁移

## 优先级排序
1. **High**: 物质数据库 → 论文采集 → LLM 摘要 → 基础报告
2. **Medium**: 新闻采集 → 药品比对 → 前端仪表板
3. **Low**: 社媒监测 → 违规案例数据库 → 高级分析
