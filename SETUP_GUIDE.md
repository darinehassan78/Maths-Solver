# New Machine Setup / Disaster Recovery Guide

Full steps to get **AI Maths Tutor + Maths Notes Creator** running from a completely fresh
Windows machine — whether that's because your current laptop won't boot, or you're setting a
friend up with a similar project from scratch. Follow it top to bottom the first time; skip
around once you know it.

> **Note on "Visual Studio" vs "VS Code":** these are two different products from Microsoft.
> **Visual Studio** is a large IDE mainly for C#/.NET/C++. **VS Code** (Visual Studio *Code*) is
> the free, lightweight code editor that Claude Code integrates with, and what this project was
> actually built in. This guide installs **VS Code**.

---

## 0. Your safety net even without doing anything

This project's folder lives inside **OneDrive** (`...\OneDrive\Desktop\AI Course\...`). As long as
OneDrive finished syncing before a laptop dies, the raw files are already recoverable by signing
into the *same Microsoft account* on any other machine — Windows will re-download the whole
OneDrive folder automatically, or you can grab individual files from onedrive.com in a browser.

That gets your **files** back, but not version history or an easy `git clone`. Section 2 below
covers the proper backup (GitHub) — this project has a local git repo already (`git init` +
first commit done), it just isn't pushed anywhere remote yet. Do that whenever you're ready;
nothing below depends on it.

---

## 1. Install the core tools

Open **PowerShell** (Start menu → type "PowerShell") and run each of these. `winget` is
Microsoft's built-in package manager — it ships with Windows 10/11, no separate install needed.

```powershell
# Git — version control
winget install --id Git.Git -e --accept-source-agreements --accept-package-agreements

# VS Code — the editor
winget install --id Microsoft.VisualStudioCode -e --accept-source-agreements --accept-package-agreements

# Python 3.11+ — backend
winget install --id Python.Python.3.11 -e --accept-source-agreements --accept-package-agreements

# Node.js LTS — frontend
winget install --id OpenJS.NodeJS.LTS -e --accept-source-agreements --accept-package-agreements

# GitHub CLI — makes GitHub auth/repo creation painless (optional but recommended)
winget install --id GitHub.cli -e --accept-source-agreements --accept-package-agreements
```

**Close and reopen PowerShell after this** so the new tools are on your `PATH`, then verify:

```powershell
git --version
code --version
python --version
node --version
npm --version
gh --version
```

Each should print a version number. If `python`/`node`/etc. aren't found, reopen PowerShell again
(or restart the machine) — installers sometimes need a fresh shell to pick up `PATH` changes.

---

## 2. Install Claude Code and connect it to VS Code

```powershell
npm install -g @anthropic-ai/claude-code
```

