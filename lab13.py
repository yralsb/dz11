import re

# ========== ФУНКЦИИ ВАЛИДАЦИИ ==========

def validate_email(email):
    """
    Проверяет корректность email адреса.
    """
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    if re.match(pattern, email):
        return True, "✅ Email корректный"
    return False, "❌ Неправильный email! Пример: name@mail.ru"


def validate_phone(phone):
    """
    Проверяет корректность номера телефона.
    Поддерживаемые форматы:
    - +7-999-123-45-67
    - +7 999 123 45 67
    - +79991234567
    - 8-999-123-4567
    - 8 999 123 4567
    - 89991234567
    """
    phone = phone.strip()
    patterns = [
        r'^\+7-\d{3}-\d{3}-\d{2}-\d{2}$',      # +7-999-123-45-67
        r'^\+7 \d{3} \d{3} \d{2} \d{2}$',      # +7 999 123 45 67
        r'^\+7\d{10}$',                         # +79991234567
        r'^8-\d{3}-\d{3}-\d{4}$',               # 8-999-123-4567
        r'^8 \d{3} \d{3} \d{4}$',               # 8 999 123 4567
        r'^8\d{10}$'                            # 89991234567
    ]
    
    for pattern in patterns:
        if re.match(pattern, phone):
            # Очищаем от всего, кроме цифр
            clean = re.sub(r'\D', '', phone)
            if clean.startswith('8'):
                clean = '+7' + clean[1:]
            elif clean.startswith('7'):
                clean = '+' + clean
            return True, "✅ Телефон корректный", clean
    return False, "❌ Неправильный телефон! Пример: +7-999-123-45-67", None


def validate_inn(inn):
    """
    Проверяет корректность ИНН.
    ИНН может быть:
    - 10 цифр (для организаций)
    - 12 цифр (для физических лиц)
    """
    inn = inn.strip()
    if not inn.isdigit():
        return False, "❌ ИНН должен содержать только цифры!"
    if len(inn) == 10:
        return True, "✅ ИНН организации корректен (10 цифр)"
    elif len(inn) == 12:
        return True, "✅ ИНН физического лица корректен (12 цифр)"
    else:
        return False, "❌ ИНН должен содержать 10 или 12 цифр!"


def validate_passport(passport):
    """
    Проверяет корректность номера паспорта.
    Формат: 45 03 123456 (2 цифры, пробел, 2 цифры, пробел, 6 цифр)
    """
    passport = passport.strip()
    pattern = r'^\d{2} \d{2} \d{6}$'
    if re.match(pattern, passport):
        return True, "✅ Паспорт корректный"
    return False, "❌ Неправильный паспорт! Формат: 45 03 123456"


# ========== ФУНКЦИИ ПОИСКА ==========

def find_emails(text):
    """Находит все email-адреса в тексте."""
    pattern = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}'
    return re.findall(pattern, text)


def find_phones(text):
    """Находит все номера телефонов в тексте."""
    pattern = r'\+7[- ]?\d{3}[- ]?\d{3}[- ]?\d{2}[- ]?\d{2}|8[- ]?\d{3}[- ]?\d{3}[- ]?\d{4}'
    return re.findall(pattern, text)


def find_dates(text):
    """Находит все даты в тексте. Форматы: ДД.ММ.ГГГГ или ДД/ММ/ГГГГ"""
    pattern = r'\d{2}[./]\d{2}[./]\d{4}'
    return re.findall(pattern, text)


def find_prices(text):
    """Находит все цены в тексте. Форматы: число + руб, ₽, $, €"""
    pattern = r'\d+(?:[.,]\d+)?\s?(?:руб|₽|\$|€)'
    return re.findall(pattern, text)


def find_urls(text):
    """Находит все ссылки в тексте."""
    pattern = r'https?://[a-zA-Z0-9./?=_-]+|www\.[a-zA-Z0-9./?=_-]+'
    return re.findall(pattern, text)


def find_ips(text):
    """Находит все IP-адреса в тексте. Формат: 192.168.1.1"""
    pattern = r'\b(?:[0-9]{1,3}\.){3}[0-9]{1,3}\b'
    return re.findall(pattern, text)


def find_hashtags(text):
    """Находит все хэштеги в тексте. Формат: #python, #программирование"""
    pattern = r'#[а-яА-Яa-zA-Z0-9_]+'
    return re.findall(pattern, text)


# ========== ГЛАВНАЯ ПРОГРАММА ==========

