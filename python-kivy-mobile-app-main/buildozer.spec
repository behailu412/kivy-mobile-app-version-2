; buildozer.spec for BY Downloader (Kivy YouTube Downloader)
; Generated for stable Android builds with pytubefix, requests, Pillow, and Kivy.

[app]

# (str) Title of your application
title = BY Downloader

# (str) Package name
package.name = bydownloader

# (str) Package domain (reverse DNS style)
package.domain = org.by

# (str) Source code where the main.py lives
source.dir = .

# (str) Application versioning (methods: major.minor.patch, raw, etc.)
version = 1.0.0

# (str) Application entry point (your main script)
entrypoint = main.py

# (list) Supported orientations (portrait, landscape, all, sensorLandscape)
orientation = portrait

# (bool) Indicate if the application should be fullscreen or not
fullscreen = 0

# (list) Include these file extensions from the source dir
# ttf = font files (AbyssinicaSIL-Regular.ttf must be in project root or fonts/)
source.include_exts = py,png,jpg,jpeg,txt,json,kv,ttf,pem

# (str) Application icon
icon.filename = logo.png

# (str) Presplash screen (loading screen)
presplash.filename = presplash.png

# (str) Presplash color (optional, fallback if image missing)
presplash_color =rgb(36, 0, 194)

# (str) Application description (optional)
description = Kivy-based YouTube video and playlist downloader with Amharic/Unicode support.

# (str) Python version to use
python.version = 3

# (list) Application requirements
# NOTE: python3 and kivy are required. Additional libs from main.py:
# - requests (HTTP)
# - pytubefix (YouTube / Playlist) - may need cryptography, mutagen, websockets, aiohttp, multidict, propcache, aiosignal
# - pillow (PIL.Image)
# - plyer (used for iOS documents path, harmless on Android)
# - android (for android.permissions / android.storage modules)
requirements = python3,kivy,requests,pytubefix>=8.12.0,pillow,plyer,android,openssl,certifi,urllib3,idna,charset-normalizer,cryptography,mutagen,websockets,aiohttp,attrs,multidict,yarl,async_timeout,propcache,aiosignal

# (str) Custom source folders for requirements (usually not needed)
# requirements.source =

# (list) Garden requirements (if you use Kivy Garden widgets)
garden_requirements =

# (str) Kivy version to force (empty = latest supported by python-for-android)
kivy_version =

# (list) Permissions your application needs
# INTERNET + storage for downloads; ACCESS_NETWORK_STATE for connectivity
android.permissions = INTERNET,ACCESS_NETWORK_STATE,ACCESS_WIFI_STATE,WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# (bool) Use AndroidX support libraries
android.enable_androidx = True

# (bool) Hide the status bar (kept visible for stability with 480x800 window config)
android.hide_statusbar = False

# (str) Android API level to build against
# 31 is widely supported and stable with recent Kivy/Buildozer stacks.
android.api = 31

# (int) Minimum API your APK will support
android.minapi = 21

# (str) Target SDK version (leave empty to match android.api)
android.sdk = 31

# (str) NDK API (match or be slightly lower than android.minapi)
android.ndk_api = 21

# (list) Android architectures to build for
# ZTE Blade V40 Pro uses ARM64, but include ARMv7 for compatibility
android.archs = arm64-v8a,armeabi-v7a

# (bool) Accept Android SDK license automatically
android.accept_sdk_license = True

# (str) The app theme, leave empty for default
android.theme =

# (str) List of Java .jar files to add (none needed)
android.add_jars =

# (str) List of folders with Java classes to add (none needed)
android.add_src =

# Cleartext (HTTP) traffic: do NOT use android.extra_manifest_application_arguments here.
# Buildozer mangles the value and breaks the manifest. Use p4a.hook instead.

# (str) P4A hook to add usesCleartextTraffic to manifest (run before APK build)
p4a.hook = hook_cleartext.py

# (list) Whitelist of external storage paths (optional)
android.whitelist =

# (str) Log level (1 = critical only, 2 = error, 3 = warning, 4 = info, 5 = debug)
log_level = 2

# (list) Kivy logcat filters - more permissive for debugging crashes
# Show Python errors, warnings, and Android logs
android.logcat_filters = python:D python:W *:E

# (bool) Copy .apk to bin/ after build
copy_apk = 1


[buildozer]

# (str) Application name (for Buildozer itself)
log_level = 2

# (str) Buildozer output directory
build_dir = .buildozer

# (str) (Windows-specific) Command to run pip
pip_command = pip

# (bool) Avoid re-downloading Android SDK/NDK if already cached
warn_on_root = 1

# (bool) Enable global cache for downloads
use_cache = True

# (bool) Build in debug mode by default (set to 0 for release-only workflow)
debug = 1

# (str) Default command to run when calling `buildozer android`
default_command = android debug

