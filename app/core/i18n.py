"""Internationalization (i18n) utilities for UMMISCO backend.

This module provides language detection and translation support.
"""
from fastapi import Request, Header
from typing import Literal

# Supported languages
SUPPORTED_LANGUAGES = ["fr", "en"]
DEFAULT_LANGUAGE = "fr"

Language = Literal["fr", "en"]


def get_language(request: Request) -> Language:
    """
    Detect the preferred language from the request.
    
    Checks in order:
    1. Accept-Language header
    2. Query parameter ?lang=en
    3. Default to French (fr)
    
    Returns:
        'fr' or 'en'
    """
    # Check query parameter
    if request.url.query:
        lang = request.query_params.get("lang")
        if lang in SUPPORTED_LANGUAGES:
            return lang
    
    # Check Accept-Language header
    accept_language = request.headers.get("accept-language", "")
    if accept_language:
        # Parse Accept-Language header (e.g., "fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7")
        for part in accept_language.split(","):
            lang = part.split(";")[0].split("-")[0].lower()
            if lang in SUPPORTED_LANGUAGES:
                return lang
    
    return DEFAULT_LANGUAGE


def get_translation(obj: any, field_name: str, language: Language) -> str | None:
    """
    Get the translated field value based on language.
    
    Args:
        obj: The ORM model or dict with fields
        field_name: The base field name (e.g., 'titre')
        language: 'fr' or 'en'
    
    Returns:
        The translated value, or the French value if English not available
    """
    if language == "fr":
        return getattr(obj, field_name, None)
    else:  # en
        translated_field = f"{field_name}_en"
        translated_value = getattr(obj, translated_field, None)
        # Fallback to French if English translation not available
        return translated_value if translated_value else getattr(obj, field_name, None)


def localize(obj: any, language: Language) -> dict:
    """
    Localize an object's translatable fields.
    
    Args:
        obj: The ORM model or dict
        language: 'fr' or 'en'
    
    Returns:
        Dictionary with localized fields
    """
    # List of fields that have translations
    translatable_fields = ["titre", "contenu"]
    
    result = {}
    for field in translatable_fields:
        if hasattr(obj, field):
            result[field] = get_translation(obj, field, language)
    
    # Include non-translatable fields as-is
    for key, value in obj.__dict__.items():
        if not key.startswith("_") and key not in translatable_fields:
            result[key] = value
    
    return result