def main():
    print("=" * 50)
    print("ПРОГРАММА ВАЛИДАЦИИ И ПОИСКА ДАННЫХ")
    print("=" * 50)
    
    while True:
        print("\nМеню:")
        print("1. Проверить email")
        print("2. Проверить телефон")
        print("3. Проверить ИНН")
        print("4. Проверить паспорт")
        print("5. Поиск данных в тексте")
        print("0. Выход")
        
        choice = input("\nВыберите действие: ")
        
        if choice == "0":
            print("До свидания!")
            break
        
        elif choice == "1":
            email = input("Введите email: ")
            valid, msg = validate_email(email)
            print(msg)
        
        elif choice == "2":
            phone = input("Введите телефон: ")
            valid, msg, clean = validate_phone(phone)
            print(msg)
            if valid:
                print(f"Очищенный номер: {clean}")
        
        elif choice == "3":
            inn = input("Введите ИНН: ")
            valid, msg = validate_inn(inn)
            print(msg)
        
        elif choice == "4":
            passport = input("Введите паспорт (формат: 45 03 123456): ")
            valid, msg = validate_passport(passport)
            print(msg)
        
        elif choice == "5":
            print("\nВведите текст (Enter дважды для завершения):")
            lines = []
            while True:
                line = input()
                if line == "" and len(lines) > 0 and lines[-1] == "":
                    break
                lines.append(line)
            
            text = "\n".join(lines)
            
            print("\n" + "=" * 50)
            print("РЕЗУЛЬТАТЫ ПОИСКА:")
            print("=" * 50)
            
            emails = find_emails(text)
            if emails:
                print(f"\n📧 Email: {emails}")
            
            phones = find_phones(text)
            if phones:
                print(f"📞 Телефоны: {phones}")
            
            dates = find_dates(text)
            if dates:
                print(f"📅 Даты: {dates}")
            
            prices = find_prices(text)
            if prices:
                print(f"💰 Цены: {prices}")
            
            urls = find_urls(text)
            if urls:
                print(f"🔗 Ссылки: {urls}")
            
            ips = find_ips(text)
            if ips:
                print(f"🌐 IP-адреса: {ips}")
            
            hashtags = find_hashtags(text)
            if hashtags:
                print(f"#️⃣ Хэштеги: {hashtags}")
            
            if not (emails or phones or dates or prices or urls or ips or hashtags):
                print("Ничего не найдено")
        
        else:
            print("Неверный выбор!")


# Тестирование всех функций
def run_tests():
    print("\n" + "=" * 50)
    print("ТЕСТИРОВАНИЕ ФУНКЦИЙ")
    print("=" * 50)
    
    # Тест email
    print("\n--- Тест email ---")
    emails = ["user@mail.ru", "test@gmail.com", "invalid-email", "user@domain"]
    for email in emails:
        valid, msg = validate_email(email)
        print(f"{email}: {msg}")
    
    # Тест телефона
    print("\n--- Тест телефона ---")
    phones = ["+7-999-123-45-67", "+7 999 123 45 67", "+79991234567", "8-999-123-4567", "12345"]
    for phone in phones:
        valid, msg, clean = validate_phone(phone)
        print(f"{phone}: {msg}")
        if valid:
            print(f"   Очищенный: {clean}")
    
    # Тест ИНН
    print("\n--- Тест ИНН ---")
    inns = ["7712345678", "123456789012", "12345", "12a34567890"]
    for inn in inns:
        valid, msg = validate_inn(inn)
        print(f"{inn}: {msg}")
    
    # Тест паспорта
    print("\n--- Тест паспорта ---")
    passports = ["45 03 123456", "1234 567890", "45 03 12345"]
    for passport in passports:
        valid, msg = validate_passport(passport)
        print(f"{passport}: {msg}")
    
    # Тест поиска
    print("\n--- Тест поиска в тексте ---")
    text = """
    Мои контакты: ivan@mail.ru и petr@gmail.com, а также admin@site.ru.
    Звоните: +7-999-123-45-67 или 8 800 555 35 35, а также +7 999 888 77 66.
    Встреча 15.05.2025, дедлайн 20/12/2026, начало 01.09.2025.
    Ноутбук 50000 руб, мышь 1500₽, наушники $80, клавиатура 2000 рублей.
    Сайты: https://python.org и www.google.com, а также http://example.com/page?id=1.
    IP-адреса: 192.168.1.1, 10.0.0.1, 255.255.255.0.
    Хэштеги: #python, #программирование, #code.
    """
    
    print(f"\n📧 Email: {find_emails(text)}")
    print(f"📞 Телефоны: {find_phones(text)}")
    print(f"📅 Даты: {find_dates(text)}")
    print(f"💰 Цены: {find_prices(text)}")
    print(f"🔗 Ссылки: {find_urls(text)}")
    print(f"🌐 IP-адреса: {find_ips(text)}")
    print(f"#️⃣ Хэштеги: {find_hashtags(text)}")


if __name__ == "__main__":
    # Для тестирования всех функций раскомментируйте следующую строку:
    # run_tests()
    
    # Запуск интерактивной программы
    main()