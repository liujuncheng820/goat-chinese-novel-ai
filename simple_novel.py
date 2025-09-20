#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
简化版小说生成 - 只生成一个场景，用于快速测试
"""
import os
import sys
import requests
import json

# 把当前项目加入 Python 路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def generate_simple_scene():
    """生成一个简单的故事场景"""
    
    # API配置
    url = "http://localhost:8000/generate/generate"
    
    # 简化的中文提示
    scene_prompt = """请用中文写一个详细的故事场景，要求：
- 主角：大学生刘俊呈
- 地点：大学图书馆
- 情节：他在准备期末考试时遇到了一个有趣的情况
- 长度：200-300字
- 包含对话和心理描写

请直接开始写故事，不要解释。"""

    data = {
        "inputs": scene_prompt,
        "parameters": {
            "max_new_tokens": 400,  # 适中的长度
            "temperature": 0.8
        }
    }
    
    headers = {'Content-Type': 'application/json'}
    
    print("🚀 开始生成简化版中文故事场景...")
    print("=" * 50)
    
    try:
        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=60)
        
        if response.status_code == 200:
            result = response.json()
            story_text = result.get('generated_text', '')
            
            print("✅ 故事场景生成成功!")
            print("\n📖 生成的故事:")
            print("=" * 50)
            print(story_text)
            print("=" * 50)
            
            # 保存到文件
            output_file = "simple_story_scene.txt"
            with open(output_file, "w", encoding="utf-8") as f:
                f.write("=== 简化版中文故事场景 ===\n\n")
                f.write(f"提示: {scene_prompt}\n\n")
                f.write("=== 生成结果 ===\n\n")
                f.write(story_text)
                f.write(f"\n\n=== 生成时间: {os.popen('date /t & time /t').read().strip()} ===")
            
            print(f"\n✅ 故事已保存到: {os.path.abspath(output_file)}")
            
            # 检查是否包含中文
            chinese_chars = sum(1 for char in story_text if '\u4e00' <= char <= '\u9fff')
            total_chars = len(story_text)
            chinese_ratio = chinese_chars / total_chars if total_chars > 0 else 0
            
            print(f"\n📊 生成统计:")
            print(f"   总字符数: {total_chars}")
            print(f"   中文字符: {chinese_chars}")
            print(f"   中文比例: {chinese_ratio:.1%}")
            
            if chinese_ratio > 0.5:
                print("✅ 中文生成成功!")
            else:
                print("⚠️  中文比例较低，可能需要调整提示词")
                
        else:
            print(f"❌ 生成失败，状态码: {response.status_code}")
            print(f"响应: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ 连接失败！请确保代理服务器正在运行:")
        print("   python run_openai_proxy.py")
    except Exception as e:
        print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    generate_simple_scene()