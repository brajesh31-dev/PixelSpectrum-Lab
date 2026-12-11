"""Read GitHub-generated ZIP and tar.gz for the checked-out public commit.

No supplied files are stored or extracted. Only SHA-256 fingerprints of the 51
excluded input files are retained. Byte matches and path checks supplement,
not replace, provenance review; modified or embedded copies need human review.
"""
import hashlib
import io
from pathlib import PurePosixPath
import re
import subprocess
import tarfile
from urllib.request import urlopen
import zipfile

EXCLUDED = set("""0574a5074daae4df1f4d889332c14dfb72042f975d0582e311ca93207fb32793
0aae456cadd605cc7d245067ae6cf9077e5c609fd674ea1e609f27a3a00bc9ee
0af39d92519305495dc49c84c9e24d10f48b001e0091c8657bb5dc02cbd23d7f
103190f8950b71a9b6d8b274caad886e385f7358a87684d2eaf588dc7d98801f
2728e93e2026a92d2b6a9c7c5d787fe24c0cc445a4d5531a58339269c2c3d413
28cff135b9a8b886bf675277aeba742b9520cd412b2194db809318b3e78de0b0
2a1723f515bf5ab58d1fea1022ee6434e7e570bf8bda47d29056c03b583bb61d
2fb9c60dc3c2835047e1fc2efccbbd420c41322d57f0a35fd75ac86025d25e05
3366680ff3049f2c6e2e5ce7da830d6e355322511126f4cd4f834fac3db24b34
34be009707917996834dd8cd61a41db2f7d3a69ec527b0edc4bc1184b09330f1
3e267d15abbfad0176cb165a08ebecb6140d12f95a1d2a3da45350a4a9b71ce0
41c505a3768e5641aa1bf1e0697bc02361b543aac3568ad0ef5199bea46ba8b0
49035b324c98f34321c057a2912aafdd467cd178d3c93740072948e0b588ce90
514aff72ffda76bdd134a36b07f083862ff3802c1f7f1503ef6d74a65986ccf4
57a178d1dba1f430d234f3933ba208a6871fde11e33cc7cf0ed946857cbc65f8
59ea963cb410ddd9cbe16993845c6d34e8c306c400dcfff533f255858b53f51c
6344c08c13e7c424243575d11ad07e6dc8ea07a64ed9ca7c5d4f629c80979dde
640a15772da87472a992187131559e891139173a2158fbd261ae609e3e12e556
66971f0f0e6a2444ee45f4f323ec17cf7d6d14f3a709f072b8a12c57f8ba74d0
6a75dd413475c3da150697bde23df2a7f5db7dba280fe09855e7558dbb29cd83
6c20113c6d0afe2291f0925dc93a9c2f5b7d95e5ddab40ce776333ae83602ed5
7071cd7f06a86254ea2e844ee86f771457ec9214e0a868ca619df245bd59f541
74323c3c702dfd23af1b18a357be07575b9a8b8bd31e0937627f9778b72dbd85
8220751ea164f6dc0fc922db3ccbc12b0f3f5de90396b21ab49cab84fef79003
86e7c7abaedb34dde4abc2e6a3c8876671438ee736922ccde4ef0220f09f5066
8a5c480c1606d050c553b7b1bea37c7f9eae4a763c40051ac99820214a504409
8bb40c6f9c7698ced435d398653e87a807224c594ce1f14408e77ededc99acda
8f115426bb44c2e55a4262ee9d696959f73133fea57567e50cabb730af899c33
93b75eeb8a80ac8689644d789c065abaf2f2096ca74d1b03529e8ec95bc0a8f6
960d79c101c449eb14241a3bd3cfe32b4b68675a976f37ec4505865c481f9f9b
9daf1cd88a6fa428f3a76e185e277c12759d2d9132dc2c57bb7f51c465eba507
9f0e75a9137845c23ccd93cede5fd4255fa9ae0583a5160226c0d0a82d063e9e
a5066faa223676daa4802e9f25b82d64f2f60f5dd492583852f740ea6d11641f
bc9159f959882ccfd5dce796d724dc6b6d6a069e15e6977b3e2b49ff0b07afb3
bdda8197bab86c3986a22da7949235bc9627f91641b4c0af4c6d5ec9f5a865b7
c26e5a6b75ad4c81397fc95e270d9ef2589f046bbe095b197ff79583c3c07505
c2cdfb9e61293c1d99badcc70cfc4d541d27de948de5a335b72ca31ea7ce5b29
c656acb10a9e8ca9e56fadfbc3d4850088f30cfb031ec59321f23891c958098f
c70f353473917691e6547ae5e14f5bcc11c56e681fa7f7d24b86ef944d798a99
c9f29f5a5a718ab10733517a3e6264f8c8da5f675cf45b632aa2c450082109dc
ca0425d219926f8aed19840af115430ec2b023cbfa8f18f3bf98ed6bc2622ff2
cab98cc44b0bcac2243242655040457067961ab12bfe68951d4732bcf1844d11
d33442acb97db9f9fd44e13934c2236f6ec40479be2a549210cee6aebb9b21d2
dededeb132d513f95210529b454e533a4a4ac3a787d9773e19e439bef05f5dda
e88dbff08edc83cf32d69b69f35861d19fb59052fc63538eabd76a889d8954ed
e9c1790331612fa9623ad2adb3b31302e1866a6a9fbd49c5c5d9b83bf5a25a2a
f5b4d97f0fd60435de69df2169e5520db0b23376837c1753a07f779e72572e2f
f86279f60106305b57fbf47b94dd069686c002540567529278d7a3104b51fd6b
f99f4c3b9283bb41f64915644729a1a7ea5a86916642b402df4d68958804c54c
fcd764d054f18d53562829d061d10d93bdda605b1dd13a6397c5359f92edfe12
ff16e7d931d6eb35a107a618dc830e700ac39d2756b2e513b82af26e81ae5d94""".split())
REPO = "brajesh31-dev/PixelSpectrum-Lab"

