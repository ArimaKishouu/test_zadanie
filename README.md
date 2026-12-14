# Тестовое задание (Python)

## Подготовка

Нужен Python 3.12 и доступ к интернету для установки пакетов и браузеров. Откройте терминал в папке проекта.

macOS / Linux:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m playwright install
```

Windows (PowerShell):

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install
```

В PyCharm выберите существующий интерпретатор проекта: `.venv/bin/python` на macOS/Linux или `.venv\Scripts\python.exe` на Windows. Если IDE показывает старый путь к Python, замените его в **Settings → Project → Python Interpreter**.

## Запуск

Тесты входят в демонстрационный сервис и требуют учётную запись. Передайте логин и пароль через переменные окружения `TEST_USERNAME` и `TEST_PASSWORD`. Пример для macOS/Linux:

```bash
export TEST_USERNAME="ваш_логин"
export TEST_PASSWORD="ваш_пароль"
python -m pytest
```

В PowerShell:

```powershell
$env:TEST_USERNAME = "ваш_логин"
$env:TEST_PASSWORD = "ваш_пароль"
python -m pytest
```

Тесты открывают окно браузера. Результаты Allure сохраняются в `allure-results/`. Для автоматического создания HTML-отчёта дополнительно установите [Allure Report CLI](https://allurereport.org/docs/install/); Python-пакет `allure-pytest` уже указан в `requirements.txt`.