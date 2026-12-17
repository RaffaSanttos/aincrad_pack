@echo off
setlocal
rem ==========================================================================
rem  Aincrad - sincroniza o modpack e abre o Minecraft Launcher oficial.
rem  Na outra maquina: copie este .bat e o packwiz-installer-bootstrap.jar,
rem  e troque PACK_URL pelo link do pack.toml no GitHub.
rem ==========================================================================

rem Pasta do jogo usada pela instalacao "Aincrad" no launcher.
set "INSTANCE=%USERPROFILE%\Games\Aincrad"

rem Onde esta o pack.toml. Por enquanto e o arquivo local; depois, o link do GitHub (raw).
set "PACK_URL=file:///D:/_Rafael/my_projects/mod/aincrad_pack/pack.toml"

rem Bootstrap do instalador do packwiz (fica na pasta tools, ao lado deste .bat).
set "BOOTSTRAP=%~dp0tools\packwiz-installer-bootstrap.jar"

if not exist "%BOOTSTRAP%" (
  echo Falta o arquivo: %BOOTSTRAP%
  echo Baixe em: https://github.com/packwiz/packwiz-installer-bootstrap/releases/latest
  echo e salve como tools\packwiz-installer-bootstrap.jar
  pause
  exit /b 1
)

if not exist "%INSTANCE%" mkdir "%INSTANCE%"
pushd "%INSTANCE%"
java -jar "%BOOTSTRAP%" "%PACK_URL%"
if errorlevel 1 (
  echo.
  echo A sincronizacao falhou. O jogo NAO foi aberto.
  popd
  pause
  exit /b 1
)
popd

start "" "shell:AppsFolder\Microsoft.4297127D64EC6_8wekyb3d8bbwe!Minecraft"
