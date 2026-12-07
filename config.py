import os

BOT_TOKEN = os.environ.get("BOT_TOKEN", "")
ANTHROPIC_API_KEY = os.environ.get("ANTHROPIC_API_KEY", "")
# Порядок фолбэка (по явному запросу пользователя): Anthropic -> OpenAI (ChatGPT)
# -> Gemini -> DeepSeek последним. Каждый провайдер включается только если для
# него задан ключ — отсутствующий ключ просто пропускается в цепочке, ничего
# не падает.
OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY", "")
OPENAI_MODEL = os.environ.get("OPENAI_MODEL", "gpt-5.1")
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY", "")
FALLBACK_LLM_MODEL = os.environ.get("FALLBACK_LLM_MODEL", "gemini-2.5-flash")
DEEPSEEK_API_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_MODEL = os.environ.get("DEEPSEEK_MODEL", "deepseek-chat")
# NVIDIA NIM (build.nvidia.com): OpenAI-совместимый API, ключ nvapi-...
NVIDIA_API_KEY = os.environ.get("NVIDIA_API_KEY", "")
NVIDIA_MODEL = os.environ.get("NVIDIA_MODEL", "meta/llama-3.3-70b-instruct")
# OpenRouter: один ключ ко многим моделям; openrouter/free сам выбирает бесплатную.
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_MODEL = os.environ.get("OPENROUTER_MODEL", "openrouter/free")
# xAI (Grok): OpenAI-совместимый API.
XAI_API_KEY = os.environ.get("XAI_API_KEY", "")
XAI_MODEL = os.environ.get("XAI_MODEL", "grok-3-mini")
# Groq: бесплатный тариф без карты, OpenAI-совместимый API (замена DeepSeek в фолбэке).
GROQ_API_KEY = os.environ.get("GROQ_API_KEY", "")
GROQ_MODEL = os.environ.get("GROQ_MODEL", "llama-3.3-70b-versatile")

# Модель для генерации контента. См. product-self-knowledge, если понадобится
# свериться с актуальным списком моделей перед деплоем.
LLM_MODEL = "claude-sonnet-5"

# Куда слать служебные уведомления владельцу (например, "все LLM-провайдеры
# недоступны"). Если не задан — берётся первый из UNLIMITED_USER_IDS.
OWNER_CHAT_ID = os.environ.get("OWNER_CHAT_ID", "").strip() or None

# Временные кнопки-рубильники: скрывают "📋 Разработать проект" (грантовый
# флоу) и/или "💼 Разработать бизнес-план" из стартовой клавиатуры и
# блокируют соответствующий agentflow:*. ИСПРАВЛЕНО (2026-09-23): владелец
# просил приостановить ТОЛЬКО бизнес-планы, грантовый флоу должен оставаться
# включённым — предыдущая версия по ошибке выключала оба. Включить бизнес-планы
# обратно: BIZPLAN_FLOW_ENABLED=true в .env/Render, либо поменять default ниже.
GRANT_FLOW_ENABLED = os.environ.get("GRANT_FLOW_ENABLED", "true").lower() == "true"
BIZPLAN_FLOW_ENABLED = os.environ.get("BIZPLAN_FLOW_ENABLED", "false").lower() == "true"

# Лимит бесплатных ПРОЕКТОВ (не документов — один проект может требовать
# несколько файлов формы донора, все они входят в одну "попытку"). Считает
# и применяет billing.py, вызывается из agent_router._paywall_or_consume в
# момент реального старта нового проекта (не при "Продолжить этот проект").
# Пока ENFORCE_FULL_VERSION_LIMIT=false — лимит не блокирует никого (этап
# свободного тестирования). Включить: ENFORCE_FULL_VERSION_LIMIT=true.
FULL_VERSION_LIMIT = int(os.environ.get("FULL_VERSION_LIMIT", "2"))
ENFORCE_FULL_VERSION_LIMIT = os.environ.get("ENFORCE_FULL_VERSION_LIMIT", "true").lower() == "true"

