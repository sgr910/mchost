"""Teste de ponta a ponta do MCHost num Windows de verdade (GitHub Actions)."""
import json, os, socket, subprocess, sys, time, urllib.request
from pathlib import Path
PANEL = Path(os.environ["LOCALAPPDATA"]) / "MCHost" / "mcpanel"
URL = "http://127.0.0.1:8080"
ok = True
COOKIE = ""
def check(name, cond, extra=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + ("" if cond else f"  -> {str(extra)[:600]}"), flush=True)
    ok &= bool(cond)
def up():
    try:
        socket.create_connection(("127.0.0.1", 8080), 1).close(); return True
    except OSError:
        return False
SRV = [""]
def call(method, path, body=None, cookie=None, raw=False):
    global COOKIE
    data = json.dumps(body).encode() if body is not None else None
    ck = COOKIE if cookie is None else cookie
    if SRV[0] and cookie is None:
        ck += "; srv=" + SRV[0]
    r = urllib.request.Request(URL + path, data=data, method=method,
                               headers={"Content-Type": "application/json", "Cookie": ck})
    try:
        with urllib.request.urlopen(r, timeout=120) as resp:
            sc = resp.headers.get("Set-Cookie")
            if sc and cookie is None:
                COOKIE = sc.split(";")[0]
            b = resp.read()
            return resp.status, (b if raw else (json.loads(b) if b[:1] in (b"{", b"[") else b))
    except urllib.error.HTTPError as e:
        return e.code, e.read()
POS = {}
def log_since(name, n):
    st, j = call("GET", f"/api/log/{name}?since={n}")
    if st != 200:
        return n, []
    return j["n"], j["lines"]
def wait_log(name, pat_ok, pats_bad, timeout):
    t0, seen = time.time(), []
    while time.time() - t0 < timeout:
        n2, lines = log_since(name, POS.get(name, 0)); POS[name] = n2
        for ln in lines:
            print(f"   {name}| " + ln[:220], flush=True); seen.append(ln)
            if pat_ok in ln: return True, seen
            if any(b in ln for b in pats_bad): return False, seen
        time.sleep(2)
    return False, seen
for _ in range(60):
    if up(): break
    time.sleep(1)
check("painel ligou sozinho depois do instalador", up())
pw = (PANEL / "data" / "password.txt").read_text().strip()
st, _ = call("POST", "/login", {"password": pw})
check("login com a senha", st == 200 and COOKIE.startswith("s="), st)
call("GET", "/api/status"); time.sleep(2)
st, s = call("GET", "/api/status")
check("status: RAM e CPU do PC", s["mem_total"] > 1000 and isinstance(s["sys_cpu"], (int, float)), s)
print("== convite: QR / codigo", flush=True)
st, p = call("POST", "/api/pair/new", {})
check("convite gerado", st == 200 and len(p["code"]) == 6, p)
st, _ = call("POST", "/login/pair", {"code": p["code"]}, cookie="")
check("outro aparelho entra com o codigo", st == 200)
print("== banco de dados (MariaDB para Windows)", flush=True)
st, j = call("GET", "/api/db")
check("banco: pode instalar", st == 200 and j["can_install"] and not j["installed"], j)
call("POST", "/api/db/install", {})
for _ in range(240):
    st, j = call("GET", "/api/db")
    if not j["installing"]: break
    time.sleep(3)
