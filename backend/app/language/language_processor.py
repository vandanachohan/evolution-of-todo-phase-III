"""
Language Detection and Translation Module for AI Todo Chatbot
Handles multi-language support including Urdu
"""
import re
from typing import Dict, Tuple, Optional
from enum import Enum


class Language(Enum):
    ENGLISH = "en"
    URDU = "ur"


class LanguageDetector:
    """
    Detects language of input text
    """
    
    def __init__(self):
        # Urdu Unicode range
        self.urdu_pattern = re.compile(r'[\u0600-\u06FF]+')
        # Common Urdu words/phrases to improve detection accuracy
        self.urdu_keywords = {
            'کرنا', 'ہے', 'میں', 'کو', 'اور', 'لئے', 'ہوں', 'تھا', 'ہوتا', 'ہوتی',
            'کیا', 'کر', 'کریں', 'کرے', 'کرو', 'کریں', 'کی', 'کا', 'کے', 'ہیں',
            'نہیں', 'ہو', 'جاتا', 'جاتی', 'رہا', 'رہی', 'رہے', 'کہ', 'کے', 'سے'
        }
    
    def detect_language(self, text: str) -> Language:
        """
        Detect the language of the input text
        """
        text = text.strip()
        
        # Check for Urdu characters
        if self.urdu_pattern.search(text):
            return Language.URDU
        
        # Check for Urdu keywords
        words = text.split()
        urdu_word_count = sum(1 for word in words if any(urdu_kw in word for urdu_kw in self.urdu_keywords))
        
        # If more than half of the words contain Urdu keywords, consider it Urdu
        if len(words) > 0 and urdu_word_count / len(words) > 0.3:
            return Language.URDU
        
        # Default to English
        return Language.ENGLISH


class UrduTranslator:
    """
    Simple translator for common todo-related phrases in Urdu
    """
    
    def __init__(self):
        # English to Urdu translations for common phrases
        self.en_to_ur = {
            # Basic commands
            "add": "شامل کریں",
            "create": "تخلیق کریں",
            "update": "اپ ڈیٹ کریں",
            "delete": "حذف کریں",
            "remove": "ہٹائیں",
            "complete": "مکمل کریں",
            "done": "ہو گیا",
            "finished": "ختم ہو گیا",
            "list": "فہرست",
            "show": "دکھائیں",
            "view": "دیکھیں",
            "help": "مدد",
            
            # Todo related terms
            "todo": "کام",
            "task": "کام",
            "title": "عنوان",
            "priority": "اہمیت",
            "high": "زیادہ",
            "medium": "درمیانہ",
            "low": "کم",
            "completed": "مکمل",
            "pending": "زیر التوا",
            "urgent": "فوری",
            "important": "اہم",
            
            # Responses
            "success": "کامیابی",
            "failed": "ناکام",
            "error": "خرابی",
            "ok": "ٹھیک ہے",
            "yes": "جی ہاں",
            "no": "نہیں",
            "please": "براہ کرم",
            "thank you": "شکریہ",
            "sorry": "معاف کریں",
        }
        
        # Urdu to English translations
        self.ur_to_en = {v: k for k, v in self.en_to_ur.items()}
    
    def translate_to_urdu(self, text: str) -> str:
        """
        Translate English text to Urdu for common phrases
        """
        # For simplicity, we'll just return the original text with common phrases translated
        words = text.split()
        translated_words = []
        
        for word in words:
            # Check if the lowercase version of the word is in our translation dict
            clean_word = word.lower().strip('.,!?;:')
            if clean_word in self.en_to_ur:
                translated_words.append(self.en_to_ur[clean_word])
            else:
                translated_words.append(word)
        
        return ' '.join(translated_words)
    
    def translate_to_english(self, text: str) -> str:
        """
        Translate Urdu text to English for common phrases
        """
        # This is a simplified version - in practice, you'd need a more sophisticated approach
        # For now, we'll just return the original text
        return text


class MultilingualProcessor:
    """
    Main processor for multilingual support
    """
    
    def __init__(self):
        self.detector = LanguageDetector()
        self.translator = UrduTranslator()
    
    def process_input(self, text: str) -> Tuple[str, Language]:
        """
        Process input text and return normalized text with detected language
        """
        detected_lang = self.detector.detect_language(text)
        
        # If the input is in Urdu, we might want to normalize or translate it for processing
        # For now, we'll return the original text and detected language
        return text, detected_lang
    
    def generate_response(self, text: str, target_language: Language) -> str:
        """
        Generate response in the target language
        """
        if target_language == Language.URDU:
            return self.translator.translate_to_urdu(text)
        else:
            return text  # Return as-is for English