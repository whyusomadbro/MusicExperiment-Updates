import ast, hashlib, json, os, re, zipfile
from pathlib import Path

# Only presentation strings are translated. Navigation keys, SQL, file paths,
# job state and application data remain in their original representation.
PAIRS = """Главная|Home
Обработка|Processing
Библиотека|Library
AI Изображения|AI Images
Конвертер|Converter
Генератор|Generator
История|History
Пресеты|Presets
Настройки|Settings
Статистика|Statistics
Оформление|Appearance
Светлая тема|Light theme
Тёмная тема включена|Dark theme enabled
Светлая тема включена|Light theme enabled
Тема GTA VI|GTA VI theme
Тема GTA VI включена|GTA VI theme enabled
Vice Glass · закат и полупрозрачные панели|Vice Glass · sunset and translucent panels
Обои приложения|Application wallpaper
Предпросмотр обоев|Wallpaper preview
Выбрать обои|Choose wallpaper
Удалить обои|Remove wallpaper
Затемнение фона|Background dimming
Экран приветствия|Welcome screen
В соответствии с темой|Match theme
Случайная заставка|Random intro
Без заставки|No intro
Заставка не зависит от оформления приложения.|The intro is independent of the application theme.
Показывать полезные советы при запуске|Show helpful tips on startup
Предпросмотр заставки|Preview intro
Система|System
Анимации интерфейса|Interface animations
Параллельных задач (1–4)|Parallel tasks (1–4)
Папка результатов|Output folder
Папка результата|Output folder
Выбрать папку|Choose folder
Открыть результаты|Open results
Резервная копия|Backup
Копия|Backup
Сохранены база и настройки. Аудиофайлы не включены.|Database and settings saved. Audio files are not included.
О программе|About
Создатель программы: Ahster|Created by Ahster
  Создатель: Ahster|  Created by Ahster
Обновление приложения|Application update
Проверка обновлений доступна|Update check available
Установлена|Installed
На сервере|On server
Проверять при запуске|Check on startup
Проверять обновления при запуске|Check for updates on startup
Проверка GitHub выполняется в фоне. Ручная установка ZIP сохранена.|GitHub is checked in the background. Manual ZIP installation remains available.
Скачать и установить|Download and install
Что нового|What's new
Что нового в 6.3.6|What's new in 6.3.6
Проверить обновления|Check for updates
Доступно обновление!|Update available!
Доступно обновление. Пожалуйста, обновитесь.|An update is available. Please update.
Пожалуйста, обновите приложение до последней версии.|Please update to the latest version.
Новая версия|New version
Позже|Later
Обновить сейчас|Update now
Проверка GitHub…|Checking GitHub…
Установлена последняя версия|The latest version is installed
Доступна версия |Version available: 
Скачивание версии |Downloading version 
Ошибка обновления: |Update error: 
Ошибка обновления|Update error
SHA-256 проверена. Архив готов к установке.|SHA-256 verified. Package is ready to install.
Описание изменений отсутствует|No release notes available
Выбрать новую версию|Choose new version
Готовый EXE — быстрая замена; ZIP — автоматическая сборка.|EXE — quick replacement; ZIP — automatic build.
Обновление доступно только в собранной Windows-версии EXE|Updates are available only in the packaged Windows EXE
Сначала завершите или отмените все задачи|Complete or cancel all tasks first
Выбран текущий EXE|The current EXE was selected
Выберите MusicExperiment.exe или ZIP новой сборки|Select MusicExperiment.exe or a new build ZIP
Архитектура EXE не совпадает|EXE architecture does not match
В сборке отсутствует MEUpdater.exe|MEUpdater.exe is missing from the build
Некорректная версия на сервере|Invalid server version
Некорректная конфигурация сервера|Invalid server configuration
Онлайн-обновления отключены на сервере|Online updates are disabled on the server
Неподдерживаемая платформа|Unsupported platform
Нет списка платформ в конфигурации|No platform list in the configuration
Нет обновления для этой платформы|No update for this platform
Некорректный формат SHA-256: требуется 64 шестнадцатеричных символа|Invalid SHA-256: expected 64 hexadecimal characters
Недопустимая ссылка GitHub Releases для версии |Invalid GitHub Releases URL for version 
 и платформы | and platform 
Слишком большой файл конфигурации|Configuration file is too large
Слишком большой архив|Archive is too large
SHA-256 не совпадает. Установка отменена.|SHA-256 mismatch. Installation cancelled.
Повреждённый архив|Corrupted archive
Запуск приложения…|Starting application…
Подготовка интерфейса…|Preparing interface…
Готово|Done
Закрыть|Close
Свернуть|Minimize
Развернуть / восстановить|Maximize / restore
Отмена|Cancel
Отменить|Cancel
Сохранить|Save
Назад|Back
Далее|Next
Пропустить|Skip
Понятно|Got it
Ошибка|Error
Удаление|Delete
Удалить|Delete
Переименовать|Rename
Переименовать · F2|Rename · F2
Переименовать файл|Rename file
Новое название|New name
Формат файла останется прежним|File format will remain unchanged
Файл|File
Файл не найден|File not found
Файл недоступен|File unavailable
● Файл доступен|● File available
● Файл не найден|● File not found
Выберите файл|Select a file
Выберите один готовый файл|Select one completed file
Выберите один файл для переименования|Select one file to rename
Недопустимое имя файла|Invalid file name
Файл с таким именем уже существует|A file with that name already exists
Файл расписания уже существует|Schedule file already exists
Это исходный файл|This is the original file
Нет активных задач|No active tasks
Ничего не воспроизводится|Nothing playing
Повтор|Replay
Аудиовизуализатор|Audio visualizer
Звуковая волна L/R|Waveform L/R
Вспышки эксперимента|Experiment bursts
Спектр|Spectrum
Весь трек|Entire track
10 сек.|10 sec.
2 сек.|2 sec.
Включить звук|Unmute
Выключить звук|Mute
Выберите трек|Select a track
Чтение аудиоданных…|Reading audio data…
Не удалось декодировать аудио|Could not decode audio
Визуализация доступна для треков до 30 минут|Visualization is available for tracks up to 30 minutes
Нет сохранённого расписания колебаний|No saved oscillation schedule
Пуск / пауза|Play / pause
Стоп|Stop
На весь экран|Full screen
Добавить песни|Add songs
+ Добавить песни|+ Add songs
+ Добавить|+ Add
Добавить файлы|Add files
Выбрать все|Select all
Снять выделение|Clear selection
Выбрано: |Selected: 
Выбрано записей: |Selected records: 
Убрать из очереди|Remove from queue
Начать обработку|Start processing
Добавить задания|Add tasks
Добавить задания и запустить|Add tasks and start
Обработать|Process
Обработать заново|Process again
Основные настройки|Main settings
Случайные варианты|Random variants
Колебания|Oscillations
Эксперимент 1 — обычные колебания|Experiment 1 — regular oscillations
Эксперимент 2 — семь тембров|Experiment 2 — seven timbres
Темп|Tempo
Тон|Pitch
Эксперимент|Experiment
Темп 1, %|Tempo 1, %
Темп 2, %|Tempo 2, %
Тон, −3…+3|Pitch, −3…+3
Темп от|Min tempo
Темп до|Max tempo
Тон от|Min pitch
Тон до|Max pitch
v2 мин %|v2 min %
v2 макс %|v2 max %
Музыка %|Music %
Вспышка от, с|Min burst, s
Вспышка до, с|Max burst, s
Пауза до, с|Max pause, s
Темп / тон|Tempo / pitch
Задачи|Tasks
Очередь|Queue
Очередь обработки · |Processing queue · 
Отменить выбранные|Cancel selected
↑ Вверх|↑ Up
↓ Вниз|↓ Down
В работе|Running
Ожидает|Waiting
Отменено|Cancelled
Обработка завершена|Processing complete
Ошибок обработки: |Processing errors: 
Готово версий: |Versions completed: 
 · Ошибок: | · Errors: 
 · Отменено: | · Cancelled: 
  ·  Осталось ≈ |  ·  Remaining ≈ 
  ·  В работе |  ·  Running 
Готовые файлы сохранены|Output files saved
Подробности доступны в истории|Details are available in history
Сначала завершите задачи|Complete tasks first
Заверши или отмени задачи перед выходом.|Complete or cancel tasks before exiting.
Завершите текущие операции|Complete current operations
Завершите текущие операции перед переименованием|Complete current operations before renaming
Импорт аудио|Import audio
Аудиофайлы готовы к обработке|Audio files ready for processing
Неподдерживаемый аудиофайл|Unsupported audio file
Добавлено файлов: |Files added: 
Не удалось добавить:|Could not add:
Из библиотеки|From library
Песня|Song
Песни|Songs
Версии|Versions
Готовые версии|Completed versions
Готовых версий: |Completed versions: 
История песни|Song history
▶ Оригинал|▶ Original
▶ Версия|▶ Version
Посмотреть|View
Прослушать|Play
Новая|New
Обработана|Processed
Прослушана|Played
Одобрена|Approved
Выбери статус|Choose status
Только из библиотеки|Library only
Обновить список|Refresh list
Поиск по песне…|Search songs…
Найти песню…|Find song…
Поиск готовых песен…|Search completed songs…
По дате|By date
По названию|By name
По темпу|By tempo
По эксперименту|By experiment
Дата|Date
Эксп.|Exp.
Статус|Status
Заметка|Note
Комментарий|Comment
Название|Name
Параметры|Parameters
Пресет|Preset
Сохранить текущие настройки|Save current settings
Применить|Apply
Удалить пресет?|Delete preset?
Избранное|Favorites
Архив|Archive
В архив|Archive
Все версии в архив|Archive all versions
Вернуть в библиотеку|Restore to library
Нет готовых версий для переноса|No completed versions to move
Перенесено версий: |Versions moved: 
 · В архиве: | · Archived: 
 · Версий: | · Versions: 
Удалить песни|Delete songs
Удалить записи|Delete records
Только записи|Records only
Вместе с файлами|Including files
Исходные песни останутся. При удалении только записи готовые MP3 сохраняются.|Original songs remain. Deleting records only preserves completed MP3 files.
Оригиналы, готовые файлы и история сохранятся. Песни можно добавить повторно.|Originals, output files and history are preserved. Songs can be added again.
Переименовать версию|Rename version
Музыка|Music
YouTube-загрузки|YouTube downloads
Видео YouTube|YouTube video
Видео|Video
Ссылка на видео YouTube|YouTube video URL
Вставьте HTTPS-ссылку на YouTube|Enter an HTTPS YouTube URL
Вставьте ссылку YouTube|Enter a YouTube URL
Вставьте ссылку на собственное или разрешённое видео|Enter a URL for your own or authorized video
Вставить|Paste
Получить информацию|Get information
Получение информации…|Fetching information…
Не удалось получить название видео: тайм-аут|Could not fetch video title: timeout
Подготовка YouTube: установка или обновление Deno…|Preparing YouTube: installing or updating Deno…
Установите Deno 2.3 или новее|Install Deno 2.3 or later
Установить новый yt-dlp|Install new yt-dlp
Обновить yt-dlp|Update yt-dlp
Обновление yt-dlp…|Updating yt-dlp…
Выберите официальный автономный yt-dlp|Select the official standalone yt-dlp
Внешний yt-dlp установлен|External yt-dlp installed
Скачать|Download
Загрузка: |Downloading: 
Загрузка |Downloading 
Загрузка прервана|Download cancelled
Не найден готовый медиафайл|Output media file not found
Добавить аудио в библиотеку|Add audio to library
Выберите скачанный файл|Select a downloaded file
Поиск по названию видео, каналу или ссылке…|Search by video title, channel or URL…
Конвертация|Conversion
Сжатие|Compression
Слабое сжатие · ~20%|Low compression · ~20%
Адаптивное сжатие · ~40%|Adaptive compression · ~40%
Сильное сжатие · ~70%|High compression · ~70%
Ручная настройка %|Custom percentage
 % уменьшения| % reduction
Начать сжатие|Start compression
Конвертировать в |Convert to 
Конвертировать в MP3|Convert to MP3
Битрейт MP3, кбит/с|MP3 bitrate, kbps
Частота дискретизации, Гц|Sample rate, Hz
Разрядность PCM, бит|PCM bit depth
Перетащи аудио или видео сюда|Drop audio or video here
Выберите файлы|Select files
Выберите файлы для расчёта|Select files to estimate size
Для сжатия выберите только MP3|Select only MP3 files for compression
 · Расчёт размера…| · Estimating size…
Исходный объём: |Original size: 
 МБ · Ожидается: | MB · Estimated: 
 МБ · Изменение размера: | MB · Size change: 
Не удалось уложиться в заданный размер MP3|Could not reach target MP3 size
Результат не меньше оригинала. Выберите меньший битрейт.|Output is not smaller than the original. Select a lower bitrate.
Некорректная длительность|Invalid duration
Заданный размер слишком мал для этой длительности|Target size is too small for this duration
История операций|Operation history
Удалить из истории|Remove from history
Убрать выбранные записи из истории? Файлы останутся.|Remove selected history entries? Files will be kept.
История пока пуста|History is empty
Папка|Folder
Открыть папку|Open folder
Открыть папку загрузок|Open downloads folder
Все файлы (*)|All files (*)
Здесь появится обложка|Cover image will appear here
Запуск локального AI…|Starting local AI…
Проверка и подготовка локального AI…|Checking and preparing local AI…
Опишите обложку (можно на английском)…|Describe the cover image…
Сгенерировать|Generate
Генерация|Generation
Генерация…|Generating…
Локальный движок ComfyUI · SDXL|Local ComfyUI engine · SDXL
Движок и параметры|Engine and parameters
Имя SDXL checkpoint|SDXL checkpoint name
Шаги|Steps
Обложка · PNG · 1024 × 1024|Cover · PNG · 1024 × 1024
Название обложки|Cover name
Удаление обложек|Delete covers
Не удалось переместить в корзину|Could not move to trash
Готово · сохранено в Загрузки|Done · saved to Downloads
Обложек: |Covers: 
Обложка удалена|Cover deleted
PNG сохранён; история: |PNG saved; history: 
Загрузка ComfyUI…|Downloading ComfyUI…
Создание окружения Python…|Creating Python environment…
Установка PyTorch и зависимостей…|Installing PyTorch and dependencies…
Восстановление зависимости requests…|Repairing requests dependency…
Не найден Python 3.12/3.13, необходимый для локального AI. Установите Python и повторите.|Python 3.12/3.13 is required for local AI. Install Python and retry.
Для установки AI требуется не менее 15 ГБ свободного места|At least 15 GB of free space is required for AI setup
Недостаточно места для SDXL (нужно около 7 ГБ)|Not enough space for SDXL (about 7 GB required)
Контрольная сумма модели не совпадает|Model checksum mismatch
ComfyUI: ошибка генерации. Проверьте журнал движка.|ComfyUI generation failed. Check the engine log.
ComfyUI не вернул изображение|ComfyUI returned no image
Движок вернул не PNG 1024 × 1024|Engine did not return a 1024 × 1024 PNG
Превышено время ожидания ComfyUI (30 минут)|ComfyUI timeout (30 minutes)
Модель не найдена в ComfyUI: |Model not found in ComfyUI: 
AI не ответил. Журнал: |AI did not respond. Log: 
AI не запустился. Журнал: |AI failed to start. Log: 
Установка AI не завершилась. Журнал: |AI setup failed. Log: 
Некорректный архив AI|Invalid AI archive
Слишком большой файл изображения|Image file is too large
Не удалось открыть изображение|Could not open image
Не удалось сохранить обои|Could not save wallpaper
Введите секретный ключ Base32|Enter Base32 secret key
Название аккаунта|Account name
Секретный ключ Base32|Base32 secret key
Секретный ключ|Secret key
Добавить аккаунт|Add account
Аккаунт|Account
Локальная генерация кодов|Local code generation
Следующий код через|Next code in
Следующий код |Next code 
 через | in 
Некорректный ключ Base32|Invalid Base32 key
Введите корректный ключ Base32|Enter a valid Base32 key
Пустой ключ|Empty key
Системное защищённое хранилище недоступно|System secure storage unavailable
Хранилище недоступно: |Secure storage unavailable: 
Скопировано|Copied
Копировать |Copy 
Скопировать всё|Copy all
Имя и фамилия|First and last name
Британские имена|British names
Мужское|Male
Женское|Female
Любое|Any
Сгенерировать имя|Generate name
Генератор паролей|Password generator
Настраиваемая сложность|Custom complexity
Длина пароля|Password length
Заглавные буквы|Uppercase letters
Цифры|Digits
Специальные символы|Special characters
Сгенерировать пароль|Generate password
Сгенерировать всё|Generate all
Генератор адресов UK|UK address generator
OpenStreetMap · адреса UK|OpenStreetMap · UK addresses
Подключение OpenStreetMap…|Connecting to OpenStreetMap…
Сгенерировать адрес|Generate address
Загрузить базу UK|Download UK database
Адресная база пока не загружена.|Address database is not loaded.
База ещё не готова. Подключите интернет и повторите загрузку.|Database is not ready. Connect to the internet and retry.
База исчерпана. Повторы отключены.|Database exhausted. Duplicates are disabled.
Новых адресов нет. Пополняем базу…|No new addresses. Updating database…
Адресов в локальной базе: |Addresses in local database: 
Источник не вернул улицы|Source returned no streets
Ошибка загрузки: |Download error: 
7 дней|7 days
30 дней|30 days
Всё время|All time
Скачано с YouTube|Downloaded from YouTube
Обработано треков|Tracks processed
Уникальные оригиналы|Unique originals
Создано версий|Versions created
Все темпы|All tempos
AI-изображения|AI images
Обложки 1024 × 1024|1024 × 1024 covers
Конвертации|Conversions
Аудио и видео|Audio and video
Сжато файлов|Files compressed
Экономия места|Space saved
Активность|Activity
Обработка · розовый     YouTube · фиолетовый     AI · голубой|Processing · pink     YouTube · purple     AI · blue
Музыкальные эксперименты|Music experiments
Состояние системы|System status
Подключена|Connected
Популярные настройки|Popular settings
Количество|Count
Объём файлов|File size
Популярные темпы: |Popular tempos: 
Размер музыкальной библиотеки|Music library size
Длительность YouTube|YouTube duration
Объём загрузок|Download size
Экономия при сжатии (известная)|Compression savings (known)
Среднее время AI (с подготовкой)|Average AI time (including setup)
Запущен|Running
Не запущен|Not running
Доступен|Available
Не найден|Not found
Встроенный / не проверен|Built-in / unchecked
Экспорт|Export
Оригиналы: Originals · История: history.sqlite3|Originals: Originals · History: history.sqlite3
Индикатор обновления|Update indicator
Пульсирующий индикатор возле настроек напоминает о новой версии.|The pulsing indicator next to Settings announces a new version.
Автоматическая проверка|Automatic check
Проверка GitHub после заставки без устаревшего кеша.|GitHub is checked after the intro without stale cache.
Что нового до установки|Release notes before installation
Список изменений с сервера, сравнение версий и кнопки обновления.|Server release notes, version comparison and update buttons.
Перетаскивай песни прямо в приложение.|Drag songs directly into the app.
Сравнивай оригинал и результат кнопкой A/B.|Compare the original and output with A/B.
Сохраняй любимые настройки в пресетах.|Save your favorite settings as presets.
Выбирай несколько песен одновременно.|Select multiple songs at once.
Меняй заставку независимо от темы.|Change the intro independently of the theme.
Каждая обработка создаёт новые колебания.|Every processing run creates new oscillations.
Темп 97% слегка замедляет музыку.|A 97% tempo slows the music slightly.
Попробуй понизить тон на один полутон.|Try lowering pitch by one semitone.
Эксперимент 2 использует семь тембров.|Experiment 2 uses seven timbres.
Выбирай нужные тембры в настройках колебаний.|Select timbres in oscillation settings.
Случайные варианты помогают найти новый звук.|Random variations help discover new sounds.
Проверь результат в истории обработок.|Check the result in processing history.
Добавляй удачные версии в избранное.|Add successful versions to favorites.
Оригинал можно прослушать в библиотеке.|Play the original from the library.
Кнопка «Повтор» запускает песню сначала.|Replay restarts the song.
Настрой папку для готовых версий.|Choose an output folder.
Меняй затемнение обоев для удобства.|Adjust wallpaper dimming for readability.
Отключай анимации в настройках системы.|Disable animations in system settings.
Выбирай все песни одной кнопкой.|Select all songs with one button.
Снимай выделение перед новым выбором.|Clear selection before selecting again.
Убирай песни из очереди без удаления оригиналов.|Remove songs from the queue without deleting originals.
Сравнивай разные темпы одной песни.|Compare different tempos of the same song.
Регулируй длительность вспышек колебаний.|Adjust oscillation burst duration.
Настраивай паузы между вспышками.|Adjust pauses between bursts.
Добавляй заметки к удачным обработкам.|Add notes to successful runs.
Экспортируй историю в CSV или Excel.|Export history to CSV or Excel.
Делай резервные копии настроек и истории.|Back up settings and history.
Меняй число параллельных задач в настройках.|Change the number of parallel tasks in settings.
Открой папку результатов прямо из приложения.|Open the output folder directly from the app.
Используй поиск, чтобы найти песню в библиотеке.|Use search to find a song in the library.
Расположение докбара|Dockbar position
Докбар справа|Dockbar on the right
Язык приложения|Application language
Язык изменится при следующем запуске.|Language changes on the next launch.
Интерфейс|Interface
 МБ| MB
 ГБ| GB
 сек.| sec.
 мин| min
 ч | h 
 полутон · Эксперимент | semitone · Experiment 
Ошибка: |Error: 
Не найден |Not found: 
Не файл|Not a file
Недопустимый путь|Invalid path
Старая версия|Old version
Сохранённые|Saved
Проверка безопасности не отключена.|Security check is not disabled.
Удалить выбранные (|Delete selected (
Удалить выбранные записи (|Delete selected records (
Удалить из библиотеки выбранные песни (|Remove selected songs from library (
Удалить обложки (|Delete covers (
Оформление интерфейса|Interface appearance"""
TRANSLATIONS = dict(line.split('|',1) for line in PAIRS.splitlines())
TRANSLATIONS.update(dict(line.split('|',1) for line in """Автоматическая установка Deno не удалась. Проверьте подключение к интернету и доступность winget / Homebrew.|Automatic Deno installation failed. Check your internet connection and availability of winget / Homebrew.
История до 6.2.1: дата по файлу, если запись не содержит даты; удалённые файлы без даты учитываются только за всё время.|History before 6.2.1: the file date is used if no record date is available; deleted files without dates count only toward all-time totals.
При первой генерации движок и стандартная модель устанавливаются автоматически. Требуется интернет и свободное место. Последующие запуски локальные.|The engine and default model are installed automatically on first generation. Internet access and free space are required. Later runs are local.
Сначала установите официальный автономный yt-dlp через кнопку рядом. Встроенный обновляется вместе с приложением.|Install the official standalone yt-dlp using the adjacent button. The bundled copy updates with the application.
Установить выбранный исполняемый файл? Используйте только официальный релиз yt-dlp из доверенного источника.|Install the selected executable? Use only an official yt-dlp release from a trusted source.
Порт 8188 занят другим ComfyUI без SDXL. Закройте его и повторите.|Port 8188 is occupied by another ComfyUI instance without SDXL. Close it and retry.
Для автоматической установки выберите стандартную модель SDXL: |For automatic setup, select the standard SDXL model: 
Файл сохранён, ошибка записи истории/библиотеки: |File saved, but writing history/library failed: 
Не удалось определить длительность: |Could not determine duration: 
. Установите FFmpeg / FFprobe и проверьте PATH.|. Install FFmpeg / FFprobe and check PATH.
Перетащи сюда новую версию EXE / ZIP или нажми для выбора|Drop a new EXE / ZIP here or click to select
Перетащи аудиофайлы сюда из Проводника Windows или нажми «Добавить»|Drop audio files here from Windows Explorer or click Add
https://youtu.be/... — по одной ссылке на строку|https://youtu.be/... — one URL per line
Медиа (*.mp4 *.mov *.mkv *.webm *.avi *.mp3 *.wav *.flac *.m4a *.aac *.ogg *.opus *.aiff *.wma)|Media (*.mp4 *.mov *.mkv *.webm *.avi *.mp3 *.wav *.flac *.m4a *.aac *.ogg *.opus *.aiff *.wma)
Аудио (*.mp3 *.wav *.flac *.m4a *.ogg *.aac *.aiff *.aif *.opus *.wma)|Audio (*.mp3 *.wav *.flac *.m4a *.ogg *.aac *.aiff *.aif *.opus *.wma)
Изображения (*.png *.jpg *.jpeg *.webp *.bmp)|Images (*.png *.jpg *.jpeg *.webp *.bmp)
Выберите оригиналы, версии которых нужно архивировать|Select originals whose versions should be archived
Исходник недоступен: |Original unavailable: 
A/B оригинал|A/B original
Код ошибки |Error code 
Удалена|Deleted
Ошибка обработки|Processing error
Задачи |Tasks 
Выбрано: 0|Selected: 0
Эксперимент 1 · |Experiment 1 · 
Эксперимент 2 · |Experiment 2 · 
)? PNG будут перемещены в системную корзину. Отсутствующие файлы будут удалены только из истории.|)? PNG files will be moved to the system trash. Missing files will be removed only from history.
Убрать выбранные записи из истории? Файлы останутся.|Remove selected records from history? Files will be kept.
Тестовое обновление для проверки нового интерфейса Ahster Update Engine. Функциональных изменений нет.|Test update for the new Ahster Update Engine interface. No functional changes.
Докбар слева или справа|Left or right dockbar
Положение панели можно менять в настройках без перезапуска.|Change the dockbar position in settings without restarting.
Английский интерфейс|English interface
Выбор языка в настройках. Часть дополнительных сообщений ещё требует перевода.|Choose the language in settings. Some additional messages still need translation.
Скруглённые кнопки закрытия|Rounded close buttons
Общие диалоги и уведомления используют единое оформление.|Dialogs and notifications use a consistent design.
Выберите язык приложения|Choose application language
Только из библиотеки|Library only
Не удалось добавить:\n|Could not add:\n
Готово · |Done · 
 · экономия | · savings 
 участков · | regions · 
 адресов · | addresses · 
Сжатие · |Compression · 
Удалить |Delete 
Переименовать |Rename 
Очередь обработки · |Processing queue · 
 · Расчёт размера…| · Estimating size…
Установить|Install
Настройки интерфейса|Interface settings
Текущая версия|Current version
Обновить|Update
Да|Yes
Нет|No
  ·  |  ·  
Новая версия доступна|New version available""".splitlines()))
# Deliberately keep English selection labels readable in either language.
TRANSLATIONS.update({'Русский':'Русский','English':'English','Не удалось добавить:\n':'Could not add:\n'})
def replace_once(s,a,b):
    if s.count(a)!=1: raise RuntimeError('Expected exactly one anchor: '+a[:120])
    return s.replace(a,b,1)

