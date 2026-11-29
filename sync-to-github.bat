@echo off
setlocal EnableDelayedExpansion
chcp 65001 >nul 2>&1
cd /d "%~dp0"

REM ===================================================================
REM  AI-Learning one-click sync. Double-click friendly.
REM  Standard Git + built-in Windows commands only; no third-party deps.
REM  Override SYNC_REPO_URL / SYNC_BRANCH via environment for isolated tests.
REM  Options: --no-pause (CLI), --verify-only (check hashes, no add/commit/push)
REM  First non-option argument is used as the commit message.
REM  This script NEVER force-pushes, resets, rebases, aborts or deletes files.
REM ===================================================================

if not defined SYNC_REPO_URL set "SYNC_REPO_URL=https://github.com/alaskevin2006-del/AI-Learning.git"
if not defined SYNC_BRANCH set "SYNC_BRANCH=main"
set "TMPBASE=%TEMP%\ai-learning-sync"
set "ERRFILE=%TMPBASE%-%RANDOM%.err"
set "LISTFILE=%TMPBASE%-%RANDOM%.lst"
set "REFFILE=%TMPBASE%-%RANDOM%.ref"
set "DOPAUSE=1"
set "VERIFYONLY=0"
set "MSG="
set "ERRCODE=1"
set "STAGE=init"
set "REASON="
set "FIX="
set "COMMITTED=0"
set "SENSITIVE=0"
set "LHASH="
set "RHASH="
set "REMOTE_BRANCH=1"
set "AHEAD=0"
set "BEHIND=0"

REM ---------------- arguments ----------------
:argloop
if "%~1"=="" goto :argdone
if /i "%~1"=="--no-pause" (
  set "DOPAUSE=0"
) else if /i "%~1"=="--verify-only" (
  set "VERIFYONLY=1"
) else (
  if not defined MSG set "MSG=%~1"
)
shift
goto :argloop
:argdone
if not defined MSG set "MSG=sync: %date% %time%"

echo ============================================================
echo  AI-Learning  -^>  GitHub one-click sync
echo  repo  : %SYNC_REPO_URL%
echo  branch: %SYNC_BRANCH%
echo  mode  : normal / verify-only=!VERIFYONLY!
echo ============================================================

REM ---------------- 0/8 precheck ----------------
set "STAGE=0/8 Precheck"
where git >nul 2>&1
if errorlevel 1 (
  set "REASON=git executable not found in PATH"
  set "FIX=Install Git for Windows, then run this script again."
  set "ERRCODE=2"
  goto :fail
)

REM ---------------- 1/8 repository root ----------------
set "STAGE=1/8 Repository root"
if not exist ".git\" (
  set "REASON=No .git directory next to this script"
  set "FIX=Put this script in the AI-Learning repo root, or clone the repo first."
  set "ERRCODE=2"
  goto :fail
)
set "PFX="
for /f "delims=" %%p in ('git rev-parse --show-prefix 2^>nul') do set "PFX=%%p"
if defined PFX (
  set "REASON=Script is not at the repository root - prefix: !PFX!"
  set "FIX=Move the script to the repo root and run it again."
  set "ERRCODE=2"
  goto :fail
)
set "TOP="
for /f "delims=" %%t in ('git rev-parse --show-toplevel 2^>nul') do set "TOP=%%t"
set "TOPN=!TOP:/=\!"
if /i not "!TOPN!"=="%CD%" (
  set "REASON=Repository root mismatch - !TOP! vs %CD%"
  set "FIX=Run the script from the AI-Learning repo root; check for a parent .git."
  set "ERRCODE=2"
  goto :fail
)
echo [1/8] Repo root OK: !TOP!

REM ---------------- 2/8 unfinished rebase / conflicts ----------------
REM  Checked BEFORE branch config: during a rebase HEAD is detached.
set "STAGE=2/8 Git state"
set "GITSTATE=ok"
if exist ".git\rebase-merge" set "GITSTATE=unfinished rebase"
if exist ".git\rebase-apply" set "GITSTATE=unfinished rebase apply"
if exist ".git\MERGE_HEAD" set "GITSTATE=unfinished merge"
if exist ".git\CHERRY_PICK_HEAD" set "GITSTATE=unfinished cherry-pick"
if exist ".git\REVERT_HEAD" set "GITSTATE=unfinished revert"
git ls-files -u > "%LISTFILE%" 2>nul
if exist "%LISTFILE%" (
  for %%A in ("%LISTFILE%") do if %%~zA GTR 0 if "!GITSTATE!"=="ok" set "GITSTATE=unmerged index entries"
)
if not "!GITSTATE!"=="ok" (
  set "REASON=!GITSTATE! detected"
  set "FIX=Run git status, resolve conflicts manually, finish with git rebase --continue or git merge --continue, then run this script again. This script will NOT abort, reset or discard your changes."
  set "ERRCODE=6"
  goto :fail
)
echo [2/8] Git state clean

