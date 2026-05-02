"""
P4A hook: add android:usesCleartextTraffic="true" to the app manifest.
Required for HTTP/cleartext on Android 9+. Do not use
android.extra_manifest_application_arguments in buildozer.spec (buildozer
mangles it and breaks the Gradle build).
"""
import os
import re
import sys


def _find_manifest_dirs():
    """Yield candidate directories that may contain AndroidManifest template or file."""
    # 1) Storage dir from environment (p4a/buildozer may set this)
    for key in ("P4A_STORAGE_DIR", "STORAGE_DIR", "BUILD_DIR"):
        path = os.environ.get(key)
        if path and os.path.isdir(path):
            yield path
    # 2) From cwd: .buildozer/android/platform/build-*
    cwd = os.getcwd()
    platform_dir = os.path.join(cwd, ".buildozer", "android", "platform")
    if os.path.isdir(platform_dir):
        for name in os.listdir(platform_dir):
            if name.startswith("build-"):
                yield os.path.join(platform_dir, name)
    # 3) From script location (hook lives in project root)
    script_dir = os.path.dirname(os.path.abspath(__file__))
    platform_dir = os.path.join(script_dir, ".buildozer", "android", "platform")
    if os.path.isdir(platform_dir):
        for name in os.listdir(platform_dir):
            if name.startswith("build-"):
                yield os.path.join(platform_dir, name)


def _find_manifest_files():
    """Yield paths to AndroidManifest.tmpl.xml or AndroidManifest.xml under build/dist."""
    seen = set()
    for build_dir in _find_manifest_dirs():
        dists = os.path.join(build_dir, "dists")
        if not os.path.isdir(dists):
            continue
        for dist_name in os.listdir(dists):
            for rel in (
                os.path.join("templates", "AndroidManifest.tmpl.xml"),
                "AndroidManifest.tmpl.xml",
                "AndroidManifest.xml",
            ):
                path = os.path.join(dists, dist_name, rel)
                if path not in seen and os.path.isfile(path):
                    seen.add(path)
                    yield path


def _patch_manifest(path):
    """Add android:usesCleartextTraffic=\"true\" to the <application> tag if missing."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
    except Exception as e:
        print(f"[hook_cleartext] Warning: could not read {path}: {e}", file=sys.stderr)
        return False
    if "usesCleartextTraffic" in content:
        return True
    new_content = re.sub(
        r"(\s*<application)\s+",
        r'\1 android:usesCleartextTraffic="true" ',
        content,
        count=1,
    )
    if new_content == content:
        print(f"[hook_cleartext] Warning: could not find <application> in {path}", file=sys.stderr)
        return False
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_content)
        print(f"[hook_cleartext] Patched {path}", file=sys.stderr)
        return True
    except Exception as e:
        print(f"[hook_cleartext] Warning: could not write {path}: {e}", file=sys.stderr)
        return False


def _find_bootstrap_manifest():
    """Find AndroidManifest template in p4a bootstrap (when dist not created yet)."""
    # p4a package: pythonforandroid/bootstraps/sdl2/... or in buildozer cache
    for p in sys.path:
        if not p or p == "":
            continue
        p = os.path.abspath(p)
        if "pythonforandroid" not in p and "python-for-android" not in p:
            continue
        for sub in ("bootstraps/sdl2", "bootstraps/sdl2/jni", "bootstrap/builds/sdl2"):
            cand = os.path.join(p, *sub.split("/"))
            if os.path.isdir(cand):
                for f in ("AndroidManifest.tmpl.xml", "AndroidManifest.xml"):
                    path = os.path.join(cand, f)
                    if os.path.isfile(path):
                        yield path
    for build_dir in _find_manifest_dirs():
        parent = os.path.dirname(build_dir)
        for name in ("python-for-android", "pythonforandroid"):
            base = os.path.join(parent, name)
            if os.path.isdir(base):
                for root, _dirs, files in os.walk(base):
                    for f in files:
                        if f == "AndroidManifest.tmpl.xml":
                            yield os.path.join(root, f)
                    break


def main():
    patched = False
    for path in _find_manifest_files():
        if _patch_manifest(path):
            patched = True
    if not patched:
        for path in _find_bootstrap_manifest():
            if _patch_manifest(path):
                patched = True
                break
    if not patched:
        print("[hook_cleartext] No manifest file found to patch.", file=sys.stderr)


if __name__ == "__main__":
    main()
