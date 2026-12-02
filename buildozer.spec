[app]

title = Medieval RPG
package.name = medievalrpg
package.domain = org.ideamation
p4a.branch = develop

# main.py must be in this folder
source.dir = .
source.include_exts = py,png,jpg,jpeg,ogg,wav,mp3,ttf,otf,json,txt

version = 1.0

# Python 3.11 (python-for-android's default is now 3.14, too new for its pygame recipe)
requirements = python3==3.11.5,hostpython3==3.11.5,pygame==2.6.1

orientation = landscape
fullscreen = 1

android.archs = arm64-v8a
android.api = 35
android.minapi = 26
android.accept_sdk_license = True

p4a.bootstrap = sdl2

[buildozer]

log_level = 2