REM ---------------- 3/8 remote URL and branch ----------------
set "STAGE=3/8 Remote / branch config"
set "CURURL="
for /f "delims=" %%u in ('git remote get-url origin 2^>nul') do if not defined CURURL set "CURURL=%%u"
if not defined CURURL (
  set "REASON=Remote 'origin' is not configured"
  set "FIX=Run: git remote add origin %SYNC_REPO_URL%  then run this script again."
  set "ERRCODE=2"
  goto :fail
)
if /i not "!CURURL!"=="%SYNC_REPO_URL%" (
  set "REASON=origin URL mismatch - !CURURL! vs %SYNC_REPO_URL%"
  set "FIX=Check the target repo. Set SYNC_REPO_URL or fix origin with git remote set-url, then run again."
  set "ERRCODE=2"
  goto :fail
)
set "CURBR="
for /f "delims=" %%b in ('git symbolic-ref --short HEAD 2^>nul') do set "CURBR=%%b"
if not defined CURBR (
  set "REASON=Detached HEAD or unknown current branch"
  set "FIX=Checkout branch %SYNC_BRANCH% manually, then run this script again."
  set "ERRCODE=2"
  goto :fail
)
if /i not "!CURBR!"=="%SYNC_BRANCH%" (
  set "REASON=Current branch is !CURBR!, expected %SYNC_BRANCH%"
  set "FIX=Checkout %SYNC_BRANCH% manually, then run this script again."
  set "ERRCODE=2"
  goto :fail
)
echo [3/8] origin and branch OK

REM ---------------- 4/8 remote probe ----------------
set "STAGE=4/8 Remote probe"
git ls-remote --exit-code --heads origin %SYNC_BRANCH% > "%REFFILE%" 2> "%ERRFILE%"
if errorlevel 128 (
  call :classify
  goto :fail
)
REM  Some Git versions report a fatal error with exit code 2; inspect stderr.
findstr /i /c:"fatal:" /c:"error:" /c:"unable to" /c:"not found" /c:"denied" "%ERRFILE%" >nul 2>nul
if not errorlevel 1 (
  call :classify
  goto :fail
)
REM  An empty remote can return exit 0 with no output; trust the ref list, not the code.
set "REMOTE_BRANCH=0"
if exist "%REFFILE%" (
  for %%A in ("%REFFILE%") do if %%~zA GTR 0 set "REMOTE_BRANCH=1"
)
if "%REMOTE_BRANCH%"=="0" (
  echo [4/8] Remote branch !SYNC_BRANCH! does not exist yet - first push will create it
) else (
  echo [4/8] Remote branch !SYNC_BRANCH! found
)

REM ---------------- 5/8 fetch latest remote state ----------------
set "STAGE=5/8 Fetch"
git fetch --prune origin >nul 2> "%ERRFILE%"
if errorlevel 1 (
  call :classify
  goto :fail
)
echo [5/8] Fetched latest remote state

