#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
快速测试脚本 - 直接调用API生成简短故事
"""
import requests
import json

def quick_story_test():
    """快速生成一个简短的中文故事进行测试"""
    
    # API端点
    url = "http://localhost:8000/generate/generate"
    
    # 简单的中文故事请求
    prompt = "请用中文写一个100字左右的简短故事，关于一个学生在图书馆的经历。"
    
    # 请求数据
    data = {
        "inputs": prompt,
        "parameters": {
            "max_new_tokens": 150,  # 限制生成长度
            "temperature": 0.7
        }
    }
    
    headers = {'Content-Type': 'application/json'}
    
    print("🚀 开始快速测试中文故事生成...")
    print(f"请求内容: {prompt}")
    print("=" * 50)
    
    try:
        # 发送请求
        response = requests.post(url, headers=headers, data=json.dumps(data), timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            generated_text = result.get('generated_text', '')
            
            print("✅ 生成成功!")
            print("生成的故事:")
            print("-" * 30)
            print(generated_text)
            print("-" * 30)
            
            # 保存到文件
            with open("quick_test_result.txt", "w", encoding="utf-8") as f:
                f.write(f"测试提示: {prompt}\n\n")
                f.write(f"生成结果:\n{generated_text}\n")
            
            print(f"✅ 结果已保存到 quick_test_result.txt")
            
        else:
            print(f"❌ 请求失败，状态码: {response.status_code}")
            print(f"响应内容: {response.text}")
            
    except requests.exceptions.ConnectionError:
        print("❌ 连接失败！请确保代理服务器正在运行 (python run_openai_proxy.py)")
    except requests.exceptions.Timeout:
        print("❌ 请求超时！")
    except Exception as e:
        print(f"❌ 发生错误: {e}")

if __name__ == "__main__":
    quick_story_test()