def require(condition, message):
    if not condition:
        raise RuntimeError(message)

def digest(data):
    return hashlib.sha256(data).hexdigest()

def git(*args):
    return subprocess.check_output(["git", *args])

def inspect():
    sha = git("rev-parse", "HEAD").decode().strip()
    require(len(EXCLUDED) == 51 and all(re.fullmatch("[a-f0-9]{64}", h) for h in EXCLUDED), "Invalid excluded fingerprints")
    expected = {}
    for record in git("ls-tree", "-rz", sha).split(b"\0"):
        if not record:
            continue
        meta, name = record.split(b"\t", 1)
        mode, kind, oid = meta.decode().split()
        path = name.decode()
        require(kind == "blob" and mode in ("100644", "100755"), "Nonregular tracked entry: " + path)
        require(not re.search(r"(^|/)(digital-image-processing-master|chapter_.*\.m)$|\.(zip|tar|gz|docx?|pdf|png|jpe?g|tiff?)$", path, re.I), "Excluded path: " + path)
        h = digest(git("cat-file", "blob", oid))
        require(h not in EXCLUDED, "Excluded byte match: " + path)
        expected[path] = h
    require("LICENSE" in expected and "NOTICE.md" in expected, "Missing notices")
    require(b"Copyright (c) 2026 Brajesh Kumar" in git("show", sha + ":LICENSE"), "Unexpected copyright notice")
    for kind in ("zip", "tar.gz"):
        url = f"https://api.github.com/repos/{REPO}/{'zipball' if kind=='zip' else 'tarball'}/{sha}"
        with urlopen(url, timeout=60) as response:
            data = response.read(20_000_001)
        require(len(data) <= 20_000_000, "Oversized source archive")
        actual = {}
        def add(name, payload):
            p = PurePosixPath(name)
            require(not p.is_absolute() and ".." not in p.parts and len(p.parts) > 1, "Unsafe archive entry")
            path = "/".join(p.parts[1:])
            require(path not in actual, "Duplicate archive entry")
            h = digest(payload)
            require(h not in EXCLUDED, "Excluded material in archive: " + path)
            actual[path] = h
        if kind == "zip":
            with zipfile.ZipFile(io.BytesIO(data)) as archive:
                for member in archive.infolist():
                    if not member.is_dir():
                        require((member.external_attr >> 16) & 0o170000 in (0, 0o100000), "Nonregular ZIP entry")
                        add(member.filename, archive.read(member))
        else:
            with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
                for member in archive:
                    if not member.isdir():
                        require(member.isfile(), "Nonregular tar entry")
                        add(member.name, archive.extractfile(member).read())
        require(actual == expected, f"{kind} differs from checked-out tree")
        print(f"PASS actual GitHub {kind}: {sha}, {len(actual)} files, SHA-256 tree equality, zero exact matches to 51 excluded input files")
    print("Archive gate is a byte/path check, not proof of rights for modified or embedded material.")

if __name__ == "__main__":
    inspect()
