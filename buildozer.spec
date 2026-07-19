[app]

title = 激活码生成器

package.name = activationtool

package.domain = com.kucool

source.dir = .

source.include_exts = py,png,jpg,kv,atlas

version = 1.0

requirements = python3,kivy

orientation = portrait

fullscreen = 0

android.permissions =

android.api = 33

android.minapi = 21

android.sdk = 33

android.ndk = 25b

android.ndk_api = 21

android.private_storage = True

android.accept_sdk_license = True

android.archs = arm64-v8a, armeabi-v7a

android.allow_backup = True

android.debug_artifact = apk

p4a.bootstrap = sdl2

[buildozer]

log_level = 2

warn_on_root = 1
