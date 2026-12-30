[app]
title = شد داخلي الاطياف
package.name = shaddaltayaf
package.domain = org.altayaf
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,json
version = 1.0
requirements = python3,kivy,telethon,requests,certifi,openssl
orientation = portrait
fullscreen = 0
icon.filename = %(source.dir)s/icon.png
presplash.color = #0D0D0D
android.permissions = INTERNET,ACCESS_NETWORK_STATE
android.api = 33
android.minapi = 21
android.ndk = 25b
android.build_tools_version = 33.0.2
android.accept_sdk_license = True
android.archs = arm64-v8a, armeabi-v7a

[buildozer]
log_level = 2
warn_on_root = 1
