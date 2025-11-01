# 反兴奋剂信息平台 MVP

一个专业的反兴奋剂信息采集、分析、比对和报告生成平台。

## 快速开始

### 1. 激活虚拟环境
```bash
conda activate wh
```

### 2. 验证环境
```bash
python verify_env.py
```

### 3. 启动开发服务器
```bash
uvicorn app.main:app --reload
```

### 4. 查看API文档
打开浏览器访问: http://localhost:8981/docs

## 项目结构

- `app/` - 应用代码
  - `models/` - 数据模型
  - `schemas/` - 数据验证
  - `api/` - API端点
  - `scrapers/` - 数据采集
  - `tasks/` - 定时任务
- `tests/` - 测试
- `docs/` - 文档
- `data/` - 数据文件

## 功能

- 禁用物质数据库管理
- 学术论文采集与摘要
- 产品成分比对
- 违规案例记录
- 自动化报告生成

## 文档

- [实现计划](claude.md)
- [项目需求](wh.md)

## 开发

```bash
# 运行测试
pytest

# 查看覆盖率
pytest --cov=app tests/
```

## 许可证

MIT
