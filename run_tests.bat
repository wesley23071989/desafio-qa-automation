@echo off
echo ========================================
echo    Desafio QA Automation - Accenture
echo           Ruby Version
echo ========================================
echo.

:menu
echo Escolha uma opcao:
echo 1. Instalar dependencias
echo 2. Executar todos os testes
echo 3. Executar apenas testes de API
echo 4. Executar apenas testes de Frontend
echo 5. Executar testes BDD (Cucumber)
echo 6. Executar testes de Smoke
echo 7. Gerar relatorio Allure
echo 8. Limpar relatorios
echo 0. Sair
echo.

set /p choice="Digite sua opcao (0-8): "

if "%choice%"=="1" goto install
if "%choice%"=="2" goto run_all
if "%choice%"=="3" goto run_api
if "%choice%"=="4" goto run_frontend
if "%choice%"=="5" goto run_bdd
if "%choice%"=="6" goto run_smoke
if "%choice%"=="7" goto allure_report
if "%choice%"=="8" goto clean_reports
if "%choice%"=="0" goto exit
goto menu

:install
echo.
echo Instalando dependencias...
bundle install
echo.
echo Dependencias instaladas com sucesso!
pause
goto menu

:run_all
echo.
echo Executando todos os testes...
bundle exec rspec spec/ --format documentation --color
bundle exec cucumber features/ --format pretty --color
echo.
echo Testes executados! Verifique os relatorios em reports/
pause
goto menu

:run_api
echo.
echo Executando testes de API...
bundle exec rspec spec/api/ --format documentation --color
echo.
echo Testes de API executados!
pause
goto menu

:run_frontend
echo.
echo Executando testes de Frontend...
bundle exec rspec spec/frontend/ --format documentation --color
echo.
echo Testes de Frontend executados!
pause
goto menu

:run_bdd
echo.
echo Executando testes BDD (Cucumber)...
bundle exec cucumber features/ --format pretty --color
echo.
echo Testes BDD executados!
pause
goto menu

:run_smoke
echo.
echo Executando testes de Smoke...
bundle exec rspec spec/ --tag smoke --format documentation --color
echo.
echo Testes de Smoke executados!
pause
goto menu

:allure_report
echo.
echo Gerando relatorio Allure...
allure serve reports/allure-results
echo.
echo Relatorio Allure gerado!
pause
goto menu

:clean_reports
echo.
echo Limpando relatorios...
if exist reports\allure-results rmdir /s /q reports\allure-results
if exist reports\html rmdir /s /q reports\html
mkdir reports\allure-results
mkdir reports\html
echo.
echo Relatorios limpos!
pause
goto menu

:exit
echo.
echo Saindo...
exit