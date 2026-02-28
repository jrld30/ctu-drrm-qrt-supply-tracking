[app]
# (str) Title of your application
title = YourAppName

# (str) Package name
package.name = org.ctu.drrm.qrt.suppltracking

# (str) Version of your application
version = 0.1

# (list) Permissions
android.permissions = INTERNET, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE

# (str) Source files
source.include_exts = py,png,jpg,kv,atlas

# (list) Application requirements
requirements = kivy,pillow


[buildozer]
# (int) Android API version to use
android.api = 30

# (int) Minimum API required
android.minapi = 21

# (int) Android SDK version to use
android.sdk = 29

# (str) Android NDK version to use
android.ndk = 21b

# (str) Kotlin version
android.kotlin = 1.4.32
