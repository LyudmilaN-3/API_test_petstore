# API_test_petstore
## проект с примерами автотестов API сервиса *petstore*
### в проекте реализованы проверки по 8-ти эндпоинтам с использованием библиотеки Allure

### 1. Создание пользователя

**эндпоинт _/user_  метод _POST_**

`test_user_post.py`

### 2. Создание списка пользователей

**эндпоинт _/user/createWithList_      метод _POST_**

`test_user_post.py`

### 3. Логин пользователя

**эндпоинт _/user/login_ метод _GET_**

`test_user_login.py`

### 4. Изменение данных пользователя

**эндпоинт _/user/{username}_ метод _PUT_**

`test_user_update.py`

### 5. Получение пользователя

**эндпоинт _/user/{username}_ метод _GET_**

`test_user_get.py`

### 6. Регистрация питомца

**эндпоинт _/pet_ метод _POST_**

`test_pet_post.py`

### 7. Удаление питомца

**эндпоинт _/pet/{petId}_ метод _DELETE_**

`test_pet_delete.py`

### 8. Получение питомца

**эндпоинт _/pet/{petId}_ метод _GET_**

`test_pet_get.py`

## Используемые технологии и библиотеки:

allure

requests

pytest

## Установка и настройки:

Клонировать репозиторий и перейти в него в командной строке:

```
git clone git@github.com:LyudmilaN-3/API_test_petstore.git
```
```
cd API_test_petstore
```

Создание и активация виртуального окружения:

```
python -m venv venv
```

```
source venv/Scripts/activate
```

Установка зависимостей из файла requirements.txt:

```
python3 -m pip install --upgrade pip
```

```
pip install -r requirements.txt
```

## Запуск тестов:

Без генерации Allure-отчета
```
pytest
```
С генерацией Allure-отчета
```
pytest tests --alluredir=allure_results
```
Формирование отчета в формате веб-страницы
```
allure serve allure_results
```