from translation_package import deeptr_module

print("=== Демонстрація роботи модуля deeptr_module ===\n")

text = "Програмування - це мистецтво створення програм"
print(f"Оригінальний текст: {text}\n")

print("1. Функція TransLate:")
translated = deeptr_module.TransLate(text, "uk", "fr")
print(f"Переклад на французьку: {translated}\n")

print("2. Функція LangDetect:")
detection_all = deeptr_module.LangDetect(text, "all")
print(f"Визначення мови (all): {detection_all}")
detection_lang = deeptr_module.LangDetect(text, "lang")
print(f"Визначення мови (lang): {detection_lang}\n")

print("3. Функція CodeLang:")
code = deeptr_module.CodeLang("french")
print(f"Код для 'french': {code}")
name = deeptr_module.CodeLang("fr")
print(f"Назва для 'fr': {name}\n")

print("4. Функція LanguageList (перші 10 мов):")
result = deeptr_module.LanguageList("screen", "Вітаю")
print(f"\nСтатус: {result}")