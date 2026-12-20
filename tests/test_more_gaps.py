from __future__ import annotations

import shutil
import subprocess
import sys
import threading
import uuid
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse

import pytest


def _case_dir() -> Path:
    """Return a writable directory inside the configured import roots."""
    from ctf_hunter_mcp.runtime import get_runtime

    root = Path(get_runtime().settings.import_root_paths[0])
    target = root / f"case_{uuid.uuid4().hex[:8]}"
    target.mkdir(parents=True, exist_ok=True)
    return target


def test_payload_library_categories():
    from ctf_hunter_mcp import payloads, tools_payloads

    result = tools_payloads.payload_library(category="ssti")
    assert result["ok"]
    assert result["count"] >= 5
    assert all(item["category"] == "ssti" for item in result["payloads"])
    assert "sqli" in payloads.categories()

    searched = tools_payloads.payload_library(query="union")
    assert searched["ok"] and searched["count"] >= 1


class _WebHandler(BaseHTTPRequestHandler):
    def do_GET(self):  # noqa: N802
        parsed = urlparse(self.path)
        query = parse_qs(parsed.query)
        if parsed.path.startswith("/admin"):
            body, status = b"admin panel", 200
        elif "q" in query and "{{1337*1337}}" in query["q"][0]:
            body, status = b"1787569", 200
        else:
            body, status = b"not found", 404
        self.send_response(status)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        return


