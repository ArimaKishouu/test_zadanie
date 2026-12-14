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

Эти переменные действуют только в текущем окне терминала. В новом окне их нужно задать снова. PyCharm не получает переменные, заданные в терминале, при запуске тестов кнопкой **Run**.

Для запуска через PyCharm откройте **Run → Edit Configurations…**, выберите конфигурацию **pytest** и добавьте `TEST_USERNAME` и `TEST_PASSWORD` в поле **Environment variables**. Сохраните конфигурацию и запускайте тесты через неё. При запуске через правый клик PyCharm может создать новую временную конфигурацию без этих переменных.

Тесты открывают окно браузера. Результаты Allure сохраняются в `allure-results/`. Если Allure установлен, можно выполнить `allure open allure-report` Python-пакет `allure-pytest` уже указан в `requirements.txt`.
