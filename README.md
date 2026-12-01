<!-- bx-shef-header:start -->
<p align="center">
  <a href="https://cowork.bx-shef.by/toolsai"><img src="docs/banner.svg" alt="shef-ai-providers" width="100%"></a>
</p>

<p align="center">
  <a href="https://cowork.bx-shef.by/toolsai"><img src="https://img.shields.io/badge/Tools%20AI-%D1%81%D0%B5%D0%BC%D0%B5%D0%B9%D1%81%D1%82%D0%B2%D0%BE-4B3CD0?style=flat&amp;labelColor=121118&amp;color=4B3CD0" alt="Семейство Tools AI"></a>
  <img src="https://img.shields.io/badge/%D0%91%D0%B8%D1%82%D1%80%D0%B8%D0%BA%D1%8124-%D0%BA%D0%BE%D1%80%D0%BE%D0%B1%D0%BA%D0%B0-2fc6f6?style=flat&amp;labelColor=121118&amp;color=2fc6f6" alt="Битрикс24 коробка">
  <a href="https://github.com/bx-shef/shef-ai-providers/releases"><img src="https://img.shields.io/github/v/release/bx-shef/shef-ai-providers?style=flat&amp;labelColor=121118&amp;color=4B3CD0" alt="Выпуск GitHub"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/%D0%9B%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-%D0%A1%D0%BE%D0%B1%D1%81%D1%82%D0%B2%D0%B5%D0%BD%D0%BD%D0%B0%D1%8F%20%D0%BB%D0%B8%D1%86%D0%B5%D0%BD%D0%B7%D0%B8%D1%8F-4B3CD0?style=flat&amp;labelColor=121118&amp;color=4B3CD0" alt="Собственная лицензия"></a>
</p>

# shef-ai-providers — подключение моделей к shef.toolsai

Инструкции по выбору и подключению AI-моделей к модулю shef.toolsai.

[Модуль shef.toolsai](https://cowork.bx-shef.by/toolsai)
<!-- bx-shef-header:end -->

[shef.toolsai](https://cowork.bx-shef.by/toolsai) — модуль для Битрикс24 в коробке: AI в звонках, сделках, чатах и письмах. Чтобы он работал, ему нужна модель. Здесь — какую выбрать, где взять ключ и что куда вписать.

## Что выбрать

- [**DeepSeek**](providers/deepseek.md) — текст. Подходит для быстрого старта: нужен только ключ.
- [**BitrixGPT Вайбкод**](providers/bitrixgpt.md) — текст и распознавание звонков. Подходит, если всё хочется держать у Битрикс24. Основная модель — `bitrixgpt-6.0-agent`, контекст до миллиона токенов.
- [**hoster AI studio**](providers/hoster-ai-studio.md) — текст. Подходит, если данные должны оставаться в Беларуси.
- [**Яндекс (Yandex AI Studio)**](providers/yandexgpt.md) — текст. Подходит, если у вас уже есть Yandex Cloud.

Для звонков: [**распознавание на вашем сервере**](call-recognition.md) — мы ставим сервис вам на сервер, записи остаются у вас, распознавание бесплатное.

ChatGPT, Claude и Gemini есть в списке провайдеров модуля; отдельных страниц нет, поможем по запросу.

## Как подключить

1. Возьмите ключ у провайдера (на его странице в этом каталоге — по шагам).
2. **Общие настройки → вкладка «Движок»:** у «Распознавания речи» и «Текста» выберите «OpenAI-совместимое API» (вариант «Заглушка» — тестовый, без настоящей модели).
3. **Общие настройки → вкладка «Провайдер»:** у нужного направления выберите провайдера и модель, впишите ключ. Если провайдера нет в списке, выберите «Свой адрес» и впишите адрес, модель и ключ — значения есть на странице провайдера.
4. **Расход и включение → «Проверить и включить».**
5. **Вкладка «Движок» → «Выбрать движок модуля: оба».**
6. Сделайте пробный запрос. Подробнее — [как проверить и что делать с ошибками](checking.md).

Готовые наборы настроек: [examples/settings.md](examples/settings.md).

## Несколько слов о названиях

- **Направление** — для чего нужна модель: «Распознавание» (звонки в текст), «Текст», «Анализ сделок», «Чат AI-помощника». Если для двух последних ничего не выбрано, работает модель из «Текста».
- **Провайдер** — компания, у которой вы берёте модель.
- **Модель** — конкретная модель провайдера. Названия меняются, поэтому на страницах указана дата сверки.
- **Ключ** — пароль для доступа к модели. Выдаёт провайдер; храните его как пароль и никому не передавайте.
- **Свой адрес** — вариант в списке провайдеров: адрес сервиса вы вписываете сами.
- **Контекст** — сколько текста модель удерживает за один раз; считается в токенах (примерно слово — один-два токена).
- **Движок** — кто в Битрикс24 выполняет AI-запросы. Выбрав «движок модуля», вы направляете их в shef.toolsai.

## Лицензия

Все права защищены ООО «БэИксШефБай», см. [LICENSE](LICENSE).

---

<!-- bx-shef-family:start -->
## Другие проекты семейства

| Проект | Назначение |
| --- | --- |
| [shef.toolsai](https://cowork.bx-shef.by/toolsai) | AI в звонках, сделках, чатах и письмах. |
| [Tools AI: автооценка CRM](https://github.com/bx-shef/toolsai-crm) | Модуль коробочного Битрикс24 для оценки риска по сделкам, лидам и смарт-процессам. |
| [shef-cowork-tools](https://github.com/bx-shef/shef-cowork-tools) | Документация и примеры подключения REST-методов своего модуля к агенту shef.cowork. |
| [toolsai-server-check](https://github.com/bx-shef/toolsai-server-check) | Проверка готовности портала и сервера к работе модулей Tools AI. |
<!-- bx-shef-family:end -->
