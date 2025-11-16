from translation_package import gtrans3_module

print("=== Демонстрація роботи модуля gtrans3_module ===\n")

text = "Доброго ранку! Гарного дня!"
print(f"Оригінальний текст: {text}\n")

print("1. Функція TransLate:")
translated = gtrans3_module.TransLate(text, "uk", "de")
print(f"Переклад на німецьку: {translated}\n")

print("2. Функція LangDetect:")
detection_all = gtrans3_module.LangDetect(text, "all")
print(f"Визначення мови (all): {detection_all}")
detection_lang = gtrans3_module.LangDetect(text, "lang")
print(f"Визначення мови (lang): {detection_lang}\n")

print("3. Функція CodeLang:")
code = gtrans3_module.CodeLang("german")
print(f"Код для 'german': {code}")
name = gtrans3_module.CodeLang("de")
print(f"Назва для 'de': {name}\n")

print("4. Функція LanguageList (виведення в файл):")
result = gtrans3_module.LanguageList("file", "Дякую")
print(f"Статус: {result}")