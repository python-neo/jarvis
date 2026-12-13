from ddgs import DDGS
from langchain_core.tools import StructuredTool

ddgs = DDGS ()


def get_ddgs_tools () -> list :
    """Return DDGS integration tools."""

    return [
        StructuredTool.from_function (
            func = ddgs.text,
            name = "ddgs_text"
        ),

        StructuredTool.from_function (
            func = ddgs.images,
            name = "ddgs_images"
        ),

        StructuredTool.from_function (
            func = ddgs.videos,
            name = "ddgs_videos"
        ),

        StructuredTool.from_function (
            func = ddgs.news,
            name = "ddgs_news"
        ),

        StructuredTool.from_function (
            func = ddgs.books,
            name = "ddgs_books"
        ),

        StructuredTool.from_function (
            func = ddgs.extract,
            name = "ddgs_extract"
        )
    ]