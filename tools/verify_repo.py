#!/usr/bin/env python3
"""Pengecekan mandiri repo `mini-utils` milikmu.

Jalankan DARI DALAM folder mini-utils (atau berikan path-nya):
    python ../git-practice-session/tools/verify_repo.py
    python tools/verify_repo.py /path/ke/mini-utils

Alat ini hanya membantu kamu memeriksa diri sendiri. Penilaian akhir dilakukan pengajar.
Hanya memakai pustaka standar Python dan perintah git.
"""
import os
import re
import subprocess
import sys

OK, WARN, FAIL = "[OK]  ", "[WARN]", "[FAIL]"
results = []

CONVENTIONAL = re.compile(
    r"^(build|chore|feat|fix|docs|refactor|perf|style|test)(\([a-z0-9_\-./]+\))?!?: \S.*"
)
BRANCH = re.compile(r"^(origin/)?(feat|fix|docs|refactor|test|chore)/[a-z0-9._-]+$")
FEATURE_FILES = ["temperature.py", "distance.py", "number.py", "text.py"]
FORBIDDEN = re.compile(r"(^|/)(\.env(\..*)?|__pycache__|\.venv|venv)(/|$)|\.pyc$")


def report(status, message, hint=None):
    results.append(status)
    print(f"{status} {message}")
    if hint and status != OK:
        print(f"       -> {hint}")


def git(*args):
    r = subprocess.run(["git", *args], capture_output=True, text=True)
    return r.returncode, r.stdout.strip(), r.stderr.strip()


def lines(text):
    return [l for l in text.splitlines() if l.strip()]


def has_ref(ref):
    return git("rev-parse", "--verify", "--quiet", ref)[0] == 0


def check_repo_basics():
    code, _, _ = git("rev-parse", "--is-inside-work-tree")
    if code != 0:
        print(f"{FAIL} Folder ini bukan repository Git. Jalankan dari dalam folder mini-utils.")
        sys.exit(1)
    report(OK, "Folder adalah repository Git")

    if has_ref("main"):
        report(OK, "Branch main ada")
    else:
        report(FAIL, "Branch main tidak ditemukan", "Pastikan branch utama bernama main (git branch -M main)")

    for key in ("user.name", "user.email"):
        _, out, _ = git("config", "--get", key)
        if out:
            report(OK, f"{key} sudah diatur")
        else:
            report(FAIL, f"{key} belum diatur", "Lihat docs/01-setup.md")

    _, url, _ = git("remote", "get-url", "origin")
    if url:
        report(OK, f"Remote origin: {url}")
    else:
        report(FAIL, "Remote origin belum diatur", "git remote add origin <url-repo-github-kamu>")


def check_files():
    _, tracked, _ = git("ls-files")
    files = lines(tracked)
    for name in ("README.md", ".gitignore"):
        if name in files:
            report(OK, f"{name} ada di repo")
        else:
            report(FAIL, f"{name} belum di-commit", "Salin dari folder starter/ dan commit")
    if any(f.startswith(".github/") for f in files):
        report(OK, "Template .github (Issue/PR) ada di repo")
    else:
        report(WARN, "Folder .github belum ada di repo", "Salin starter/.github agar template Issue dan PR aktif")

    bad = [f for f in files if FORBIDDEN.search(f)]
    if bad:
        report(FAIL, "File yang seharusnya di-ignore ikut ter-commit: " + ", ".join(bad[:5]),
               "git rm --cached <file>, pastikan ada di .gitignore, lalu commit. Jika berisi rahasia, ganti rahasianya")
    else:
        report(OK, "Tidak ada .env / __pycache__ / .venv yang ter-commit")

    present = [f for f in FEATURE_FILES if f in files]
    if len(present) >= 2:
        report(OK, "File fitur ditemukan: " + ", ".join(present))
    else:
        report(WARN, "File fitur belum lengkap (ditemukan: " + (", ".join(present) or "tidak ada") + ")",
               "Pastikan PR fitur sudah di-merge dan kamu sudah menjalankan git pull di main")