(Check [claude.ai/code](https://claude.ai/code) for the current official install method if this
ever changes — npm global install has been the standard approach.)

**How the integration works:** open the project folder in VS Code, then open VS Code's *integrated
terminal* (`` Ctrl+` ``) and run:

```powershell
claude
```

The first time you do this inside VS Code, Claude Code detects the IDE and offers to install its
companion VS Code extension — accept that. Once installed, Claude Code's file edits show up as
inline diffs in VS Code's editor (not just terminal text), and it's aware of which file you have
open. You sign in with your Anthropic/Claude account the first time `claude` runs — it'll open a
browser login page automatically.

---

## 3. Get a GitHub account and back this project up (recommended, do it once)

If you don't already have a GitHub account, create one free at
[github.com/join](https://github.com/join).

Then, from inside the project folder in PowerShell:

```powershell
gh auth login
```

Follow the prompts (choose GitHub.com → HTTPS → login with a web browser — it'll give you a code
to paste into a browser tab it opens). Once authenticated:

```powershell
gh repo create maths-tutor --private --source=. --remote=origin
git push -u origin main
```

That creates a **private** GitHub repo from the code already committed locally, and pushes it.
From now on, after any future changes:

```powershell
git add -A
git commit -m "describe what changed"
git push
```

That's your real disaster-recovery backup — see Section 8 for restoring from it on a new machine.

---

## 4. Get the project code onto this machine

**If you have a GitHub backup (Section 3 done on the old machine):**

```powershell
cd ~\Desktop
git clone https://github.com/<your-username>/maths-tutor.git "Maths Solver"
cd "Maths Solver"
```

**If you don't, and are recovering from OneDrive instead:** sign into OneDrive with the same
Microsoft account and let it sync `Desktop\AI Course\Agentic AI\Maths Solver` back down, then
`cd` into it in PowerShell.

**If you're helping a friend start a similar project from scratch** (no existing code to
restore): skip this section, `mkdir` a new empty folder instead, `cd` into it, open it in VS Code,
run `claude`, and describe what you want built — that's how this project itself started.

---

## 5. Backend setup

```powershell
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
copy .env.example .env
```

Open `.env` in VS Code and fill in `GEMINI_API_KEY` — get a **free** key (no card required) at
[aistudio.google.com/apikey](https://aistudio.google.com/apikey). Everything else in `.env` has
a working default.

```powershell
python -m app.db.init_db      # creates the local SQLite database
pytest                        # optional: confirms everything works (should show all tests passing)
```

---

## 6. Frontend setup

Open a **second** PowerShell window (leave the backend one as-is) and run:

```powershell
cd "path\to\Maths Solver\frontend"
npm install
copy .env.example .env.local
```

`.env.local`'s default (`http://localhost:8000`) is correct for local-only use — leave it as-is
unless you're also doing the Tailscale remote-access setup in Section 9, in which case see that
section for what to put there instead.

---

## 7. Running both servers

These are the **exact commands used throughout this project's development** — they launch each
server as a fully independent Windows process (survives even if the terminal/tool that started it
closes), which is why we don't just use `npm run dev` / `uvicorn ...` directly in a normal
terminal for anything long-running.

**Backend** (run from the `backend` folder, or adjust `-WorkingDirectory`):

```powershell
$backendDir = "C:\path\to\Maths Solver\backend"
$logOut = Join-Path $backendDir "uvicorn.out.log"
$logErr = Join-Path $backendDir "uvicorn.err.log"
Start-Process -FilePath "$backendDir\.venv\Scripts\python.exe" `
  -ArgumentList "-m","uvicorn","app.main:app","--host","0.0.0.0","--port","8000" `
  -WorkingDirectory $backendDir `
  -WindowStyle Hidden `
  -RedirectStandardOutput $logOut `
  -RedirectStandardError $logErr `
  -PassThru
```

**Frontend:**

```powershell
$frontendDir = "C:\path\to\Maths Solver\frontend"
$logOut = Join-Path $frontendDir "next.out.log"
$logErr = Join-Path $frontendDir "next.err.log"
Start-Process -FilePath "$frontendDir\node_modules\.bin\next.cmd" `
  -ArgumentList "dev","-H","0.0.0.0","-p","3000" `
  -WorkingDirectory $frontendDir `
  -WindowStyle Hidden `
  -RedirectStandardOutput $logOut `
  -RedirectStandardError $logErr `
  -PassThru
```

**To stop and restart either one** (e.g. after changing backend code, which doesn't hot-reload):

```powershell
# Stop whatever's listening on 8000 (backend) or 3000 (frontend)
Get-NetTCPConnection -LocalPort 8000 -State Listen -ErrorAction SilentlyContinue |
  Select-Object -ExpandProperty OwningProcess -Unique |
  ForEach-Object { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue }
```

Then re-run the relevant `Start-Process` block above.

**⚠️ One thing that broke this project once:** never run `npm run build` in the `frontend` folder
while the `next dev` server (started above) is still running — they fight over the same `.next`
build folder and corrupt it. If that ever happens (dev server throws `MODULE_NOT_FOUND` on
`.next/server/pages/_document.js`), fix it with:

```powershell
Remove-Item -Recurse -Force "C:\path\to\Maths Solver\frontend\.next"
```

then restart the frontend with the `Start-Process` block above.

---

## 8. Verify it's working

```powershell
curl http://localhost:8000/health          # should print {"status":"ok"}
curl http://localhost:3000                 # should print HTML (200)
```

Then open **http://localhost:3000** in a browser. Try both "Solve a Question" and "Study Notes".

---

## 9. Optional: access it from another device (Tailscale)

This is how remote access was actually set up for this project — a private VPN-style network, not
a public tunnel. Only devices signed into *your* Tailscale account can connect.

```powershell
winget install --id Tailscale.Tailscale -e --accept-source-agreements --accept-package-agreements
& "C:\Program Files\Tailscale\tailscale.exe" up
```

This prints a login URL — open it in a browser and sign in (any account: Google/Microsoft/GitHub).
Then get this machine's Tailscale IP:

```powershell
& "C:\Program Files\Tailscale\tailscale.exe" status
```

The first column is this PC's Tailscale IP (e.g. `100.x.x.x`). Update `frontend\.env.local`'s
`NEXT_PUBLIC_API_BASE_URL` to `http://<that-ip>:8000`, and add it to `backend\.env`'s
`CORS_ORIGINS` (comma-separated, alongside the existing `http://localhost:3000`). Restart both
servers (Section 7) after editing.

**Open the firewall — must be run as Administrator** (right-click PowerShell →
"Run as administrator"):

```powershell
New-NetFirewallRule -DisplayName "Maths Tutor - Tailscale 3000" `
  -Direction Inbound -Protocol TCP -LocalPort 3000 `
  -RemoteAddress 100.64.0.0/10 -Action Allow

New-NetFirewallRule -DisplayName "Maths Tutor - Tailscale 8000" `
  -Direction Inbound -Protocol TCP -LocalPort 8000 `
  -RemoteAddress 100.64.0.0/10 -Action Allow
```

These only allow traffic that's already arrived through the encrypted Tailscale tunnel — nothing
is exposed to the public internet or even your regular home Wi-Fi.

On your phone/other device: install the Tailscale app, sign into the **same account**, then visit
`http://<this-pc's-tailscale-ip>:3000` from that device's browser — works on any network.

---

## 10. Quick reference: what a friend needs for a *similar but new* project

If a friend wants to build something like this from scratch rather than restore this exact
project:

1. Sections 1–2 above (VS Code, Git, Python, Node, Claude Code) — identical, always needed first.
2. Skip Sections 3–4 (no existing repo to back up or clone yet).
3. `mkdir their-project-name`, `cd` into it, `code .` to open it in VS Code, open the integrated
   terminal, run `claude`.
4. Describe what they want built, in plain language — the same way this project started. Claude
   Code will scaffold the project, and Sections 5–9 above become relevant once there's a real
   backend/frontend to run.

---

## 11. Building a standalone .exe to share with anyone

This packages the whole app — frontend and backend — into one `AIMathsTutor.exe` that anyone can
double-click on Windows with nothing installed (no Python, no Node). Each recipient enters their
own free Gemini API key on first launch (a one-time setup screen); your own key is never bundled
into the file.

```powershell
backend\.venv\Scripts\python.exe -m pip install pyinstaller   # one-time, if not already installed
backend\.venv\Scripts\python.exe build_exe.py
```

This runs in two stages (see `build_exe.py` for details):
1. Builds the frontend as a static export (`frontend\out`) configured to call the API with
   relative URLs, and copies it to `backend\frontend_out`.
2. Freezes `backend\launcher.py` with PyInstaller into one file.

**Expect this to take 10-15+ minutes** — it bundles scipy/numpy/sympy plus three LLM SDKs, and
this project's OneDrive folder location adds noticeable overhead (see the general OneDrive-slowness
note in Section 7). The result is `dist\AIMathsTutor.exe`, roughly 130MB — that's normal for a
one-file Python build with this dependency set, not a mistake.

**To share it:** just send that one `.exe` file (e.g. via a USB drive, cloud storage link, or
Tailscale file transfer — email/Discord/etc. often block or shrink files this large). The
recipient double-clicks it, a console window opens briefly, then their browser opens to the app
automatically. Their API key and any solve/notes history are stored locally in
`%APPDATA%\AIMathsTutor\` on their machine — nothing is sent back to you.

**After changing any frontend or backend code**, rerun `build_exe.py` to get an updated `.exe` —
it's not something that updates itself.
