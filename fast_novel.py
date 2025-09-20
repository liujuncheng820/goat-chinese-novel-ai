#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
快速小说生成 - 优化参数，减少生成时间
"""
import os
import sys

# 把当前项目加入 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# 动态注入配置
import goat_storytelling_agent.config as config
config.ENDPOINT = "http://localhost:8000/generate/generate"

from goat_storytelling_agent.storytelling_agent import StoryAgent

def generate_fast_novel():
    """生成快速版本的中文小说"""
    
    print("🚀 开始快速生成中文小说...")
    print("=" * 50)
    
    # 创建优化参数的StoryAgent
    writer = StoryAgent(
        backend_uri="http://localhost:8000/generate/generate",
        backend="hf",
        max_tokens=800,  # 大幅减少token数量
        request_timeout=60,  # 减少超时时间
        n_crop_previous=200,  # 减少上下文长度
        extra_options={
            "temperature": 0.7,
            "max_new_tokens": 300  # 每次生成更少内容
        },
        scene_extra_options={
            "temperature": 0.8,
            "max_new_tokens": 200  # 场景生成更简短
        }
    )
    
    # 简化的中文主题
    topic = "大学生刘俊呈在图书馆遇到女同学肖焕婷的简短故事"
    
    print(f"📖 主题: {topic}")
    print("⏱️  开始生成（预计1-2分钟）...")
    
    try:
        # 生成故事
        novel_scenes = writer.generate_story(topic)
        
        print(f"\n✅ 生成完成！共 {len(novel_scenes)} 个场景")
        
        # 保存到文件
        output_file = "fast_generated_novel.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("=== 快速生成的中文小说 ===\n\n")
            f.write(f"主题: {topic}\n\n")
            f.write("=" * 50 + "\n\n")
            
            for i, scene in enumerate(novel_scenes, 1):
                f.write(f"第 {i} 场景:\n")
                f.write("-" * 30 + "\n")
                f.write(scene)
                f.write("\n\n" + "=" * 50 + "\n\n")
        
        print(f"📁 小说已保存到: {os.path.abspath(output_file)}")
        
        # 显示预览
        print("\n📖 小说预览:")
        print("=" * 50)
        if novel_scenes:
            preview = novel_scenes[0][:200] + "..." if len(novel_scenes[0]) > 200 else novel_scenes[0]
            print(preview)
        print("=" * 50)
        
        # 统计信息
        total_chars = sum(len(scene) for scene in novel_scenes)
        chinese_chars = sum(1 for scene in novel_scenes for char in scene if '\u4e00' <= char <= '\u9fff')
        chinese_ratio = chinese_chars / total_chars if total_chars > 0 else 0
        
        print(f"\n📊 生成统计:")
        print(f"   场景数量: {len(novel_scenes)}")
        print(f"   总字符数: {total_chars}")
        print(f"   中文字符: {chinese_chars}")
        print(f"   中文比例: {chinese_ratio:.1%}")
        
        if chinese_ratio > 0.5:
            print("✅ 中文小说生成成功!")
        else:
            print("⚠️  中文比例较低，建议检查提示词设置")
            
    except Exception as e:
        print(f"❌ 生成失败: {e}")
        print("\n💡 请确保:")
        print("   1. 代理服务器正在运行: python run_openai_proxy.py")
        print("   2. API密钥配置正确")
        print("   3. 网络连接正常")

if __name__ == "__main__":
    generate_fast_novel()