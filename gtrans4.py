from translation_package import deeptr_module as gtrans_module

print("=== Демонстрація роботи модуля gtrans_module ===\n")

text = "Добрий день! Як справи?"
print(f"Оригінальний текст: {text}\n")

print("1. Функція TransLate:")
translated = gtrans_module.TransLate(text, "uk", "en")
print(f"Переклад на англійську: {translated}\n")

print("2. Функція LangDetect:")
detection_all = gtrans_module.LangDetect(text, "all")
print(f"Визначення мови (all): {detection_all}")
detection_lang = gtrans_module.LangDetect(text, "lang")
print(f"Визначення мови (lang): {detection_lang}")
detection_conf = gtrans_module.LangDetect(text, "confidence")
print(f"Визначення мови (confidence): {detection_conf}\n")

print("3. Функція CodeLang:")
code = gtrans_module.CodeLang("ukrainian")
print(f"Код для 'ukrainian': {code}")
name = gtrans_module.CodeLang("uk")
print(f"Назва для 'uk': {name}\n")

print("4. Функція LanguageList (перші 10 мов):")
result = gtrans_module.LanguageList("screen", "Привіт")
print(f"\nСтатус: {result}")