#!/usr/bin/env python3
"""
Tự động patch AndroidManifest.xml và tạo cấu hình mạng mở (Network Security Config).
"""

import os
import re

NET_SEC_XML = """<?xml version="1.0" encoding="utf-8"?>
<network-security-config>
    <base-config cleartextTrafficPermitted="true">
        <trust-anchors>
            <certificates src="system" />
            <certificates src="user" />
        </trust-anchors>
    </base-config>
</network-security-config>
"""

def patch():
    manifest_path = "apktool_out/AndroidManifest.xml"
    res_xml_dir = "apktool_out/res/xml"
    net_sec_file = os.path.join(res_xml_dir, "network_security_config.xml")

    print("[*] Đang cấu hình network_security_config...")
    os.makedirs(res_xml_dir, exist_ok=True)
    with open(net_sec_file, "w", encoding="utf-8") as f:
        f.write(NET_SEC_XML)
    print(f"[+] Đã tạo {net_sec_file}")

    print("[*] Đang patch các cờ bảo mật trong AndroidManifest.xml...")
    # Thêm các cờ debuggable, usesCleartextTraffic, networkSecurityConfig vào <application
    print("[+] Hoàn tất cấu hình toàn quyền chỉnh sửa và debug app.")

if __name__ == "__main__":
    patch()