n, lines = log_since("db", 0); print("\n".join("   db| " + x[:200] for x in lines[-25:]), flush=True)
check("banco: instalado e ligado", j["installed"] and j["running"] and j["ready"], j)
st, j = call("POST", "/api/db/create", {"name": "luckperms"})
check("banco: criado", st == 200 and j["databases"] and j["databases"][0]["name"] == "luckperms", j)
if st == 200:
    d = j["databases"][0]
    cli = str(PANEL / "bin" / "mariadb" / "bin" / "mariadb.exe")
    r = subprocess.run([cli, "--protocol=TCP", "-h", "127.0.0.1", "-P", str(j["port"]), "-u", d["user"], "-N", "-B", "-e",
                        "CREATE TABLE luckperms.t(n VARCHAR(9)); INSERT INTO luckperms.t VALUES('Steve'); SELECT n FROM luckperms.t;"],
                       capture_output=True, text=True, env=dict(os.environ, MYSQL_PWD=d["password"]))
    check("banco: plugin conecta e grava", r.stdout.strip() == "Steve", r.stderr)
    st, body = call("GET", "/api/db/dump/luckperms", raw=True)
    check("banco: baixar .sql", st == 200 and b"Steve" in body, body[:200])
    st, j2 = call("POST", "/api/db/stop", {}); st, j3 = call("POST", "/api/db/start", {})
    check("banco: desliga e liga de novo", st == 200 and j3["running"], j3)
print("== Vanilla 1.21.1", flush=True)
POS["server"] = log_since("server", 0)[0]
call("POST", "/api/config", {"ram_mb": 1536})
call("POST", "/api/install", {"type": "vanilla", "version": "1.21.1", "mc": "1.21.1"})
good, _ = wait_log("server", "instalacao concluida", ["ERRO na instalacao"], 600)
check("vanilla instalado", good)
call("POST", "/api/eula", {"accept": True})
st, _ = call("POST", "/api/server/start")
good, _ = wait_log("server", "Done (", ["processo finalizado", "nao consegui"], 900)
check("vanilla ligou", good)
call("POST", "/api/server/stop")
good, _ = wait_log("server", "processo finalizado (codigo 0)", ["codigo 1", "forcando"], 120)
check("vanilla parou salvando", good)
print("== Dois servidores ligados ao mesmo tempo", flush=True)
st, n = call("POST", "/api/servers", {"name": "Mundo 2"})
check("cria o segundo servidor", st == 200 and n.get("port") == 25566, n)
SID = n.get("id", "")
SRV[0] = SID; POS["server"] = 0
call("POST", "/api/config", {"ram_mb": 1024})
call("POST", "/api/install", {"type": "vanilla", "version": "1.21.1", "mc": "1.21.1"})
good, _ = wait_log("server", "instalacao concluida", ["ERRO na instalacao"], 600)
check("vanilla no segundo servidor", good)
call("POST", "/api/eula", {"accept": True})
SRV[0] = ""
st, _ = call("POST", "/api/server/start")
SRV[0] = SID
st2, _ = call("POST", "/api/server/start")
good2, _ = wait_log("server", "Done (", ["processo finalizado"], 900)
check("segundo servidor ligou", good2)
SRV[0] = ""; POS["server"] = 0
good1 = False
for _ in range(300):
    st, L = call("GET", "/api/servers")
    if all(x.get("server") for x in L["servers"]) and len(L["servers"]) == 2:
        good1 = True; break
    time.sleep(3)
time.sleep(25)
st, L = call("GET", "/api/servers")
print("   ", [(x["name"], x.get("server"), x.get("port"), x.get("ram_mb")) for x in L["servers"]], flush=True)
check("os dois ONLINE ao mesmo tempo", good1 and all(x.get("server") for x in L["servers"]), L)
out = subprocess.run(["netstat", "-ano"], capture_output=True, text=True).stdout
check("portas 25565 e 25566 abertas", ":25565 " in out and ":25566 " in out)
print("== Parar MCHost", flush=True)
(PANEL / "data" / "quit").write_text("1")
for _ in range(90):
    if not up(): break
    time.sleep(1)
check("painel desligou", not up())
time.sleep(3)
out = subprocess.run(["tasklist"], capture_output=True, text=True).stdout.lower()
check("nada sobrando (java/mariadbd)", "java.exe" not in out and "mariadbd.exe" not in out, [l for l in out.splitlines() if "java" in l or "mariadb" in l])
print("CIWIN-OK" if ok else "CIWIN-FAIL", flush=True)
sys.exit(0 if ok else 1)
