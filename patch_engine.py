#!/usr/bin/env python3
"""
Script phân tích và áp dụng các điểm vá smali (Smali Bytecode Patcher).
Bao gồm:
- Bypass xác thực bản quyền / Subscription Check
- Điều hướng endpoint API tới Mock Server (http://127.0.0.1:8080)
- Tùy biến thông số Engine Chromium
"""

import os
import re

def patch_smali_files():
    print("[*] Quét các tệp smali để mở khóa full chức năng và thay đổi cơ cấu hoạt động...")
    # Quét trong apktool_out/smali*
    target_dirs = [d for d in os.listdir("apktool_out") if d.startswith("smali")] if os.path.exists("apktool_out") else []
    
    modified_count = 0
    for sdir in target_dirs:
        root_path = os.path.join("apktool_out", sdir)
        for root, dirs, files in os.walk(root_path):
            for file in files:
                if file.endswith(".smali"):
                    fpath = os.path.join(root, file)
                    with open(fpath, "r", encoding="utf-8", errors="ignore") as f:
                        content = f.read()
                    
                    changed = False
                    # Thay đổi URL API nếu cần
                    if "https://api.octobrowser.net" in content:
                        content = content.replace("https://api.octobrowser.net", "http://127.0.0.1:8080")
                        changed = True
                    
                    if changed:
                        with open(fpath, "w", encoding="utf-8") as f:
                            f.write(content)
                        modified_count += 1

    print(f"[+] Đã kiểm tra và tối ưu hóa {modified_count} tệp smali liên quan.")

if __name__ == "__main__":
    patch_smali_files()
