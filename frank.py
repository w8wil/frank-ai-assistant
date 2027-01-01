"""Frank: local-first desktop assistant prototype."""
import json
import os
import subprocess
import urllib.request
import webbrowser

def command(text):
    key = text.strip().lower()
    if not key.startswith("open "):
        return None
    target = key[5:].strip()
    if target == "youtube":
        webbrowser.open("https://www.youtube.com")
        return "Opening YouTube."
    apps = {"notepad": "notepad.exe", "calculator": "calc.exe"}
    if target in apps and os.name == "nt":
        subprocess.Popen([apps[target]], shell=False)
        return "Opening " + target
    return "Unsupported application on this system."

def ask(text):
    data = json.dumps({"model": os.getenv("FRANK_MODEL", "llama3.2"), "prompt": text, "stream": False}).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=120) as response:
            return json.load(response)["response"]
    except (OSError, ValueError, KeyError) as exc:
        return f"Local model unavailable: {exc}"

def main():
    print("Frank prototype. Type quit to exit.")
    while True:
        try:
            text = input("You: ").strip()
            if text.lower() in {"quit", "exit"}:
                break
            if text:
                print("Frank:", command(text) or ask(text))
        except (EOFError, KeyboardInterrupt):
            break

if __name__ == "__main__":
    main()
