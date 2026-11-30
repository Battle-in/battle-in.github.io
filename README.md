# Учебные материалы: базы данных и смежные темы

Набор самостоятельных HTML-страниц с заданиями для студентов. Материалы не требуют сборки: достаточно браузера. SQL-практики рассчитаны на **SQLite** (DB Browser for SQLite, `sqlite3` в терминале или любая SQL-песочница). Завершающая практика по миграции дополнительно использует **PostgreSQL** в Docker.

## Быстрый старт

1. Клонируйте или скачайте репозиторий.
2. Откройте нужный файл двойным щелчком или из терминала:

   ```bash
   open sql_where_distinct.html   # macOS
   ```

3. Для SQL-работ выполняйте запросы в SQLite, опираясь на скрипты создания таблиц на странице.
4. Для практики по миграции нужен ещё PostgreSQL. Его поднимают через `docker compose` по инструкции на странице (см. раздел [Практика SQLite → PostgreSQL](#практика-sqlite--postgresql)).

## Материалы

| Файл | Тема | Формат |
|------|------|--------|
| [hr_platform_sql.html](./hr_platform_sql.html) | Проектирование БД по ТЗ («Кадровый хаб», связи 1:1, N:1, N:M) | Задача на ER/схему |
| [sql_check.html](./sql_check.html) | Ограничение `CHECK` — примеры (SQLite) | Краткая шпаргалка |
| [sql_where_distinct.html](./sql_where_distinct.html) | `WHERE`, `DISTINCT`, `BETWEEN`, `IN`, `LIKE` | Практика с решениями |
| [sql_group_by.html](./sql_group_by.html) | `GROUP BY`, агрегаты, `HAVING` | Практика с решениями |
| [sql_sets_subqueries.html](./sql_sets_subqueries.html) | `UNION`, `INTERSECT`, `EXCEPT`, подзапросы, `EXISTS`, `IN`, MAX/MIN (SQLite) | Практика с решениями |
| [sql_capstone.html](./sql_capstone.html) | Итог: SkillPoint — проектирование БД, индексы, 21 бизнес-отчёт (SQLite) | Самостоятельная работа |
| [sql_sqlite_to_postgres.html](./sql_sqlite_to_postgres.html) | Миграция SQLite → PostgreSQL: аудит данных, схема, `\copy`, IDENTITY, диалекты SQL, psycopg | Практика с решениями (Docker) |
| [pizza.html](./pizza.html) | Декомпозиция и сложная бизнес-логика (калькулятор доставки) | Задача на программирование |
| [python_map.html](./python_map.html) | Функция `map`: синтаксис, варианты, итератор | Справка + мини-задания |
| [oop-practice.html](./oop-practice.html) | ООП в Python: классы, методы, 5 заданий на **2 пары** | Теория + практика; шаблон `oop_practice_skeleton.py` |
| [oop_gorent.html](./oop_gorent.html) | GoRent: инкапсуляция, наследование, полиморфизм на одном проекте (2 пары) | Самостоятельная работа; автопроверка `test_gorent.py` |

## Рекомендуемый порядок по SQL

1. **Фильтрация и выборка** — [sql_where_distinct.html](./sql_where_distinct.html): условия, уникальные значения, диапазоны и шаблоны.
2. **Группировка** — [sql_group_by.html](./sql_group_by.html): агрегатные функции и фильтрация групп.
3. **Множества и подзапросы** — [sql_sets_subqueries.html](./sql_sets_subqueries.html): объединение результатов и вложенные SELECT.
4. **Ограничения в таблице** — [sql_check.html](./sql_check.html): правила `CHECK` (диапазоны, списки значений, связь полей) — удобно перед проектированием схемы.
5. **Проектирование (ТЗ)** — [hr_platform_sql.html](./hr_platform_sql.html): схема БД по техническому заданию на сервис «Кадровый хаб».
6. **Итоговая интеграция** — [sql_capstone.html](./sql_capstone.html): SkillPoint — своя модель, индексы и бизнес-отчёты по заявкам отделов.
7. **Переход на PostgreSQL** — [sql_sqlite_to_postgres.html](./sql_sqlite_to_postgres.html): перенос базы «КофеТочки» из SQLite в PostgreSQL с чисткой данных и сверкой.

Порядок можно менять: страницы по `WHERE`, `GROUP BY` и подзапросам дают готовые данные для SQL; [sql_check.html](./sql_check.html) — короткая справка; capstone — без готовой схемы; миграцию на PostgreSQL лучше делать последней, когда SQL в SQLite уже уверенный.

## Что внутри SQL-практик

| Тип | Файлы | Содержание |
|-----|--------|------------|
| Справка | [sql_check.html](./sql_check.html) | `CHECK`: примеры ограничений, мини-задание |
| Практика с решениями | `sql_where_distinct`, `sql_group_by`, `sql_sets_subqueries` | теория, задания, кнопки «Показать решение» |
| Проектирование | [hr_platform_sql.html](./hr_platform_sql.html) | ТЗ без готовой ER-модели |
| Итоговый проект | [sql_capstone.html](./sql_capstone.html) | предметная область SkillPoint, этапы проектирования, заявки R01–R21 |
| Миграция | [sql_sqlite_to_postgres.html](./sql_sqlite_to_postgres.html) | 7 уровней + финальное задание: шпаргалка различий, аудит данных, схема, перенос, IDENTITY, переписывание запросов и Python-кода, сверка |

## Практика SQLite → PostgreSQL

Сюжет: приложение лояльности «КофеТочка» переезжает с файла `coffee.db` на PostgreSQL. На странице есть всё для старта: SQLite-скрипт с «наследством» и `docker-compose.yml`.

Что понадобится:

- `sqlite3` (или DB Browser for SQLite) — для исходной базы;
- Docker с `docker compose` — PostgreSQL 17 и веб-интерфейс Adminer на `http://localhost:8080`;
- Python 3 и `pip3 install "psycopg[binary]"` — для уровня 7.

Короткий запуск:

```bash
mkdir coffee-migration && cd coffee-migration && mkdir migration
# сохранить legacy_sqlite.sql и docker-compose.yml со страницы
sqlite3 coffee.db < legacy_sqlite.sql
docker compose up -d
docker compose exec db psql -U coffee -d coffee
```

Что сдаёт студент: `docker-compose.yml`, `export.sql`, `migration/schema.sql`, `migration/load.sql`, `queries_pg.sql`, `migrate.py` и `MIGRATION.md` с описанием найденных проблем и принятых решений. Эталон сверки: 5 клиентов, 6 товаров, 7 заказов, 10 позиций, сумма позиций — 3230.

## Прочие задания

- **Пицца** — тренировка чтения требований, порядка применения правил, валидации и структуры кода без привязки к конкретной СУБД.
- **map** — [python_map.html](./python_map.html): применение функции к элементам последовательности, lambda, несколько iterable, сравнение с comprehension.
- **ООП** — [oop-practice.html](./oop-practice.html): классы пишутся в `.py` или Jupyter; на странице — теория, критерии проверки и задания.

## Инструменты

| Задача | Инструмент |
|--------|------------|
| SQL | [DB Browser for SQLite](https://sqlitebrowser.org/) или `sqlite3` |
| PostgreSQL | Docker (`docker compose`), `psql`, Adminer; Python-драйвер `psycopg` |
| ООП | Python 3, редактор или Jupyter |
| Просмотр материалов | Любой современный браузер |

## Структура репозитория

```
database_tasks/
├── README.md
├── hr_platform_sql.html
├── sql_check.html
├── sql_where_distinct.html
├── sql_group_by.html
├── sql_sets_subqueries.html
├── sql_capstone.html
├── sql_sqlite_to_postgres.html
├── pizza.html
├── python_map.html
├── oop-practice.html
├── oop_practice_skeleton.py
├── oop_gorent.html
└── test_gorent.py
```

## Обратная связь

Замечания по формулировкам заданий и опечатки удобно править через issue или pull request в репозитории курса.
