import sys
from googletrans import Translator, LANGUAGES

if sys.version_info >= (3, 13):
    raise Exception("This module requires Python version < 3.13")

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        translator = Translator()
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {str(e)}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        translator = Translator()
        detection = translator.detect(text)
        
        if set == "lang":
            return detection.lang
        elif set == "confidence":
            return str(detection.confidence)
        else:
            return f"Language: {detection.lang}, Confidence: {detection.confidence}"
    except Exception as e:
        return f"Error: {str(e)}"

def CodeLang(lang: str) -> str:
    try:
        lang_lower = lang.lower()
        
        if lang_lower in LANGUAGES:
            return LANGUAGES[lang_lower]
        
        for code, name in LANGUAGES.items():
            if name.lower() == lang_lower:
                return code
        
        return "Error: Language not found"
    except Exception as e:
        return f"Error: {str(e)}"

def LanguageList(out: str = "screen", text: str = "") -> str:
    try:
        translator = Translator()
        
        if out == "screen":
            print(f"{'N':<5} {'Language':<20} {'ISO-639 code':<15}", end="")
            if text:
                print(f"{'Text':<30}")
            else:
                print()
            print("-" * 70)
            
            for i, (code, language) in enumerate(LANGUAGES.items(), 1):
                print(f"{i:<5} {language.capitalize():<20} {code:<15}", end="")
                if text:
                    try:
                        translated = translator.translate(text, dest=code).text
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
                
                for i, (code, language) in enumerate(LANGUAGES.items(), 1):
                    f.write(f"{i:<5} {language.capitalize():<20} {code:<15}")
                    if text:
                        try:
                            translated = translator.translate(text, dest=code).text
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