[app]
title = Подвал 404
package.name = podval404
package.domain = org.podval404
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = portrait
fullscreen = 0

# Android configuration (Buildozer expects these in [app])
android.api = 35
android.minapi = 23
android.archs = arm64-v8a, armeabi-v7a
android.build_tools_version = 35.0.0
android.accept_sdk_license = True

[buildozer]
log_level = 2
warn_on_root = 1
