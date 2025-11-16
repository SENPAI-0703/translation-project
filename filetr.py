import json
import os
from translation_package import gtrans_module, gtrans3_module, deeptr_module

with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

input_file = config["input_file"]
target_lang = config["target_language"]
module_name = config["module"]
output_type = config["output"]
max_chars = config.get("max_chars", float('inf'))
max_words = config.get("max_words", float('inf'))
max_sentences = config.get("max_sentences", float('inf'))

if not os.path.exists(input_file):
    print(f"Error: Файл {input_file} не знайдено")
    exit()

with open(input_file, "r", encoding="utf-8") as f:
    full_text = f.read()

file_size = os.path.getsize(input_file)
total_chars = len(full_text)
total_words = len(full_text.split())
total_sentences = full_text.count('.') + full_text.count('!') + full_text.count('?')

print(f"Назва файлу: {input_file}")
print(f"Розмір файлу: {file_size} байт")
print(f"Кількість символів: {total_chars}")
print(f"Кількість слів: {total_words}")
print(f"Кількість речень: {total_sentences}")

if module_name == "gtrans_module":
    module = gtrans_module
elif module_name == "gtrans3_module":
    module = gtrans3_module
elif module_name == "deeptr_module":
    module = deeptr_module
else:
    print("Error: Невідомий модуль")
    exit()

detected_lang = module.LangDetect(full_text[:100], "lang")
print(f"Мова тексту: {detected_lang}\n")

text_to_translate = ""
chars_count = 0
words_count = 0
sentences_count = 0

for char in full_text:
    if chars_count >= max_chars or words_count >= max_words or sentences_count >= max_sentences:
        break
    
    text_to_translate += char
    chars_count += 1
    
    if char == ' ':
        words_count += 1
    
    if char in '.!?':
        sentences_count += 1

translated_text = module.TransLate(text_to_translate, detected_lang, target_lang)

if output_type == "screen":
    print(f"Мова перекладу: {target_lang}")
    print(f"Використаний модуль: {module_name}")
    print(f"\nПерекладений текст:\n{translated_text}")
elif output_type == "file":
    output_file = f"{os.path.splitext(input_file)[0]}_{target_lang}.txt"
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(translated_text)
    print("Ok")
else:
    print("Error: Невідомий тип виводу")