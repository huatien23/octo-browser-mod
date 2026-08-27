#!/bin/bash
set -e

echo "=== BẮT ĐẦU QUÁ TRÌNH BUILD VÀ KÝ APK OCTO BROWSER MOD ==="

WORK_DIR="/sdcard/Download/octo-browser-mod"
cd "$WORK_DIR"

echo "[1/4] Chạy script vá Manifest và Cấu hình mạng..."
python3 patch_manifest.py

echo "[2/4] Chạy script vá Engine và Server Mock..."
python3 patch_engine.py

echo "[3/4] Rebuild APK bằng Apktool..."
if [ -d "apktool_out" ]; then
    apktool b apktool_out -o octo_browser_mod_unsigned.apk
fi

echo "[4/4] Ký APK bằng Keystore gỡ lỗi..."
if [ -f "octo_browser_mod_unsigned.apk" ]; then
    if [ ! -f "debug.keystore" ]; then
        keytool -genkey -v -keystore debug.keystore -storepass android -alias androiddebugkey -keypass android -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Android Debug,O=Android,C=US"
    fi
    apksigner sign --ks debug.keystore --ks-pass pass:android --ks-key-alias androiddebugkey --key-pass pass:android --out octo_browser_mod_signed.apk octo_browser_mod_unsigned.apk 2>/dev/null || jarsigner -verbose -sigalg SHA256withRSA -digestalg SHA-256 -keystore debug.keystore -storepass android octo_browser_mod_unsigned.apk androiddebugkey
    echo "[+] Đã xuất file APK mod hoàn chỉnh: /sdcard/Download/octo-browser-mod/octo_browser_mod_signed.apk"
fi

echo "=== HOÀN TẤT ==="
