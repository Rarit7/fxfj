"""
数据库初始化脚本
用于创建所有必要的表
"""
import sys
import os

# 添加项目根目录到 Python 路径
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.database import engine, Base
from app.models import Paper, Substance, PaperSubstanceAssociation, Product, ViolationCase


def init_db():
    """初始化数据库，创建所有表"""
    print("开始初始化数据库...")
    print(f"数据库引擎: {engine}")

    try:
        # 创建所有表
        Base.metadata.create_all(bind=engine)
        print("✅ 数据库初始化成功！")
        print("\n已创建的表：")
        print("  - papers (论文表)")
        print("  - substances (物质表)")
        print("  - paper_substance_associations (论文与物质关联表)")
        print("  - products (产品表)")
        print("  - violation_cases (违规案例表)")

        # 显示表结构信息
        print("\n表字段详情：")
        print("\n【papers 表】")
        print("  - id: 主键")
        print("  - title_en: 论文原始标题（英文）")
        print("  - title_zh: 论文中文标题")
        print("  - authors: 作者列表（JSON）")
        print("  - journal: 发表期刊")
        print("  - doi: DOI")
        print("  - publish_date: 发表日期")
        print("  - abstract_en: 原始摘要（英文）")
        print("  - abstract_zh: 中文摘要")
        print("  - summary: 论文总结")
        print("  - citation_info: 引用信息（JSON）")
        print("  - relevance_score: 相关性评分（0-100）")
        print("  - url: 论文访问链接")
        print("  - created_at: 创建时间")
        print("  - updated_at: 更新时间")

        print("\n【paper_substance_associations 表】")
        print("  - id: 主键")
        print("  - paper_id: 论文ID（外键）")
        print("  - substance_id: 物质ID（外键）")
        print("  - relevance_score: 相关性评分（0-1）")
        print("  - relevance_reason: 相关性原因说明")
        print("  - mention_count: 提及次数")
        print("  - mention_context: 提及上下文（JSON数组）")
        print("  - association_type: 关联类型（direct/indirect/potential）")
        print("  - source: 数据来源")
        print("  - notes: 额外备注")
        print("  - created_at: 创建时间")
        print("  - updated_at: 更新时间")

        return True

    except Exception as e:
        print(f"❌ 数据库初始化失败: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = init_db()
    sys.exit(0 if success else 1)