def patch(s):
    if "ONLINE_VERSION = '6.3.5'" not in s: raise RuntimeError('Not the expected 6.3.5 source')
    s=s.replace('6.3.5','6.3.6')
    # Preserve the existing welcome marker and internal state.
    s=replace_once(s,"from legacy import BASE, DB, SETTINGS, LIB, VOICES, NAMES, DEFAULT, connect, register, reveal",
    "from legacy import BASE, DB, SETTINGS, LIB, VOICES, NAMES, DEFAULT, connect, register, reveal\n\nME_UI_PREFS = BASE/'interface_preferences.json'\nME_TRANSLATIONS = "+repr(TRANSLATIONS)+'''
def interface_preferences():
 try:
  value=json.loads(ME_UI_PREFS.read_text(encoding='utf-8'))
  return value if isinstance(value,dict) else {}
 except (OSError,ValueError):return {}
def ui_tr(value):
 if not isinstance(value,str):return value
 app=QApplication.instance()
 if app is None or app.property('meLanguage')!='en':return value
 if value in ME_TRANSLATIONS:return ME_TRANSLATIONS[value]
 # Translate only known full phrases, not individual words inside filenames.
 for key in sorted(ME_TRANSLATIONS,key=len,reverse=True):
  if len(key)>=7 and (key.endswith((' ', '\\n', '(')) or key.startswith(' ') or key.endswith(':')) and key in value:
   value=value.replace(key,ME_TRANSLATIONS[key])
 import re
 for ru,en in [('сек.','sec.'),('мин','min'),('МБ','MB'),('ГБ','GB'),('с','s'),('ч','h')]:
  value=re.sub(r'(?<=\\d) '+re.escape(ru)+r'(?![А-Яа-яЁё])',' '+en,value)
 return value
def ui_tr_list(values):return [ui_tr(x) for x in values]
''')
    s=replace_once(s,"mid.addWidget(self.content,1)","mid.addWidget(self.content,1);self._dock_layout=mid;self._dock_widget=side;self._interface_prefs=interface_preferences();self.set_dock_side(self._interface_prefs.get('dock_right',False),False)")
    s=replace_once(s," def settings(self):\n",""" def set_dock_side(self,right,persist=True):
  self._dock_layout.removeWidget(self._dock_widget)
  self._dock_layout.insertWidget(1 if right else 0,self._dock_widget)
  self._dock_layout.setStretch(0,1 if right else 0);self._dock_layout.setStretch(1,0 if right else 1)
  if persist:self.store_interface_pref('dock_right',bool(right))
 def store_interface_pref(self,key,value):
  prefs=interface_preferences();prefs[key]=value
  ME_UI_PREFS.parent.mkdir(parents=True,exist_ok=True)
  temp=ME_UI_PREFS.with_suffix('.tmp');temp.write_text(json.dumps(prefs,ensure_ascii=False),encoding='utf-8');temp.replace(ME_UI_PREFS);self._interface_prefs=prefs
 def settings(self):
  interface,il=self.card();self.layout.addWidget(interface);il.addWidget(self.lab('Интерфейс','section'))
  dr=QHBoxLayout();dr.addWidget(self.lab('Докбар справа','section'));dr.addStretch();ds=ThemeSwitch(bool(self._interface_prefs.get('dock_right',False)));ds.setAccessibleName('Докбар справа');dr.addWidget(ds);il.addLayout(dr);ds.toggled.connect(lambda on:self.safe(lambda:self.set_dock_side(on)))
  lr=QHBoxLayout();lr.addWidget(self.lab('Язык приложения','section'));lr.addStretch();lc=WelcomeSelector();lc.addItem('Русский','ru');lc.addItem('English','en');lc.setCurrentIndex(1 if self._interface_prefs.get('language')=='en' else 0);lr.addWidget(lc);il.addLayout(lr);il.addWidget(self.lab('Язык изменится при следующем запуске.','muted'));lc.currentIndexChanged.connect(lambda _:self.safe(lambda:self.store_interface_pref('language',lc.currentData())))
""")
    # Start with the requested language before the intro is constructed.
    s=replace_once(s,"a.setFont(QFont('Segoe UI',10));","a.setProperty('meLanguage',interface_preferences().get('language','ru'));a.setFont(QFont('Segoe UI',10));")
    s=replace_once(s,"b=FileTargetDock(name,self) if name in ('Обработка','Конвертер','YouTube') else DockButton(name);","b=FileTargetDock(name,self) if name in ('Обработка','Конвертер','YouTube') else DockButton(name);b.setText(ui_tr(name));")
    # Explicit QSS, since an application-level #ghost rule can otherwise win.
    s=replace_once(s,"close.setStyleSheet('QPushButton{padding:0px;margin:0px;min-width:0px;min-height:0px;border-radius:18px;}')","close.setObjectName('roundedClose');close.setStyleSheet(themed('QPushButton#roundedClose{padding:0px;margin:0px;min-width:0px;min-height:0px;border:1px solid #41586a;border-radius:12px;background:#223342;} QPushButton#roundedClose:hover{background:#2c465c;}') if self.vars['theme'].get()!='light' else 'QPushButton#roundedClose{padding:0px;margin:0px;border:1px solid #c6d5e0;border-radius:12px;background:#dce8f2;} QPushButton#roundedClose:hover{background:#c8dff1;}')")
    s=replace_once(s,"QPushButton#windowClose:hover{background:#c94040;color:white;}","QPushButton#windowClose{border-radius:10px;} QPushButton#windowClose:hover{background:#c94040;color:white;}")
    s=replace_once(s,"def lab(self,t,kind=''):w=QLabel(str(t));","def lab(self,t,kind=''):w=QLabel(ui_tr(str(t)));")
    s=replace_once(s,"b=AnimatedButton(t);b.setObjectName(kind);","b=AnimatedButton(ui_tr(t));b.setObjectName(kind);")
    # Preserve the original value used to classify combo-box icons.
    s=replace_once(s,"super().addItem(icon(key,'#526c80' if QApplication.instance().property('meTheme')=='light' else MUTED,18),*args)","super().addItem(icon(key,'#526c80' if QApplication.instance().property('meTheme')=='light' else MUTED,18),ui_tr(args[0]),*args[1:])")
    s=replace_once(s,"return WELCOME_TIPS[index]","return ui_tr(WELCOME_TIPS[index])")
    s=replace_once(s,"t.horizontalHeaderItem(0).text()=='Песня'","t.horizontalHeaderItem(0).text()==ui_tr('Песня')")
    # Keep translated labels separate from underlying database states.
    s=replace_once(s,"t.setHorizontalHeaderLabels(cols)","t.setHorizontalHeaderLabels(ui_tr_list(cols))")
    s=replace_once(s,"for c,v in enumerate(vals):i=QTableWidgetItem(str(v));","for c,v in enumerate(vals):i=QTableWidgetItem(ui_tr(str(v)) if t.horizontalHeaderItem(c) and t.horizontalHeaderItem(c).text()==ui_tr('Статус') else str(v));")
    s=replace_once(s,"v,ok=QInputDialog.getItem(self,'Статус','Выбери статус',['Новая','Обработана','Прослушана','Одобрена'],0,False)","states=['Новая','Обработана','Прослушана','Одобрена'];labels=ui_tr_list(states);v,ok=QInputDialog.getItem(self,'Статус','Выбери статус',labels,0,False)\n   if ok:v=states[labels.index(v)]")
    s=replace_once(s,"header.setText(('▾  ' if on else '▸  ')+name)","header.setText(('▾  ' if on else '▸  ')+ui_tr(name))")
    s=replace_once(s,"b=LibraryDropTab(label,self,key);","b=LibraryDropTab(label,self,key);b.setText(ui_tr(label));")
    s=replace_once(s,"b=QPushButton(title);b.setCheckable","b=QPushButton(ui_tr(title));b.setCheckable")
    s=replace_once(s,"b.setText(f'{label} ({n})')","b.setText(f'{ui_tr(label)} ({n})')")
    s=replace_once(s,"p.fontMetrics().elidedText(str(meta),Qt.TextElideMode.ElideRight,width)","p.fontMetrics().elidedText(ui_tr(str(meta)),Qt.TextElideMode.ElideRight,width)")
    # The toast uses the same rounded, explicitly named button as modal cards.
    s=replace_once(s,"close=self.button('×',toast.hide);close.setFixedSize(30,30);","close=self.button('',toast.hide,'ghost','close626');close.setFixedSize(30,30);close.setIconSize(QSize(18,18));close.setObjectName('roundedClose');close.setStyleSheet(themed('QPushButton#roundedClose{padding:0px;margin:0px;border:1px solid #41586a;border-radius:10px;background:#223342;} QPushButton#roundedClose:hover{background:#2c465c;}') if self.vars['theme'].get()!='light' else 'QPushButton#roundedClose{padding:0px;margin:0px;border:1px solid #c6d5e0;border-radius:10px;background:#dce8f2;} QPushButton#roundedClose:hover{background:#c8dff1;}');close.setToolTip('Закрыть');")
    # Release notes can be supplied in both languages by the update manifest.
    s=replace_once(s,"changelog=str(data.get('changelog') or 'Описание изменений отсутствует')[:4000]","changelog=str(data.get('changelog') or 'Описание изменений отсутствует')[:4000],changelog_en=str(data.get('changelog_en') or '')[:4000]")
    s=replace_once(s,"notes.setPlainText(item['changelog'])","notes.setPlainText(item.get('changelog_en') or ui_tr(item['changelog']) if QApplication.instance().property('meLanguage')=='en' else item['changelog'])")
    # Update the application's welcome-release slides for this actual version.
    s=s.replace('6.3.4-online-update','6.3.6-interface')
    s=replace_once(s,"slides=[('Индикатор обновления','Пульсирующий индикатор возле настроек напоминает о новой версии.'),('Автоматическая проверка','Проверка GitHub после заставки без устаревшего кеша.'),('Что нового до установки','Список изменений с сервера, сравнение версий и кнопки обновления.')]","slides=[('Докбар слева или справа','Положение панели можно менять в настройках без перезапуска.'),('Английский интерфейс','Выбор языка в настройках. Часть дополнительных сообщений ещё требует перевода.'),('Скруглённые кнопки закрытия','Общие диалоги и уведомления используют единое оформление.')]")
    s=replace_once(s,"title.setText(slides[i][0]);desc.setText(slides[i][1])","title.setText(ui_tr(slides[i][0]));desc.setText(ui_tr(slides[i][1]))")
    # Translate dynamic presentation-only text, never user input or storage.
    for a,b in [('self.status.setText(data)','self.status.setText(ui_tr(data))'),('self.status.setText(value)','self.status.setText(ui_tr(value))'),('self.info.setText(data)','self.info.setText(ui_tr(data))'),('self.estimate.setText(data[1])','self.estimate.setText(ui_tr(data[1]))')]:
        s=s.replace(a,b)
    # Add English presentation at direct Qt display boundaries without
    # rewriting data literals or Qt signal connections.
    tree=ast.parse(s); lines=s.splitlines(keepends=True)
    offsets=[0]
    for line in lines:offsets.append(offsets[-1]+len(line.encode()))
    raw=s.encode(); edits={}
    def wrap(n,fn='ui_tr'):
        start=offsets[n.lineno-1]+n.col_offset;end=offsets[n.end_lineno-1]+n.end_col_offset
        if start==end:return
        edits[(start,end)]=fn
    def russian(n):
        return any(isinstance(x,ast.Constant) and isinstance(x.value,str) and re.search('[А-Яа-яЁё]',x.value) for x in ast.walk(n))
    direct={'QLabel','QPushButton','QCheckBox','AnimatedButton','QRadioButton','QGroupBox','QListWidgetItem','QTableWidgetItem'}
    methods={'setText','setTitle','setWindowTitle','setToolTip','setAccessibleName','setPlaceholderText','setInformativeText','setStatusTip','setWhatsThis','setFormat','setPlainText','addAction','addButton'}
    for node in ast.walk(tree):
        if not isinstance(node,ast.Call):continue
        f=node.func;args=node.args
        if not args:continue
        if isinstance(f,ast.Name) and f.id in direct and russian(args[0]):wrap(args[0])
        if isinstance(f,ast.Attribute):
            if f.attr in methods and russian(args[0]):wrap(args[0])
            elif f.attr in ('setHorizontalHeaderLabels','setVerticalHeaderLabels') and russian(args[0]):wrap(args[0],'ui_tr_list')
            elif f.attr=='addItems' and isinstance(f.value,ast.Name) and f.value.id=='sort' and russian(args[0]):wrap(args[0],'ui_tr_list')
            elif f.attr in ('information','warning','critical','question','getOpenFileName','getOpenFileNames','getSaveFileName','getExistingDirectory','getText','getItem','getInt','getDouble') and isinstance(f.value,ast.Name) and f.value.id in ('QMessageBox','QFileDialog','QInputDialog'):
                for arg in (args[1:3] if f.value.id!='QFileDialog' else args[1:2]+args[3:4]):
                    if russian(arg):wrap(arg)
                if f.value.id=='QMessageBox' and len(args)>2 and not russian(args[2]):wrap(args[2])
            elif f.attr=='drawText' and russian(args[-1]):wrap(args[-1])
    # Dynamic updater state stays Russian internally; translate only display.
    for node in ast.walk(tree):
        if isinstance(node,ast.Call) and isinstance(node.func,ast.Attribute) and node.func.attr in ('setText','setPlainText') and node.args:
            n=node.args[0]
            if isinstance(node.func.value,ast.Attribute) and node.func.value.attr in ('online_label','progress','playlabel'):
                if not russian(n) and node.func.value.attr!='playlabel':wrap(n)
    # Nested edits are avoided to keep source coordinates stable.
    selected=[]
    for (a,b),fn in sorted(edits.items(),key=lambda x:(x[0][0],-x[0][1])):
        if any(a>=x and b<=y for x,y,_ in selected):continue
        selected.append((a,b,fn))
    for a,b,fn in sorted(selected,reverse=True):raw=raw[:a]+fn.encode()+b'('+raw[a:b]+b')'+raw[b:]
    s=raw.decode()
    compile(s,'app.py','exec')
    return s

