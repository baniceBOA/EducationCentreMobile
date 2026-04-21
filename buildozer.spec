[app]
title = Education Centre Mobile
package.name = educationcentre
package.domain = org.example

source.dir = .
source.include_exts = py,png,jpg,kv,atlas,md,txt,ini,spec

version = 0.1
requirements = python3,kivy,kivymd,requests,pyjnius

[buildozer]
log_level = 2

[android]
android.api = 34
android.minapi = 24
android.sdk = 34
android.ndk = 26b

android.permissions = INTERNET,ACCESS_NETWORK_STATE

android.add_src = app
android.add_aar = 

[android.packaging]
android.archs = arm64-v8a

# Icon & splash
android.icon.filename = %(source.dir)s/assets/images/icon.png
presplash.filename = %(source.dir)s/assets/images/splash.png

android.gradle_dependencies =