REM ---------------- 6/8 ahead / behind analysis ----------------
set "STAGE=6/8 Ahead / behind analysis"
if "%REMOTE_BRANCH%"=="1" (
  git rev-parse --verify origin/%SYNC_BRANCH% >nul 2>nul
  if errorlevel 1 (
    set "REASON=Remote tracking ref origin/%SYNC_BRANCH% missing after fetch"
    set "FIX=Run git fetch origin manually and check the remote branch, then run this script again."
    set "ERRCODE=5"
    goto :fail
  )
  for /f "tokens=1,2" %%a in ('git rev-list --left-right --count HEAD...origin/%SYNC_BRANCH% 2^>nul') do (
    set "AHEAD=%%a"
    set "BEHIND=%%b"
  )
)
echo [6/8] ahead=!AHEAD! behind=!BEHIND!
if "%VERIFYONLY%"=="0" (
  if !BEHIND! GTR 0 (
    if !AHEAD! GTR 0 (
      set "STAGE=6/8 Divergence check"
      set "REASON=Local and remote diverged - ahead !AHEAD! behind !BEHIND!"
      set "FIX=Inspect with git log --oneline --graph --all; manually run git pull --rebase origin %SYNC_BRANCH%, resolve conflicts, then run this script again. This script will NOT rebase or force-push."
      set "ERRCODE=6"
      goto :fail
    )
    git -c core.quotepath=false status --porcelain --untracked-files=no > "%LISTFILE%" 2>nul
    set "DIRTY=0"
    if exist "%LISTFILE%" (
      for %%A in ("%LISTFILE%") do if %%~zA GTR 0 set "DIRTY=1"
    )
    if "!DIRTY!"=="1" (
      set "STAGE=6/8 Fast-forward check"
      set "REASON=Remote has !BEHIND! new commits and the working tree has uncommitted changes"
      set "FIX=Commit or stash your changes manually, then run this script again."
      set "ERRCODE=6"
      goto :fail
    )
    set "STAGE=6/8 Fast-forward"
    git merge --ff-only origin/%SYNC_BRANCH% >nul 2> "%ERRFILE%"
    if errorlevel 1 (
      call :classify
      goto :fail
    )
    echo       Fast-forwarded to origin/!SYNC_BRANCH!
  )
)

REM ---------------- 7/8 change scope, stage, commit ----------------
if "%VERIFYONLY%"=="1" goto :skip_commit
set "STAGE=7/8 Change scope"
echo [7/8] Working tree changes BEFORE staging:
git -c core.quotepath=false status --short --untracked-files=all
git -c core.quotepath=false status --short --untracked-files=all > "%LISTFILE%" 2>nul
findstr /b /c:" D" /c:"D" "%LISTFILE%" >nul 2>nul
if not errorlevel 1 (
  set "REASON=Deletion detected in the change set - this script never stages deletions automatically"
  set "FIX=Review with git status. Restore the files or stage deletions intentionally yourself, then run again. git add -A was NOT executed."
  set "ERRCODE=2"
  goto :fail
)
call :check_sensitive "%LISTFILE%"
if "!SENSITIVE!"=="1" (
  set "REASON=Possible private / credential / temp file in the change set"
  set "FIX=Add it to .gitignore or move it out of the repo, then run this script again. Nothing was staged or deleted."
  set "ERRCODE=2"
  goto :fail
)
git add -A >nul 2> "%ERRFILE%"
if errorlevel 1 (
  call :classify
  goto :fail
)
echo       Staged changes:
git -c core.quotepath=false diff --cached --name-status
git diff --cached --quiet >nul 2>nul
if errorlevel 1 (
  set "STAGE=7/8 Commit"
  echo       Committing: !MSG!
  git commit -m "!MSG!" >nul 2> "%ERRFILE%"
  if errorlevel 1 (
    call :classify
    goto :fail
  )
  set "COMMITTED=1"
) else (
  echo       No local file changes - skipping commit
)
:skip_commit

REM ---------------- 8/8 push (only when needed) ----------------
set "STAGE=8/8 Push"
set "NEEDPUSH=0"
if "%REMOTE_BRANCH%"=="0" set "NEEDPUSH=1"
if !AHEAD! GTR 0 set "NEEDPUSH=1"
if "!COMMITTED!"=="1" set "NEEDPUSH=1"
if "%VERIFYONLY%"=="1" set "NEEDPUSH=0"
if "%NEEDPUSH%"=="1" (
  echo [8/8] Pushing to %SYNC_REPO_URL%
  git push -u origin %SYNC_BRANCH% >nul 2> "%ERRFILE%"
  if errorlevel 1 (
    call :classify
    goto :fail
  )
) else (
  echo [8/8] No push required - verifying current state
)

