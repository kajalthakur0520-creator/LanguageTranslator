from deep_translator import GoogleTranslator

def main():
    print("🌍 Supported Languages for Translation:")
    
    # Create a translator object to access supported languages
    translator = GoogleTranslator(source='auto', target='en')
    languages = translator.get_supported_languages(as_dict=True)

    for name, code in languages.items():
        print(f"{name.title():<20} → {code}")

    print("\n--- Language Translator ---")
    source_lang = input("Enter source language code (e.g., 'en' for English): ").strip().lower()
    target_lang = input("Enter target language code (e.g., 'hi' for Hindi): ").strip().lower()
    text = input("Enter text to translate: ").strip()

    try:
        translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
        print(f"\n✅ Translated Text ({target_lang}): {translated}")
    except Exception as e:
        print("\n❌ Error:", e)

if __name__ == "__main__":
    main()
