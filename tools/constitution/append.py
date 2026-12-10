"""Add the Presidential Declaration on the Transfer of Power of 7 April 2022 beside the Constitution.

    python -X utf8 tools/constitution/append.py <download dir> [--commit]

The declaration (إعلان نقل السلطة) set up the Presidential Leadership Council and, by its Article 9, sets aside
whatever in the Constitution and the laws conflicts with it. Its official text, as the Saba news agency issued it,
is published by the Ministry of Foreign Affairs (POST below). The script fetches that post through the site's
WordPress API into <download dir>/mofa-17058.json (unless already there), prints the sha256 of the post's HTML,
and splits the text into إعلان-نقل-السلطة/: ديباجة.md (the preamble), مادة-001.md ... مادة-009.md (one per
article, `# ` plus the source's heading line, then the source's lines) and خاتمة.md (the signature), with a
README.md naming the act, source and digest. The news agency's dateline lines before the preamble are left out.

--commit makes one commit on top of HEAD with git plumbing (temporary index; the work tree is not used): author the
declaration, committer Lexifina, author date noon in Aden on 2022-04-07, committer date now and never before HEAD's;
a second commit adds this tool. It does not push.
"""
import hashlib
import html
import json
import os
import re
import subprocess
import sys
import time
import urllib.request

POST = "https://www.mofa-ye.org/Pages/17058/"
API = "https://www.mofa-ye.org/Pages/wp-json/wp/v2/posts/17058"
FOLDER = "إعلان-نقل-السلطة"
IN_FORCE = "2022-04-07"
TITLE = "إعلان نقل السلطة وتشكيل مجلس القيادة الرئاسي"


def git(*args, inp=None, env=None):
    r = subprocess.run(["git", "-c", "core.quotepath=off", *args], input=inp, capture_output=True, env=env,
                       check=True)
    return r.stdout.decode("utf-8").strip()


def lines_of(rendered):
    s = html.unescape(re.sub(r"<br\s*/?>|</p>", "\n", rendered))
    s = re.sub(r"<[^>]+>", "", s)
    s = re.sub(r"[ \t\xa0]+", " ", s)
    return [l.strip() for l in s.split("\n") if l.strip()]


def split(lines, sha, retrieved):
    start = lines.index("رئيس الجمهورية:")
    end = len(lines) - 2
    assert lines[end:] == ["عبدربه منصور هادي", "رئيس الجمهورية"], lines[end:]
    body = lines[start:end]
    heads = [i for i, l in enumerate(body) if re.match(r"مادة \d+:", l)]
    files = {"ديباجة.md": "\n".join(body[:heads[0]]) + "\n"}
    for n, i in enumerate(heads):
        chunk = body[i:heads[n + 1] if n + 1 < len(heads) else len(body)]
        number = int(re.match(r"مادة (\d+):", chunk[0]).group(1))
        assert number == n + 1, chunk[0]
        files["مادة-%03d.md" % number] = "# " + chunk[0] + "\n" + "\n".join(chunk[1:]) + "\n"
    files["خاتمة.md"] = "\n".join(lines[end:]) + "\n"
    files["README.md"] = (
        "# %s\n\n"
        "الإعلان الرئاسي بنقل السلطة وتشكيل مجلس القيادة الرئاسي، الصادر عن رئيس الجمهورية في 7 أبريل 2022 "
        "(Presidential Declaration on the Transfer of Power and the formation of the Presidential Leadership "
        "Council, 7 April 2022). Its Article 9 sets aside the provisions of the Constitution and the laws that "
        "conflict with it; the Constitution itself is in [../دستور](../دستور).\n\n"
        "- Version: the declaration as issued, in force from %s; no amendment found.\n"
        "- Source: official text as issued by the Saba news agency, published by the Ministry of Foreign Affairs, "
        "<%s> (retrieved %s; sha256 of the post's HTML `%s`).\n"
        "- Files: `ديباجة.md` (preamble), `مادة-001.md` to `مادة-%03d.md` (Articles 1-%d), `خاتمة.md` (signature).\n"
        "- `tools/constitution/append.py` recreates these files and the commit.\n"
        % (TITLE, IN_FORCE, POST, retrieved, sha, len(heads), len(heads))
    )
    return files, len(heads)


