from langchain_core.tools import tool
from wikipediaapi import Wikipedia

wikipedia = Wikipedia (
    user_agent = "Jarvis/1.0 (neointhematrix25@gmail.com)",
    language = "en"
)


def serialize_sections (sections : list) -> list :
    """Convert Wikipedia section objects into dictionaries."""

    return [
        {
            "title" : section.title,
            "level" : section.level,
            "text" : section.text,
            "sections" : serialize_sections (section.sections)
        }
        for section in sections
    ]

@tool
def get_wikipedia_page (title : str) -> dict :
    """Retrieve Wikipedia article metadata and section structure."""

    page = wikipedia.page (title)

    if not page.exists () :
        return {}

    return {
        "pageid" : page.pageid,
        "url" : page.fullurl,
        "language" : page.language,
        "variant" : page.variant,
        "title" : page.title,
        "namespace" : page.namespace,
        "coordinates" : [
            str (coordinate)
            for coordinate in page.coordinates
        ],
        "sections" : serialize_sections (page.sections),
        "summary" : page.summary
    }

@tool
def get_page_content (title : str) -> str :
    """Retrieve the complete text of a Wikipedia article."""

    page = wikipedia.page (title)

    if not page.exists () :
        return ""

    return page.text

@tool
def get_page_section (title : str, section_title : str) -> dict :
    """Retrieve a specific Wikipedia article section."""

    page = wikipedia.page (title)

    if not page.exists () :
        return {}

    section = page.section_by_title (section_title)

    if section is None :
        return {}

    return {
        "title" : section.title,
        "text" : section.full_text (2),
        "sections" : serialize_sections (section.sections)
    }

def get_wikipedia_tools () :
    return [
        get_wikipedia_page,
        get_page_content,
        get_page_section
    ]