@echo off
SET ROOT_DIR=mobile_app

echo Creating project structure for %ROOT_DIR%...

:: Create main directories
mkdir %ROOT_DIR%
mkdir %ROOT_DIR%\app
mkdir %ROOT_DIR%\app\services
mkdir %ROOT_DIR%\app\models
mkdir %ROOT_DIR%\app\viewmodels
mkdir %ROOT_DIR%\app\views
mkdir %ROOT_DIR%\tests
mkdir %ROOT_DIR%\tests\unit
mkdir %ROOT_DIR%\tests\integration
mkdir %ROOT_DIR%\assets
mkdir %ROOT_DIR%\assets\images
mkdir %ROOT_DIR%\assets\fonts

:: Initialize Python packages with __init__.py files
type NUL > %ROOT_DIR%\app\__init__.py
type NUL > %ROOT_DIR%\app\services\__init__.py
type NUL > %ROOT_DIR%\app\models\__init__.py
type NUL > %ROOT_DIR%\app\viewmodels\__init__.py
type NUL > %ROOT_DIR%\app\views\__init__.py
type NUL > %ROOT_DIR%\tests\__init__.py
type NUL > %ROOT_DIR%\tests\unit\__init__.py
type NUL > %ROOT_DIR%\tests\integration\__init__.py

:: Create core application files
type NUL > %ROOT_DIR%\app\main.py
type NUL > %ROOT_DIR%\app\services\api_client.py
type NUL > %ROOT_DIR%\app\services\auth_service.py
type NUL > %ROOT_DIR%\app\models\module.py
type NUL > %ROOT_DIR%\app\models\step.py
type NUL > %ROOT_DIR%\app\viewmodels\dashboard_vm.py
type NUL > %ROOT_DIR%\app\views\dashboard_screen.py
type NUL > %ROOT_DIR%\app\views\login_screen.py

:: Create configuration and test files
type NUL > %ROOT_DIR%\.env
type NUL > %ROOT_DIR%\buildozer.spec
type NUL > %ROOT_DIR%\requirements.txt
type NUL > %ROOT_DIR%\pytest.ini

:: Create initial test stubs
type NUL > %ROOT_DIR%\tests\unit\test_api_client.py
type NUL > %ROOT_DIR%\tests\unit\test_grading_logic.py
type NUL > %ROOT_DIR%\tests\integration\test_dashboard_flow.py

echo.
echo Structure created successfully.
echo.
echo Next steps for TDD:
echo 1. Define your API endpoints in .env
echo 2. Write your first failing test in tests/unit/test_api_client.py
echo 3. Run 'pytest' to verify the failure.
pause