# ID пользователей Telegram, для которых лимит бесплатных версий (выше) не
# применяется даже когда ENFORCE_FULL_VERSION_LIMIT=true — например, владелец
# бота во время тестирования/итерации.
# Список через запятую в .env: UNLIMITED_USER_IDS=506123531,111222333
UNLIMITED_USER_IDS = {
    int(uid.strip())
    for uid in os.environ.get("UNLIMITED_USER_IDS", "").split(",")
    if uid.strip().isdigit()
}

# --- Платежи (монетизация проектов сверх бесплатного лимита) -------------
# Telegram Stars "из коробки" (не требует внешнего платёжного провайдера) —
# живой путь: agent_router._paywall_or_consume -> payments.send_project_invoice
# -> handlers/payments_handlers.py (pre_checkout/successful_payment) ->
# billing.add_paid_credit -> agent_router.resume_after_payment (продолжает
# именно то действие, на котором пользователь упёрся в лимит).
# Чтобы включить на проде (Render -> Environment):
#   1. PAYMENT_ENABLED=true
#   2. ENFORCE_FULL_VERSION_LIMIT=true (без этого флага лимит не блокирует)
#   3. PROVIDER_TOKEN оставить пустым — оплата пойдёт через Telegram Stars
#      (currency=XTR, не требует /mybots -> Payments provider). Непустой
#      токен переключает на классического провайдера (карты и т.п.).
#   4. При необходимости — PAID_VERSION_PRICE_XTR (цена в Stars).
PAYMENT_ENABLED = os.environ.get("PAYMENT_ENABLED", "false").lower() == "true"
PROVIDER_TOKEN = os.environ.get("PROVIDER_TOKEN", "")
# ~150 Stars ≈ $3 по широко используемому ориентиру ~$0.02/Star (курс
# Telegram по бандлам плавает — если это принципиально, свериться в
# @BotFather -> Payments перед стартом продаж). По грубой прикидке из чата
# ($1.5-4 расход на Anthropic за сложный многофайловый проект) $3 — ближе к
# окупаемости, чем прежние $1, но всё ещё не гарантированный запас.
PAID_VERSION_PRICE_XTR = int(os.environ.get("PAID_VERSION_PRICE_XTR", "150"))

# --- Бесплатный тест бота: раздельные лимиты по ресурсам (25.09.2026) -----
# Владелец: идеи проекта — всегда бесплатно (не ресурс вообще, см.
# llm.generate_ideas, ничем не гейтится). Отдельно:
#   - скачивание ОФИЦИАЛЬНОГО шаблона донора — N раз бесплатно, дальше платно.
#     Списывается ТОЛЬКО после успешного скачивания (agent_engine.py) — чтобы
#     не брать деньги за то, что донор не отдал (антибот, 404 и т.п.).
#   - сборка итогового документа В ФАЙЛ шаблона донора (не текст в чате) —
#     платно с первого раза (FREE_FILE_EXPORTS=0 по умолчанию), независимо
#     от лимита на количество проектов выше: бесплатно — готовый ТЕКСТ
#     заявки в чате, файл по форме донора — отдельная платная услуга.
# Оба, как и ENFORCE_FULL_VERSION_LIMIT, по умолчанию НЕ блокируют — этап
# тестирования; включать явно через ENFORCE_*.
FREE_TEMPLATE_DOWNLOADS = int(os.environ.get("FREE_TEMPLATE_DOWNLOADS", "1"))
ENFORCE_TEMPLATE_DOWNLOAD_LIMIT = os.environ.get("ENFORCE_TEMPLATE_DOWNLOAD_LIMIT", "false").lower() == "true"
# Цена НИЖЕ, чем за проект/экспорт — скачивание шаблона на порядок дешевле в
# ресурсах бота, чем сборка документа. Не привязана к конкретной сумме в
# сомах владельцем — стартовое значение, свериться перед стартом продаж.
PAID_TEMPLATE_DOWNLOAD_PRICE_XTR = int(os.environ.get("PAID_TEMPLATE_DOWNLOAD_PRICE_XTR", "50"))

