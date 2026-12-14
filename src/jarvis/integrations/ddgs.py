from ddgs import DDGS
from ddgs.exceptions import DDGSException
from langchain_core.tools import StructuredTool

ddgs = DDGS ()


def _search (search_method, query : str) :
    try :
        return search_method (query)
    except DDGSException as error :
        if str (error).casefold () == "no results found." :
            return f"No search results were found for: {query}"

        return f"Web search failed: {error}"


def _text (query : str) :
    """Search the web for relevant pages."""

    return _search (ddgs.text, query)


def _images (query : str) :
    """Search the web for images."""

    return _search (ddgs.images, query)


def _videos (query : str) :
    """Search the web for videos."""

    return _search (ddgs.videos, query)


def _news (query : str) :
    """Search the web for recent news."""

    return _search (ddgs.news, query)


def _books (query : str) :
    """Search for books."""

    return _search (ddgs.books, query)


def _extract (url : str) :
    """Extract readable content from a web page URL."""

    try :
        return ddgs.extract (url)
    except DDGSException as error :
        return f"Web page extraction failed: {error}"


def get_ddgs_tools () -> list :
    """Return DDGS integration tools."""

    return [
        StructuredTool.from_function (
            func = _text,
            name = "ddgs_text",
            description = _text.__doc__
        ),

        StructuredTool.from_function (
            func = _images,
            name = "ddgs_images",
            description = _images.__doc__
        ),

        StructuredTool.from_function (
            func = _videos,
            name = "ddgs_videos",
            description = _videos.__doc__
        ),

        StructuredTool.from_function (
            func = _news,
            name = "ddgs_news",
            description = _news.__doc__
        ),

        StructuredTool.from_function (
            func = _books,
            name = "ddgs_books",
            description = _books.__doc__
        ),

        StructuredTool.from_function (
            func = _extract,
            name = "ddgs_extract",
            description = _extract.__doc__
        )
    ]