def main():
    path = os.path.join(sys.argv[1], "mofa-17058.json")
    if not os.path.exists(path):
        req = urllib.request.Request(API, headers={"User-Agent": "Mozilla/5.0"})
        open(path, "wb").write(urllib.request.urlopen(req, timeout=60).read())
    post = json.load(open(path, encoding="utf-8"))
    rendered = post["content"]["rendered"]
    sha = hashlib.sha256(rendered.encode("utf-8")).hexdigest()
    retrieved = time.strftime("%Y-%m-%d", time.gmtime(os.path.getmtime(path)))
    files, count = split(lines_of(rendered), sha, retrieved)
    print("sha256", sha, "articles", count, "files", len(files))
    if "--commit" not in sys.argv:
        return
    head = git("rev-parse", "HEAD")
    floor = int(git("log", "-1", "--format=%ct", head))
    index = os.path.join(git("rev-parse", "--git-dir"), "constitution.index")
    env = dict(os.environ, GIT_INDEX_FILE=index)

    def commit(paths, msg, author, email, adate, n):
        git("read-tree", head, env=env)
        for p, data in paths.items():
            blob = git("hash-object", "-w", "--stdin", inp=data)
            git("update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, p), env=env)
        stamp = max(int(time.time()), floor) + n
        cenv = dict(os.environ, GIT_AUTHOR_NAME=author, GIT_AUTHOR_EMAIL=email,
                    GIT_AUTHOR_DATE=adate or "%d +0000" % stamp, GIT_COMMITTER_NAME="Lexifina",
                    GIT_COMMITTER_EMAIL="yemen-law@lexifina.com", GIT_COMMITTER_DATE="%d +0000" % stamp)
        return git("commit-tree", git("write-tree", env=env), "-p", head, "-m", msg, env=cenv)

    msg = (
        "%s (7 أبريل 2022)\n\n"
        "The Presidential Declaration on the Transfer of Power of 7 April 2022, issued by the President of the\n"
        "Republic: it sets up the Presidential Leadership Council (Art. 1), the Consultation and Reconciliation\n"
        "Commission (Art. 2), the legal and economic teams (Arts 3-4), keeps the House of Representatives and the\n"
        "Shura Council (Art. 5), renews confidence in the government (Art. 6), mandates negotiations (Art. 7), ends\n"
        "the Council's term with a comprehensive settlement (Art. 8) and sets aside conflicting provisions of the\n"
        "Constitution and the laws (Art. 9). It sits beside the Constitution in %s/, %d articles.\n\n"
        "Official text as issued by the Saba news agency, from the Ministry of Foreign Affairs (%s),\n"
        "sha256 of the post's HTML %s.\n"
        "tools/constitution/append.py recreates this commit.\n\n"
        "In-force: %s\nIn-force-basis: issued and announced on 2022-04-07 (the declaration states no other date)\n"
        "Act: %s\nKind: constitution\nSource: %s\n"
        % (TITLE, FOLDER, count, POST, sha, IN_FORCE, TITLE, POST)
    )
    head = commit({"%s/%s" % (FOLDER, f): t.encode("utf-8") for f, t in files.items()}, msg,
                  "إعلان نقل السلطة 2022-04-07", "transfer-of-power-2022-04-07@mofa-ye.invalid",
                  IN_FORCE + " 12:00:00 +0300", 0)
    print("declaration", head)
    tool = open(os.path.abspath(__file__), "rb").read().replace(b"\r\n", b"\n")
    head = commit({"tools/constitution/append.py": tool},
                  "Declaration on the Transfer of Power: the tool that adds it\n\n"
                  "tools/constitution/append.py fetches the official text, splits it into %s/ and makes the\n"
                  "commit before this one.\n\nKind: documentation\n" % FOLDER, "Lexifina", "yemen-law@lexifina.com",
                  None, 1)
    os.remove(index)
    git("update-ref", "refs/heads/main", head)
    print("main", head)


if __name__ == "__main__":
    main()
