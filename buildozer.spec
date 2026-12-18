
[app]

title = JARVIS
package.name = jarvis
package.domain = org.aurelian
source.dir = .
source.include_exts = py,kv,png,jpg,json,wav
version = 1.0.0

requirements = python3,kivy,pyjnius,requests

orientation = portrait
fullscreen = 0

android.permissions = INTERNET,RECORD_AUDIO,WAKE_LOCK,FOREGROUND_SERVICE,POST_NOTIFICATIONS,MODIFY_AUDIO_SETTINGS

android.api = 35
android.minapi = 23
android.archs = arm64-v8a

android.accept_sdk_license = True

[buildozer]

log_level = 2
warn_on_root = 1