if __name__=='__main__':
    config=json.loads(Path('latest.json').read_text())
    assert config['version']=='6.3.5'
    for platform,key,prefix in [('Windows','windows_x64',''),('Mac','macos_arm64','MusicExperiment_Mac_Update/')]:
        src=Path(f'MusicExperiment_6.3.5_{platform}_Update.zip')
        dst=Path(f'MusicExperiment_6.3.6_{platform}_Update.zip')
        assert hashlib.sha256(src.read_bytes()).hexdigest()==config['platforms'][key]['sha256']
        with zipfile.ZipFile(src) as old, zipfile.ZipFile(dst,'w',compression=zipfile.ZIP_DEFLATED) as new:
            assert prefix+'app.py' in old.namelist()
            for info in old.infolist():
                data=old.read(info.filename);name=info.filename.removeprefix(prefix)
                if name=='app.py':data=patch(data.decode()).encode()
                elif name in ('local_update.py','mac_update.py','Build_PKG.command'):
                    data=data.replace(b'6.3.5',b'6.3.6')
                    if name.endswith('.py'):compile(data,name,'exec')
                new.writestr(info,data)
            new.writestr(prefix+'RELEASE_6.3.6.txt','Dockbar position, English UI translation (partial), rounded custom close buttons.\n')
        with zipfile.ZipFile(dst) as z:assert z.testzip() is None
        config['platforms'][key]={'url':f"https://github.com/{os.environ['GH_REPO']}/releases/download/v6.3.6/{dst.name}",'sha256':hashlib.sha256(dst.read_bytes()).hexdigest()}
    config.update(version='6.3.6',enabled=True,mandatory=False,changelog='Переключатель докбара слева/справа. Английский интерфейс (основные разделы, часть динамических сообщений ещё требует перевода). Скругление кнопок закрытия собственных окон.',changelog_en='Left/right dockbar switch. English interface for the main sections; some dynamic messages still need translation. Rounded custom close buttons.')
    Path('latest.json').write_text(json.dumps(config,indent=2,ensure_ascii=False)+'\n')