def test_web_fuzz_and_ssti_local(tmp_path):
    tmp_path = _case_dir()
    server = HTTPServer(("127.0.0.1", 0), _WebHandler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        port = server.server_address[1]
        wordlist = tmp_path / "words.txt"
        wordlist.write_text("admin\nmissing\n")
        fuzzed = __import__("ctf_hunter_mcp.tools_web_scan", fromlist=["web_fuzz"]).web_fuzz(
            url=f"http://127.0.0.1:{port}/FUZZ",
            wordlist=str(wordlist),
            extensions="",
            filter_status="404",
            timeout=60,
            allow_network=True,
            allow_unlisted=True,
            allow_private=True,
        )
        assert fuzzed["ok"], fuzzed
        assert fuzzed["scope"]["scope"] == "unlisted"
        assert fuzzed["hit_count"] == 1
        probed = __import__("ctf_hunter_mcp.tools_web_scan", fromlist=["ssti_probe"]).ssti_probe(
            url=f"http://127.0.0.1:{port}/",
            param="q",
            timeout=10,
            allow_network=True,
            allow_unlisted=True,
            allow_private=True,
        )
        assert probed["ok"] and probed["hit"]
        assert probed["exploited"] == []
    finally:
        server.shutdown()


def test_classical_vigenere_and_caesar():
    from ctf_hunter_mcp import classical, tools_classical

    plaintext = ("The quick brown fox jumps over the lazy dog and then runs into the forest. " * 4).strip()
    ciphertext = classical.vigenere_encrypt(plaintext, "KEY")
    result = tools_classical.classical_crack(ciphertext, cipher="vigenere", max_key=8)
    assert result["ok"]
    assert result["results"][0]["key"].startswith("KEY")
    assert result["results"][0]["plaintext"].startswith("The quick brown fox")

    caesar = tools_classical.classical_crack(classical.caesar(plaintext, 3), cipher="caesar")
    assert caesar["results"][0]["plaintext"].startswith("The quick brown fox")


def test_ecdsa_nonce_reuse():
    from ctf_hunter_mcp import tools_crypto

    n, r, d, k = 101, 7, 55, 13
    z1, z2 = 10, 20
    s1 = pow(k, -1, n) * (z1 + r * d) % n
    s2 = pow(k, -1, n) * (z2 + r * d) % n
    result = tools_crypto.ecdsa_nonce_reuse(n=n, r=r, s1=s1, z1=z1, s2=s2, z2=z2)
    assert result["ok"] and result["verified"]
    assert result["d"] == str(d)


def test_js_analyze_local(tmp_path):
    tmp_path = _case_dir()
    from ctf_hunter_mcp import tools_web_js

    script = tmp_path / "app.js"
    script.write_text(
        'const API_KEY = "ak_live_123";\n'
        'fetch("/api/v1/users");\n'
        "// AICA{js_test_flag}\n"
        "//# sourceMappingURL=app.js.map\n"
    )
    result = tools_web_js.js_analyze(file_path=str(script))
    assert result["ok"]
    assert "/api/v1/users" in result["endpoints"]
    assert any(item["name"] == "API_KEY" for item in result["secrets"])
    assert "AICA{js_test_flag}" in result["flags"]


def test_managed_pyc_decompile(tmp_path):
    tmp_path = _case_dir()
    from ctf_hunter_mcp import tools_reverse_extra

    source = tmp_path / "flag.py"
    source.write_text('FLAG = "AICA{pyc_test}"\nprint(FLAG)\n')
    subprocess.run([sys.executable, "-m", "py_compile", str(source)], check=True)
    pyc = next((tmp_path / "__pycache__").glob("*.pyc"))
    result = tools_reverse_extra.decompile_managed(file_path=str(pyc), timeout=60)
    assert result["ok"], result
    assert "AICA{pyc_test}" in result["candidates"]


@pytest.mark.skipif(not shutil.which("wat2wasm") or not shutil.which("wasm2wat"), reason="wabt not installed")
def test_wasm_triage(tmp_path):
    tmp_path = _case_dir()
    from ctf_hunter_mcp import tools_reverse_extra

    wat = tmp_path / "t.wat"
    wat.write_text(
        '(module (import "env" "puts" (func $puts (param i32))) (memory 1) '
        '(data (i32.const 0) "AICA{wasm_test}\\00") '
        '(func (export "main") (call $puts (i32.const 0))))\n'
    )
    binary = tmp_path / "t.wasm"
    subprocess.run(["wat2wasm", str(wat), "-o", str(binary)], check=True)
    result = tools_reverse_extra.wasm_triage(file_path=str(binary), timeout=60)
    assert result["ok"]
    assert "AICA{wasm_test}" in result["candidates"]


@pytest.mark.skipif(not (shutil.which("gcc") and shutil.which("upx")), reason="gcc/upx not installed")
def test_upx_unpack(tmp_path):
    tmp_path = _case_dir()
    from ctf_hunter_mcp import tools_reverse_extra

    source = tmp_path / "t.c"
    source.write_text('#include <stdio.h>\nint main(){puts("hi");return 0;}\n')
    binary = tmp_path / "t"
    subprocess.run(["gcc", "-O2", "-o", str(binary), str(source)], check=True)
    packed = tmp_path / "packed"
    shutil.copy2(binary, packed)
    subprocess.run(["upx", "-q", str(packed)], check=True)
    result = tools_reverse_extra.unpack_binary(file_path=str(packed))
    assert result["ok"] and result["method"] == "upx"
    assert result["unpacked_path"]


@pytest.mark.skipif(not (shutil.which("mke2fs") and shutil.which("fls")), reason="e2fsprogs/sleuthkit not installed")
def test_disk_triage_ext4(tmp_path):
    tmp_path = _case_dir()
    from ctf_hunter_mcp import tools_forensics_extra

    root = tmp_path / "root"
    (root / "secret").mkdir(parents=True)
    (root / "secret" / "flag.txt").write_text("AICA{disk_test_flag}\n")
    image = tmp_path / "disk.img"
    with image.open("wb") as handle:
        handle.truncate(8 * 1024 * 1024)
    subprocess.run(["mke2fs", "-q", "-t", "ext4", "-d", str(root), str(image)], check=True)
    result = tools_forensics_extra.disk_triage(file_path=str(image), max_extract=10, timeout=60)
    assert result["ok"]
    flags = [flag for item in result["extracted"] for flag in item["flags"]]
    assert "AICA{disk_test_flag}" in flags


def test_parse_mmls():
    from ctf_hunter_mcp import forensics_extra

    sample = (
        "GUID Partition Table (EFI)\n"
        "Offset Sector: 0\n"
        "Units are in 512-byte sectors\n\n"
        "Slot      Start        End          Length       Description\n"
        "000:  Meta  0000000000   0000000000   0000000001   Safety Table\n"
        "001:  ------- 0000000000   0000002047   0000002048   Unallocated\n"
        "002:  NTFS   0000002048   0000204799   0000202752   Basic data partition\n"
    )
    partitions = forensics_extra.parse_mmls(sample)
    assert len(partitions) == 3
    assert partitions[2]["start"] == 2048
    assert partitions[2]["type"] == "NTFS"


def test_image_layers_and_audio(tmp_path):
    tmp_path = _case_dir()
    from PIL import Image

    from ctf_hunter_mcp import tools_stego_extra

    image = tmp_path / "cover.png"
    Image.new("RGB", (32, 32), (10, 20, 40)).save(image)
    layers = tools_stego_extra.image_layers(image_path=str(image))
    assert layers["ok"] and layers["count"] >= 27

    import math
    import struct
    import wave

    wav = tmp_path / "tone.wav"
    with wave.open(str(wav), "w") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(8000)
        handle.writeframes(
            b"".join(struct.pack("<h", int(8000 * math.sin(2 * math.pi * 1000 * i / 8000))) for i in range(4000))
        )
    spectrogram = tools_stego_extra.audio_spectrogram(file_path=str(wav), max_width=400)
    assert spectrogram["ok"]
    assert (tmp_path / "spectrogram_tone" / "tone.png").is_file()


@pytest.mark.skipif(not (shutil.which("steghide") and shutil.which("stegseek")), reason="steghide/stegseek not installed")
def test_stegseek_crack(tmp_path):
    tmp_path = _case_dir()
    from PIL import Image

    from ctf_hunter_mcp import tools_stego_extra

    cover = tmp_path / "cover.jpg"
    Image.new("RGB", (640, 480), (10, 20, 40)).save(cover, quality=90)
    secret = tmp_path / "secret.txt"
    secret.write_text("AICA{steghide_test}")
    embedded = subprocess.run(
        ["steghide", "embed", "-cf", str(cover), "-ef", str(secret), "-p", "hunter2", "-f"],
        capture_output=True,
        text=True,
    )
    if embedded.returncode != 0:
        pytest.skip(f"steghide embed failed: {embedded.stderr}")
    wordlist = tmp_path / "words.txt"
    wordlist.write_text("wrong\nhunter2\n")
    result = tools_stego_extra.stegseek_crack(image_path=str(cover), wordlist=str(wordlist), timeout=120)
    assert result["ok"] and result["passphrase"] == "hunter2"


def test_hash_and_zip_cracking(tmp_path):
    tmp_path = _case_dir()
    import hashlib

    from ctf_hunter_mcp import tools_cracking

    wordlist = tmp_path / "words.txt"
    wordlist.write_text("wrong\nhunter2\n")
    digest = hashlib.md5(b"hunter2").hexdigest()
    cracked = tools_cracking.hash_crack(digest, wordlist=str(wordlist), timeout=60, rules=False)
    assert cracked["ok"]
    assert cracked["cracked"][digest] == "hunter2"

    if shutil.which("zip") and shutil.which("zip2john"):
        archive = tmp_path / "a.zip"
        (tmp_path / "flag.txt").write_text("AICA{zip_test}")
        subprocess.run(["zip", "-q", "-P", "hunter2", str(archive), "flag.txt"], cwd=tmp_path, check=True)
        result = tools_cracking.crack_file(
            file_path=str(archive),
            wordlist=str(wordlist),
            timeout=120,
            extract=True,
            output_dir=str(tmp_path / "out"),
        )
        assert result["ok"] and "hunter2" in result["passwords"]


def test_evtx_flatten_attributes():
    import xml.etree.ElementTree as ET

    from ctf_hunter_mcp import forensics_extra

    root = ET.fromstring(
        '<Event><System><Provider Name="Microsoft-Windows-Security-Auditing"/>'
        '<EventID>4624</EventID><TimeCreated SystemTime="2026-01-01T00:00:00Z"/>'
        '</System><EventData><Data Name="TargetUserName">alice</Data>'
        '<Data Name="IpAddress">10.0.0.5</Data></EventData></Event>'
    )
    flat = forensics_extra._flatten(root)
    assert flat["System.EventID"] == "4624"
    assert flat["System.Provider.@Name"] == "Microsoft-Windows-Security-Auditing"
    assert flat["System.TimeCreated.@SystemTime"] == "2026-01-01T00:00:00Z"
    assert "alice" in flat["EventData.Data"]
    assert "10.0.0.5" in flat["EventData.Data"]


def test_browser_triage_chromium(tmp_path):
    import sqlite3

    from ctf_hunter_mcp import tools_forensics_extra

    tmp_path = _case_dir()
    database = tmp_path / "History"
    connection = sqlite3.connect(database)
    connection.execute(
        "CREATE TABLE urls (url TEXT, title TEXT, visit_count INTEGER, last_visit_time INTEGER)"
    )
    connection.execute(
        "INSERT INTO urls VALUES (?,?,?,?)",
        ("https://example.test/flag", "AICA{browser_history}", 2, 13300000000000000),
    )
    connection.commit()
    connection.close()
    result = tools_forensics_extra.browser_triage(file_path=str(database))
    assert result["ok"] and result["browser"] == "chromium"
    assert result["history"][0]["title"] == "AICA{browser_history}"
    assert "AICA{browser_history}" in result["flags"]


def test_email_triage_attachment(tmp_path):
    from ctf_hunter_mcp import tools_forensics_extra

    tmp_path = _case_dir()
    message = tmp_path / "mail.eml"
    message.write_text(
        "From: a@example.test\n"
        "To: b@example.test\n"
        "Subject: AICA{email_subject}\n"
        "Content-Type: multipart/mixed; boundary=BOUND\n\n"
        "--BOUND\n"
        "Content-Type: text/plain\n\n"
        "Visit https://example.test/ and read the flag.\n"
        "--BOUND\n"
        "Content-Type: application/octet-stream\n"
        "Content-Disposition: attachment; filename=note.txt\n\n"
        "AICA{email_attachment}\n"
        "--BOUND--\n"
    )
    result = tools_forensics_extra.email_triage(file_path=str(message))
    assert result["ok"]
    assert "AICA{email_subject}" in result["flags"]
    assert result["attachments"] and result["attachments"][0]["filename"] == "note.txt"
    assert "https://example.test/" in result["urls"]


def test_document_triage_pdf_and_docx(tmp_path):
    import zipfile

    from ctf_hunter_mcp import tools_forensics_extra

    tmp_path = _case_dir()
    page = tmp_path / "page.txt"
    page.write_text("%%MediaBox 0 0 300 144\n%%Font F1 Helvetica\nBT /F1 18 Tf 20 100 Td (AICA{pdf_test}) Tj ET\n")
    pdf = tmp_path / "test.pdf"
    subprocess.run(["mutool", "create", "-o", str(pdf), str(page)], check=True)
    pdf_result = tools_forensics_extra.document_triage(file_path=str(pdf))
    assert pdf_result["ok"] and "AICA{pdf_test}" in pdf_result["flags"]

    docx = tmp_path / "test.docx"
    with zipfile.ZipFile(docx, "w") as archive:
        archive.writestr(
            "word/document.xml",
            "<w:document><w:body><w:p><w:r><w:t>AICA{docx_test}</w:t></w:r></w:p></w:body></w:document>",
        )
        archive.writestr(
            "word/_rels/document.xml.rels",
            '<Relationships><Relationship Target="https://example.test/x"/></Relationships>',
        )
    docx_result = tools_forensics_extra.document_triage(file_path=str(docx))
    assert docx_result["ok"] and "AICA{docx_test}" in docx_result["flags"]
    assert "https://example.test/x" in docx_result["external_relationships"]


def test_dtmf_decode(tmp_path):
    import math
    import struct
    import wave

    from ctf_hunter_mcp import tools_stego_extra

    tmp_path = _case_dir()
    sample_rate = 8000
    pairs = {"1": (697, 1209), "5": (770, 1336), "9": (852, 1477), "0": (941, 1336)}
    frames = []
    for key in "1590":
        row, col = pairs[key]
        for index in range(int(sample_rate * 0.15)):
            value = int(12000 * (math.sin(2 * math.pi * row * index / sample_rate) + math.sin(2 * math.pi * col * index / sample_rate)) / 2)
            frames.append(value)
        frames.extend([0] * int(sample_rate * 0.05))
    wav = tmp_path / "dtmf.wav"
    with wave.open(str(wav), "w") as handle:
        handle.setnchannels(1)
        handle.setsampwidth(2)
        handle.setframerate(sample_rate)
        handle.writeframes(b"".join(struct.pack("<h", max(-32768, min(32767, value))) for value in frames))
    result = tools_stego_extra.dtmf_decode(file_path=str(wav))
    assert result["ok"] and result["sequence"] == "1590"


def test_sqlite_triage(tmp_path):
    import sqlite3

    from ctf_hunter_mcp import tools_forensics_more

    tmp_path = _case_dir()
    database = tmp_path / "app.db"
    connection = sqlite3.connect(database)
    connection.execute("CREATE TABLE notes (id INTEGER, body TEXT)")
    connection.execute("INSERT INTO notes VALUES (1, 'AICA{sqlite_flag}')")
    connection.commit()
    connection.close()
    result = tools_forensics_more.sqlite_triage(file_path=str(database))
    assert result["ok"]
    assert result["tables"][0]["name"] == "notes"
    assert "AICA{sqlite_flag}" in result["flags"]


def test_usb_hid_decoder():
    from ctf_hunter_mcp import forensics_more

    reports = [
        ("1.1.1", bytes([0, 0, 0x0B, 0, 0, 0, 0, 0])),  # h
        ("1.1.1", bytes([0, 0, 0x04, 0, 0, 0, 0, 0])),  # a
        ("1.1.1", bytes([0, 0, 0x0C, 0, 0, 0, 0, 0])),  # i
        ("1.1.1", bytes([0, 0, 0x04, 0, 0, 0, 0, 0])),  # a
    ]
    result = forensics_more._decode_hid_reports(reports)
    assert result["devices"]["1.1.1"] == "haia"


def test_lnk_triage_fixture():
    from pathlib import Path

    from ctf_hunter_mcp import tools_forensics_more

    fixture = Path(__file__).parent / "data" / "local_file.lnk"
    if not fixture.is_file():
        pytest.skip("LNK fixture missing")
    target = _case_dir() / "local_file.lnk"
    shutil.copy2(fixture, target)
    result = tools_forensics_more.lnk_triage(file_path=str(target))
    assert result["ok"] and result["count"] == 1
    assert "explorer.exe" in result["records"][0]["target"]


def test_pcap_tls_decrypt_missing_keylog():
    from ctf_hunter_mcp import tools_forensics_more

    result = tools_forensics_more.pcap_tls_decrypt(
        file_path="/tmp/opencode/tlstest/tls2.pcap",
        keylog_path="/tmp/opencode/tlstest/does-not-exist.log",
    )
    assert not result["ok"]


@pytest.mark.skipif(not shutil.which("one_gadget"), reason="one_gadget not installed")
def test_one_gadget_system_libc():
    from pathlib import Path

    from ctf_hunter_mcp import tools_pwn_extra

    libc = Path("/lib/x86_64-linux-gnu/libc.so.6")
    if not libc.is_file():
        pytest.skip("system libc not found")
    result = tools_pwn_extra.one_gadget(file_path=str(libc), timeout=60)
    assert result["ok"] and result["offsets"]


def test_gopher_url_builder():
    from ctf_hunter_mcp import tools_web

    result = tools_web.gopher_url(host="127.0.0.1", port=6379, data="*1\r\n$4\r\nPING\r\n")
    assert result["ok"]
    assert result["url"].startswith("gopher://127.0.0.1:6379/_")
    assert "%0D%0A" in result["url"]


def test_ws_probe_local():
    import threading
    import time

    from websockets.sync.server import serve

    from ctf_hunter_mcp import ws_client

    def handler(connection):
        connection.send("welcome")
        message = connection.recv()
        connection.send("echo:" + message)

    server = serve(handler, "127.0.0.1", 0)
    port = server.socket.getsockname()[1]
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        time.sleep(0.2)
        result = ws_client.probe(f"ws://127.0.0.1:{port}", ["ping"], timeout=3, receive_count=5)
        assert result["ok"]
        assert "welcome" in result["received"]
        assert "echo:ping" in result["received"]
    finally:
        server.shutdown()


def test_binary_buildinfo(tmp_path):
    from ctf_hunter_mcp import tools_reverse_extra

    tmp_path = _case_dir()
    binary = tmp_path / "ls"
    shutil.copy2("/bin/ls", binary)
    result = tools_reverse_extra.binary_buildinfo(file_path=str(binary))
    assert result["ok"]
    assert "ELF" in result["file_type"]


def test_prefetch_triage_fixture():
    from pathlib import Path

    from ctf_hunter_mcp import tools_forensics_more

    fixture = Path(__file__).parent / "data" / "CMD.EXE-89305D47.pf"
    if not fixture.is_file():
        pytest.skip("prefetch fixture missing")
    target = _case_dir() / "CMD.EXE-89305D47.pf"
    shutil.copy2(fixture, target)
    result = tools_forensics_more.prefetch_triage(file_path=str(target))
    assert result["ok"] and result["count"] == 1
    assert result["records"][0]["executable"] == "CMD.EXE"
    assert result["records"][0]["run_count"] == 3


@pytest.mark.skipif(not shutil.which("php"), reason="php not installed")
def test_php_filter_chain_executes():
    import subprocess

    from ctf_hunter_mcp import php_filter_chain

    code = '<?php echo "AICA{php_chain}"; ?>'
    generated = php_filter_chain.generate(code)
    payload = generated["payload"].replace('"', '\\"')
    proc = subprocess.run(
        ["php", "-d", "allow_url_include=0", "-r", f'include("{payload}");'],
        capture_output=True,
        timeout=120,
    )
    assert proc.returncode == 0
    assert b"AICA{php_chain}" in proc.stdout


@pytest.mark.skipif(not shutil.which("php"), reason="php not installed")
def test_php_filter_chain_tool():
    from ctf_hunter_mcp import tools_web

    result = tools_web.php_filter_chain('<?php phpinfo(); ?>')
    assert result["ok"]
    assert result["payload"].startswith("php://filter/")
    assert result["payload"].endswith("/resource=php://temp")


def test_sstv_decode_roundtrip(tmp_path):
    pytest.importorskip("sstv")
    from PIL import Image, ImageDraw

    from ctf_hunter_mcp import tools_stego_extra

    tmp_path = _case_dir()
    image = Image.new("RGB", (320, 256), (0, 0, 0))
    ImageDraw.Draw(image).text((20, 100), "TEST", fill=(255, 255, 255))
    wav = tmp_path / "test.wav"
    import sstv

    sstv.encode_to_wav_file(image, str(wav), sstv.Mode.MARTIN_1)
    result = tools_stego_extra.sstv_decode(file_path=str(wav), ocr=False)
    assert result["ok"] and result["count"] >= 1
    assert "MARTIN" in result["images"][0]["mode"]


def test_web3_rpc_mock():
    import json
    import threading
    from http.server import BaseHTTPRequestHandler, HTTPServer

    from ctf_hunter_mcp import tools_web3

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):  # noqa: N802
            length = int(self.headers.get("content-length", 0))
            request = json.loads(self.rfile.read(length) or b"{}")
            method = request.get("method")
            result = {
                "eth_chainId": "0x7a69",
                "eth_blockNumber": "0x10",
                "web3_clientVersion": "mock/1.0",
                "eth_gasPrice": "0x1",
                "eth_accounts": ["0xabc"],
                "eth_getCode": "0x6080",
                "eth_getBalance": "0xde0b6b3a7640000",
                "eth_call": "0x" + "00" * 31 + "01",
                "eth_getStorageAt": "0x" + "00" * 32,
            }.get(method, "0x0")
            body = json.dumps({"jsonrpc": "2.0", "id": 1, "result": result}).encode()
            self.send_response(200)
            self.send_header("content-type", "application/json")
            self.send_header("content-length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def log_message(self, *args):
            return

    server = HTTPServer(("127.0.0.1", 0), Handler)
    threading.Thread(target=server.serve_forever, daemon=True).start()
    try:
        url = f"http://127.0.0.1:{server.server_address[1]}"
        info = tools_web3.web3_info(url)
        assert info["chain_id"] == "0x7a69"
        contract = tools_web3.web3_contract(url, "0x1234", data="0xdeadbeef" + "00" * 31 + "02", slots="0")
        assert contract["is_contract"]
        decoded = tools_web3.web3_decode_calldata("0xdeadbeef" + "00" * 31 + "02")
        assert decoded["selector"] == "0xdeadbeef"
        assert decoded["words"][0]["uint"] == 2
    finally:
        server.shutdown()


def test_pyinstaller_extract(tmp_path):
    pytest.importorskip("PyInstaller")
    from ctf_hunter_mcp import tools_reverse_extra

    tmp_path = _case_dir()
    source = tmp_path / "app.py"
    source.write_text('print("AICA{pyi_test}")\n')
    build = subprocess.run(
        [
            sys.executable, "-m", "PyInstaller", "--onefile", "--clean", "--noconfirm",
            "--log-level", "ERROR", "--distpath", str(tmp_path / "dist"),
            "--workpath", str(tmp_path / "build"), "--specpath", str(tmp_path), str(source),
        ],
        capture_output=True,
        text=True,
        timeout=300,
    )
    if build.returncode != 0:
        pytest.skip(f"PyInstaller build failed: {build.stderr[-500:]}")
    binary = tmp_path / "dist" / "app"
    if not binary.is_file():
        pytest.skip("PyInstaller binary missing")
    result = tools_reverse_extra.pyinstaller_extract(
        file_path=str(binary),
        output_dir=str(tmp_path / "extracted"),
    )
    assert result["ok"]
    assert "AICA{pyi_test}" in result["source_flags"] or "AICA{pyi_test}" in result["flags"]


def test_usb_hid_real_pcap():
    from pathlib import Path

    from ctf_hunter_mcp import tools_forensics_more

    fixture = Path(__file__).parent / "data" / "usb_keyboard.pcapng"
    if not fixture.is_file():
        pytest.skip("USB pcap fixture missing")
    target = _case_dir() / "keyboard.pcapng"
    shutil.copy2(fixture, target)
    result = tools_forensics_more.usb_hid_decode(file_path=str(target))
    assert result["ok"] and result["reports"] > 100
    assert any("my_favorite_editor_is_vim" in flag for flag in result["flags"])