# 06.10.2026 (владелец): в квоту «2 проекта и 3 бюджета бесплатно» входит и файл
# Word/Excel; сверх квоты — платно (проект 200 сом, бюджет 90 сом), текст в
# чате всегда бесплатно. Ограничение действует только при PAYMENT_ENABLED=true
# (иначе заплатить нечем — см. billing._resource_limits).
FREE_FILE_EXPORTS = int(os.environ.get("FREE_FILE_EXPORTS", "0"))
ENFORCE_FILE_EXPORT_PAYMENT = os.environ.get("ENFORCE_FILE_EXPORT_PAYMENT", "true").lower() == "true"
PROJECT_FILE_PRICE_KGS = int(os.environ.get("PROJECT_FILE_PRICE_KGS", "200"))
# Озвучено владельцем как "200 сом за проект". Курс сом/Stars не зафиксирован
# нигде в проекте — переведено по тому же ориентиру, что и PAID_VERSION_PRICE_XTR
# (~$0.02/Star): 200 сом ≈ $2.3 при ~87 сом/$ (ОРИЕНТИРОВОЧНО, свериться перед
# стартом продаж) ≈ 115 Stars.
PAID_FILE_EXPORT_PRICE_XTR = int(os.environ.get("PAID_FILE_EXPORT_PRICE_XTR", "115"))

# --- Хранилище FSM --------------------------------------------------------
# Если задан REDIS_URL — состояния переживают рестарт процесса (важно для
# продакшена: без этого любой деплой/краш обнуляет все незавершённые
# диалоги пользователей). Если не задан — используется MemoryStorage,
# как раньше (ок для локальной разработки).
REDIS_URL = os.environ.get("REDIS_URL", "")

# --- Красные флаги и антиИИ-стиль ----------------------------------------
# Максимум автоматических циклов "нашли красные флаги -> сам исправил" перед
# тем, как всё равно показать документ пользователю (чтобы не зациклиться
# и не сжигать бюджет на LLM-вызовы бесконечно).
RED_FLAG_AUTOFIX_ATTEMPTS = int(os.environ.get("RED_FLAG_AUTOFIX_ATTEMPTS", "1"))

# --- Бюджет в файле (кнопка «Составить бюджет», 06.10.2026) ----------------
# Владелец: ПЕРВЫЙ бюджет в файле (Excel/Word/PDF донора или отдельный Word)
# бесплатно, со второго — за доплату ~90 сом (ТЕСТОВЫЙ РЕЖИМ, цена может
# измениться). Текст бюджета в чате всегда бесплатно. 90 сом ≈ $1.03 при ~87.5
# сом/$; по тому же ориентиру, что и остальные цены (~115 Stars за 200 сом) ≈ 52
# Stars. Свериться перед стартом продаж. Платёж реально берётся только при
# PAYMENT_ENABLED=true — иначе второй файл заблокировать нечем (см. billing).
FREE_BUDGET_EXPORTS = int(os.environ.get("FREE_BUDGET_EXPORTS", "0"))
ENFORCE_BUDGET_EXPORT_PAYMENT = os.environ.get("ENFORCE_BUDGET_EXPORT_PAYMENT", "true").lower() == "true"
PAID_BUDGET_EXPORT_PRICE_XTR = int(os.environ.get("PAID_BUDGET_EXPORT_PRICE_XTR", "52"))
BUDGET_EXPORT_PRICE_KGS = int(os.environ.get("BUDGET_EXPORT_PRICE_KGS", "200"))

