# Библиотека .gitignore по нишам

> Используется на старте каждого проекта. Скопировать общий блок + блок для вашей ниши,
> сохранить как `.gitignore` в корне репозитория.
 

## Общий блок (для любого Python-проекта)

\`\`\`gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python

# Окружения
.venv/
venv/
env/
ENV/

# IDE / редакторы
.idea/
.vscode/
*.swp
*.swo
.DS_Store
Thumbs.db

# Тесты и покрытие
.pytest_cache/
.coverage
htmlcov/
.tox/

# Сборка / упаковка
*.egg-info/
build/
dist/

# Секреты (ВАЖНО)
.env
.env.local
*.pem
*.key
credentials.json
service_account.json
\`\`\`

---

## 1. Скрипты автоматизации

\`\`\`gitignore
# Логи
*.log
logs/

# Локальные входы/выходы (если большие — иначе оставить)
input/
output/

# Временные кеши обработки
.cache/
temp/
\`\`\`

---

## 2. Парсинг

\`\`\`gitignore
# Кеш HTML-страниц для отладки
cache/
*.html.cache

# Бинарные дампы payload
*.pkl
*.dump

# Прокси-листы / cookies
proxies.txt
cookies.txt

# Большие выгрузки
output/*.xlsx
output/*.csv
\`\`\`

---

## 3. Отчёты / data

\`\`\`gitignore
# Jupyter
.ipynb_checkpoints/
*.ipynb_meta

# Сырые / большие данные
data/raw/
data/processed/
*.parquet
*.feather

# Excel temp файлы
~$*.xlsx

# Графики (по желанию — иногда хранятся в репо)
plots/
*.png
\`\`\`

---

## 4. Боты

\`\`\`gitignore
# Сессии Telethon / aiogram
*.session
*.session-journal
sessions/

# Локальная БД (если SQLite используется как локальное хранилище)
*.sqlite3
*.db
data/db/

# Логи бота
bot.log
chat_dumps/
\`\`\`

---

## 5. Интеграции

\`\`\`gitignore
# Локальные конфиги маппинга (если содержат внутренние данные клиента)
config/local_*.yaml
config/*.local.json

# Логи webhook'ов
webhook_logs/
*.webhook.log

# Реальные API-ключи (даже временные)
*.token
api_keys/

# Дампы payload реальных лидов / событий
fixtures/real_*.json
\`\`\`

---

## Как добавить свои строки

После каждого реального проекта — пересмотрите .gitignore. Если что-то регулярно
случайно попадает в дифф — добавьте в библиотеку, в нужный раздел.

Раз в полгода — пересмотр: убрать строки, которые больше не нужны (старая IDE,
старая ОС, старая библиотека).

## Антипаттерны в .gitignore

- **Игнорировать `requirements.txt`** или `pyproject.toml` — это критично, не игнорируем.
- **Игнорировать `.env.example`** — нужен в репо как образец без значений.
- **Игнорировать всю папку `tests/`** — тесты в репо.
- **Не игнорировать `.env`** — гарантированно закоммитите секреты.
- **Игнорировать `output/` без обсуждения с клиентом** — иногда клиент хочет видеть пример результата в репо. Спросите.

---

## Шпаргалка: что делать, если уже закоммитил что-то лишнее

\`\`\`bash
# Файл случайно попал в дифф, но не запушили:
git restore --staged <file>

# Файл уже в индексе и зафиксирован коммитом, но не запушен:
git rm --cached <file>
git commit -m "Stop tracking <file>"

# Файл уже в публичном репо (внимание!):
# - если это секрет (.env, токен) - **отозвать и перевыпустить секрет**
# - удалить из истории через git-filter-repo или BFG Repo-Cleaner
# - принудительно запушить: git push --force-with-lease
\`\`\`

## Мои заметки
- Для csv_to_excel: input/, output/, ~$*.xlsx, *.log