REM ---------------- mandatory post-push verification ----------------
set "STAGE=Verify"
git ls-remote --exit-code --heads origin %SYNC_BRANCH% > "%REFFILE%" 2> "%ERRFILE%"
if errorlevel 1 (
  set "REASON=Cannot read remote branch hash - verification incomplete"
  set "FIX=Check network / GitHub credentials, then run this script again. Local commits are safe; success is NOT reported."
  set "ERRCODE=7"
  goto :fail
)
for /f "tokens=1" %%r in ('type "%REFFILE%"') do if not defined RHASH set "RHASH=%%r"
for /f "tokens=1" %%h in ('git rev-parse HEAD 2^>nul') do set "LHASH=%%h"
if not defined RHASH (
  set "REASON=Remote hash is empty - verification incomplete"
  set "FIX=Check the remote branch, then run this script again. Success is NOT reported."
  set "ERRCODE=7"
  goto :fail
)
if not defined LHASH (
  set "REASON=Local HEAD is empty - verification incomplete"
  set "FIX=Check the local repository, then run this script again."
  set "ERRCODE=7"
  goto :fail
)
if /i not "!LHASH!"=="!RHASH!" (
  set "REASON=Hash mismatch: local !LHASH! / remote !RHASH!"
  set "FIX=Some commits were not pushed. Run this script again; do NOT force-push."
  set "ERRCODE=7"
  goto :fail
)
echo       VERIFIED: local HEAD == remote/%SYNC_BRANCH% == !LHASH!

echo.
echo [OK] Sync complete. Commit: !LHASH!
call :cleanup
if "%DOPAUSE%"=="1" (
  echo.
  echo Press any key to close this window...
  pause >nul
)
exit /b 0

REM ===================================================================
REM  Subroutines
REM ===================================================================

:classify
set "REASON=Unclassified Git error"
set "FIX=Read the git error output above, fix the cause, then run this script again."
set "ERRCODE=1"
findstr /i /c:"Could not resolve host" /c:"Could not resolve proxy" /c:"unable to access" /c:"timed out" /c:"Connection refused" /c:"Failed to connect" /c:"SSL" /c:"TLS" /c:"Recv failure" /c:"Early EOF" /c:"network is unreachable" "%ERRFILE%" >nul 2>nul
if not errorlevel 1 (
  set "REASON=Network / TLS error"
  set "FIX=Check network, proxy, VPN or GitHub status, then run this script again."
  set "ERRCODE=3"
  exit /b 0
)
findstr /i /c:"Authentication failed" /c:"could not read Username" /c:"Invalid username or password" /c:"Permission denied" /c:"403" /c:"401" /c:"Login failed" /c:"terminal prompts disabled" /c:"Repository not found" /c:"Access denied" "%ERRFILE%" >nul 2>nul
if not errorlevel 1 (
  set "REASON=Authentication / permission failure"
  set "FIX=Complete the GitHub sign-in window or renew stored credentials, then run this script again."
  set "ERRCODE=4"
  exit /b 0
)
findstr /i /c:"couldn't find remote ref" /c:"no such ref" /c:"not a valid ref" /c:"does not exist" /c:"not found" "%ERRFILE%" >nul 2>nul
if not errorlevel 1 (
  set "REASON=Remote branch / repository does not exist"
  set "FIX=Create the branch on GitHub, or correct SYNC_REPO_URL / SYNC_BRANCH, then run again."
  set "ERRCODE=5"
  exit /b 0
)
exit /b 0

:check_sensitive
set "SENSITIVE=0"
findstr /i /c:".env" /c:".key" /c:".pem" /c:".p12" /c:".pfx" /c:"secret" /c:"password" /c:"credential" /c:".log" /c:"node_modules" /c:".workbuddy" /c:"id_rsa" "%~1" >nul 2>nul
if not errorlevel 1 set "SENSITIVE=1"
exit /b 0

:cleanup
if exist "%ERRFILE%" del "%ERRFILE%" >nul 2>&1
if exist "%LISTFILE%" del "%LISTFILE%" >nul 2>&1
if exist "%REFFILE%" del "%REFFILE%" >nul 2>&1
exit /b 0

:fail
echo.
echo [X] SYNC FAILED
echo     Stage : !STAGE!
echo     Reason: !REASON!
echo     Fix   : !FIX!
echo     No reset, no force push, no file deletion, no history rewrite.
if exist "%ERRFILE%" (
  for %%A in ("%ERRFILE%") do if %%~zA GTR 0 (
    echo     --- git error output ---
    type "%ERRFILE%"
  )
)
call :cleanup
if "%DOPAUSE%"=="1" (
  echo.
  echo Press any key to close this window...
  pause >nul
)
exit /b !ERRCODE!
