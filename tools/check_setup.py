#!/usr/bin/env python3
"""Cek kesiapan laptop sebelum practice session Git & GitHub.

Cara pakai:
    python tools/check_setup.py             # cek lengkap (termasuk koneksi ke GitHub)
    python tools/check_setup.py --offline   # lewati cek koneksi

Hanya memakai pustaka standar Python.
"""
import re
import shutil
import subprocess
import sys

OK, WARN, FAIL = "[OK]  ", "[WARN]", "[FAIL]"
results = []


def report(status, message, hint=None):
    results.append(status)
    print(f"{status} {message}")
    if hint and status != OK:
        print(f"       -> {hint}")


def run(cmd, timeout=15):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.returncode, (r.stdout or "").strip(), (r.stderr or "").strip()
    except (FileNotFoundError, subprocess.TimeoutExpired) as exc:
        return 127, "", str(exc)


def check_git():
    code, out, _ = run(["git", "--version"])
    if code != 0:
        report(FAIL, "Git belum terpasang", "Install dari https://git-scm.com/downloads")
        return False
    match = re.search(r"(\d+)\.(\d+)", out)
    version = (int(match.group(1)), int(match.group(2))) if match else (0, 0)
    if version >= (2, 23):
        report(OK, f"Git terpasang ({out})")
    else:
        report(FAIL, f"Versi Git terlalu lama ({out})", "Perbarui Git ke versi 2.23 atau lebih baru (perlu untuk 'git switch')")
    return True


def check_config(key, label, hint):
    code, out, _ = run(["git", "config", "--global", "--get", key])
    if code == 0 and out:
        report(OK, f"{label}: {out}")
        return out
    report(FAIL, f"{label} belum diatur", hint)
    return None


def check_default_branch():
    code, out, _ = run(["git", "config", "--global", "--get", "init.defaultBranch"])
    if out == "main":
        report(OK, "Branch awal bawaan: main")
    else:
        shown = out or "belum diatur"
        report(WARN, f"Branch awal bawaan: {shown}",
               "Jalankan: git config --global init.defaultBranch main")


def check_python():
    v = sys.version_info
    text = f"{v.major}.{v.minor}.{v.micro}"
    if (v.major, v.minor) >= (3, 8):
        report(OK, f"Python {text}")
    else:
        report(FAIL, f"Python {text} terlalu lama", "Install Python 3.8 atau lebih baru dari https://www.python.org")


def check_gh():
    if shutil.which("gh"):
        code, out, _ = run(["gh", "auth", "status"])
        if code == 0:
            report(OK, "GitHub CLI terpasang dan sudah login")
        else:
            report(WARN, "GitHub CLI terpasang tetapi belum login",
                   "Jalankan: gh auth login (jika kamu memilih metode GitHub CLI)")
    else:
        report(WARN, "GitHub CLI (gh) tidak ditemukan",
               "Tidak wajib. Kamu bisa memakai Personal Access Token atau SSH (lihat docs/01-setup.md)")


def check_network():
    code, _, err = run(["git", "ls-remote", "https://github.com/github/gitignore.git", "HEAD"], timeout=25)
    if code == 0:
        report(OK, "Bisa terhubung ke GitHub")
    else:
        report(WARN, "Tidak bisa terhubung ke GitHub",
               "Cek koneksi internet / proxy. Detail: " + (err.splitlines()[-1] if err else "tidak ada"))


def main():
    offline = "--offline" in sys.argv
    print("Pengecekan setup practice session Git & GitHub\n")
    has_git = check_git()
    if has_git:
        check_config("user.name", "user.name", 'git config --global user.name "Nama Kamu"')
        check_config("user.email", "user.email", 'git config --global user.email "email-github-kamu@example.com"')
        check_default_branch()
    check_python()
    check_gh()
    if has_git and not offline:
        check_network()
    fails, warns = results.count(FAIL), results.count(WARN)
    print(f"\nRingkasan: {fails} gagal, {warns} peringatan.")
    if fails:
        print("Perbaiki yang bertanda [FAIL] sebelum mulai. Lihat docs/01-setup.md atau docs/troubleshooting.md.")
        sys.exit(1)
    print("Siap! Sampai jumpa di sesi practice.")


if __name__ == "__main__":
    main()
