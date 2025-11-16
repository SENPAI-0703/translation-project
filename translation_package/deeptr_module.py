from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr == "auto":
            scr = detect(text)
        translator = GoogleTranslator(source=scr, target=dest)
        result = translator.translate(text)
        return result
    except Exception as e:
        return f"Error: {str(e)}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        detected = detect_langs(text)[0]
        
        if set == "lang":
            return detected.lang
        elif set == "confidence":
            return str(detected.prob)
        else:
            return f"Language: {detected.lang}, Confidence: {detected.prob}"
    except Exception as e:
        return f"Error: {str(e)}"

def CodeLang(lang: str) -> str:
    try:
        lang_lower = lang.lower()
        
        if lang_lower in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang_lower:
                    return code
        
        if lang_lower in LANGUAGES:
            return LANGUAGES[lang_lower]
        
        return "Error: Language not found"
    except Exception as e:
        return f"Error: {str(e)}"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        if out == "screen":
            print(f"{'N':<5} {'Language':<20} {'ISO-639 code':<15}", end="")
            if text:
                print(f"{'Text':<30}")
            else:
                print()
            print("-" * 70)
            
            src_lang = detect(text) if text else "auto"
            
            for i, (code, language) in enumerate(LANGUAGES.items(), 1):
                print(f"{i:<5} {language.capitalize():<20} {code:<15}", end="")
                if text:
                    try:
                        translator = GoogleTranslator(source=src_lang, target=code)
                        translated = translator.translate(text)
                        print(f"{translated:<30}")
                    except:
                        print(f"{'Translation error':<30}")
                else:
                    print()
            return "Ok"
        
        elif out == "file":
            with open("language_list.txt", "w", encoding="utf-8") as f:
                f.write(f"{'N':<5} {'Language':<20} {'ISO-639 code':<15}")
                if text:
                    f.write(f"{'Text':<30}\n")
                else:
                    f.write("\n")
                f.write("-" * 70 + "\n")
                
                src_lang = detect(text) if text else "auto"
                
                for i, (code, language) in enumerate(LANGUAGES.items(), 1):
                    f.write(f"{i:<5} {language.capitalize():<20} {code:<15}")
                    if text:
                        try:
                            translator = GoogleTranslator(source=src_lang, target=code)
                            translated = translator.translate(text)
                            f.write(f"{translated:<30}\n")
                        except:
                            f.write(f"{'Translation error':<30}\n")
                    else:
                        f.write("\n")
            return "Ok"
        else:
            return "Error: Invalid output parameter"
    except Exception as e:
        return f"Error: {str(e)}"