def check_commits():
    _, out, _ = git("log", "--all", "--no-merges", "--format=%s")
    subjects = lines(out)
    if len(subjects) < 4:
        report(WARN, f"Baru {len(subjects)} commit non-merge ditemukan", "Targetnya: 2 commit awal + commit fitur dan test")
    bad = [s for s in subjects if not CONVENTIONAL.match(s)]
    if subjects and not bad:
        report(OK, f"Semua {len(subjects)} commit mengikuti Conventional Commits")
    elif bad:
        report(FAIL, f"{len(bad)} commit tidak sesuai Conventional Commits, contoh: \"{bad[0]}\"",
               "Lihat docs/conventional-commits.md. Commit lama boleh dibiarkan, perbaiki untuk commit berikutnya")


def check_branches():
    _, out, _ = git("for-each-ref", "--format=%(refname:short)", "refs/heads", "refs/remotes")
    names = {n.replace("origin/", "", 1) for n in lines(out) if BRANCH.match(n)}
    if len(names) >= 2:
        report(OK, "Branch fitur: " + ", ".join(sorted(names)))
    else:
        report(WARN, f"Baru {len(names)} branch bernama benar (feat/..., fix/..., docs/...)",
               "Targetnya minimal 2 (fitur dan README). Nama branch lokal tetap dihitung")
    bad = [n for n in lines(out) if n not in ("main", "origin/main", "origin/HEAD", "origin")
           and not BRANCH.match(n)]
    if bad:
        report(WARN, "Ada branch dengan nama di luar konvensi: " + ", ".join(bad[:5]),
               "Gunakan feat/..., fix/..., docs/... (huruf kecil dan tanda hubung)")


def check_main_history():
    if not has_ref("main"):
        return
    _, out, _ = git("log", "main", "--first-parent", "--no-merges", "--format=%s")
    direct = lines(out)
    if len(direct) <= 2:
        report(OK, "Tidak ada commit langsung ke main selain commit awal")
    else:
        report(WARN, f"Ada {len(direct)} commit non-merge langsung di jalur main (wajarnya 2 commit awal saja)",
               "Setelah fase 2 semua perubahan harus lewat branch dan PR")
    _, out, _ = git("log", "main", "--first-parent", "--merges", "--format=%s")
    merges = lines(out)
    if len(merges) >= 2:
        report(OK, f"{len(merges)} merge ke main ditemukan (PR ter-merge)")
    else:
        report(WARN, f"Baru {len(merges)} merge ke main",
               "Targetnya minimal 2 PR ter-merge. Sudah git pull di main setelah merge?")


def check_conflict_phase():
    code, out, _ = git("grep", "-nIE", "^(<<<<<<< |>>>>>>> )")
    if code == 0 and out:
        first = out.splitlines()[0]
        report(FAIL, f"Penanda conflict masih ada: {first}", "Hapus penanda <<<<<<<, =======, >>>>>>> lalu commit")
    else:
        report(OK, "Tidak ada penanda conflict yang tersisa")

    if not os.path.exists("README.md"):
        return
    with open("README.md", encoding="utf-8") as fh:
        text = fh.read()
    match = re.search(r"^## Fitur\s*\n(.*?)(?=^## |\Z)", text, re.S | re.M)
    items = []
    if match:
        items = [l for l in lines(match.group(1)) if l.lstrip().startswith("-") and "(belum ada)" not in l]
    if len(items) >= 2:
        report(OK, "README bagian Fitur berisi kedua fitur")
    else:
        report(WARN, f"README bagian Fitur baru berisi {len(items)} fitur",
               "Hasil akhir conflict harus mempertahankan KEDUA fitur (Dev A dan Dev B). Sudah git pull di main?")


def main():
    target = sys.argv[1] if len(sys.argv) > 1 else "."
    try:
        os.chdir(target)
    except OSError:
        print(f"{FAIL} Folder tidak ditemukan: {target}")
        sys.exit(1)
    print(f"Pengecekan repo di: {os.getcwd()}\n")
    check_repo_basics()
    check_files()
    check_commits()
    check_branches()
    check_main_history()
    check_conflict_phase()
    fails, warns = results.count(FAIL), results.count(WARN)
    print(f"\nRingkasan: {results.count(OK)} OK, {warns} peringatan, {fails} gagal.")
    print("Catatan: [WARN] biasanya berarti ada fase yang belum selesai atau saran perbaikan.")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