# --- Способ оплаты (06.10.2026) -------------------------------------------
# "receipt" — как в c4faq_bot: пользователь переводит сомы по реквизитам и
# присылает скрин чека, бот пересылает его владельцу (OWNER_CHAT_ID), владелец
# подтверждает кнопкой — и кредит начисляется. "stars" — старый путь через
# Telegram Stars. В обоих режимах нужно PAYMENT_ENABLED=true.
PAYMENT_MODE = os.environ.get("PAYMENT_MODE", "receipt").strip().lower()
# Текст с реквизитами (номер карты/кошелька) — задаётся в Render Environment,
# в коде не хранится. Переносы строк в значении переменной — как \n.
PAYMENT_REQUISITES = os.environ.get("PAYMENT_REQUISITES", "").replace("\\n", "\n").strip()
PAID_TEMPLATE_DOWNLOAD_PRICE_KGS = int(os.environ.get("PAID_TEMPLATE_DOWNLOAD_PRICE_KGS", "40"))

# --- Схема 21.10.2026 (решение владельца) -----------------------------------
# Разработка: 2 проекта и 2 бюджета (кнопка «Составить бюджет» считается
# отдельно) бесплатно текстом, дальше платно — 200 сом (Кыргызстан) или $2
# (другие страны ЦА) за проект и за бюджет. ПЕРЕНОС в шаблон донора (Word/
# Excel) — отдельная платная услуга по той же цене, предлагается в конце
# каждой разработки (FREE_FILE_EXPORTS=0, FREE_BUDGET_EXPORTS=0). Покупателям
# книги (приходят из @c4faq_bot по ссылке t.me/fund4_bot?start=book) первые
# BOOK_FREE_TRANSFERS переносов проекта в шаблон донора бесплатны.
# Все ограничения действуют только при PAYMENT_ENABLED=true (иначе платить нечем).
ENFORCE_FULL_VERSION_LIMIT = ENFORCE_FULL_VERSION_LIMIT and PAYMENT_ENABLED
FREE_BUDGET_DEVS = int(os.environ.get("FREE_BUDGET_DEVS", "2"))
ENFORCE_BUDGET_DEV_LIMIT = os.environ.get("ENFORCE_BUDGET_DEV_LIMIT", "true").lower() == "true"
PROJECT_DEV_PRICE_KGS = int(os.environ.get("PROJECT_DEV_PRICE_KGS", "200"))
BUDGET_DEV_PRICE_KGS = int(os.environ.get("BUDGET_DEV_PRICE_KGS", "200"))
PRICE_USD = int(os.environ.get("PRICE_USD", "2"))
PAID_BUDGET_DEV_PRICE_XTR = int(os.environ.get("PAID_BUDGET_DEV_PRICE_XTR", "115"))
BOOK_FREE_TRANSFERS = int(os.environ.get("BOOK_FREE_TRANSFERS", "2"))

# --- Платежи по конкурсам (28.10.2026, решение владельца) --------------------
# Новая схема: первые 2 РАЗНЫХ конкурса финансирования (не обнуляются) —
# бесплатно (под каждым до 5 разработок проекта), с 3-го конкурса — платный
# доступ (500 сом), затем разработка (200 сом за проект).
# Конкурс идентифицируется по названию + полному домену (не просто донор).
# Не обнуляется в отличие от /code (но платные тарифы Fundan обходят лимит).
FREE_CONTESTS = int(os.environ.get("FREE_CONTESTS", "2"))
ENFORCE_PAID_CONTEST_ACCESS = os.environ.get("ENFORCE_PAID_CONTEST_ACCESS", "true").lower() == "true"
PAID_CONTEST_ACCESS_PRICE_KGS = int(os.environ.get("PAID_CONTEST_ACCESS_PRICE_KGS", "500"))
# 500 сом ≈ $5.7 при ~87.5 сом/$; по ориентиру (~115 Stars за 200 сом) ≈ 287 Stars.
PAID_CONTEST_ACCESS_PRICE_XTR = int(os.environ.get("PAID_CONTEST_ACCESS_PRICE_XTR", "287"))

# Квота разработок под одним конкурсом (дополнительные платные)
PROJECTS_PER_CONTEST_FREE = int(os.environ.get("PROJECTS_PER_CONTEST_FREE", "5"))
