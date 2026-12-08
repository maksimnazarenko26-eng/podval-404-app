[app]
title = Подвал 404
package.name = podval404
package.domain = org.podval404
source.dir = .
source.include_exts = py,png,jpg,kv,atlas
version = 0.1
requirements = python3,kivy
orientation = landscape
fullscreen = 0

android.api = 35
android.minapi = 24
android.archs = arm64-v8a, armeabi-v7a
android.accept_sdk_license = True
android.skip_update = True

# Use python-for-android develop to avoid the known pip capture_logging bug in master
p4a.branch = develop

[buildozer]
log_level = 2
warn_on_root = 1
