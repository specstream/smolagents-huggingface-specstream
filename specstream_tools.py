"""SpecStream as two smolagents Tools: live web search and page reading, each returning Markdown the model reads.

    from specstream_tools import SpecStreamSearchTool, SpecStreamReadTool
    agent = CodeAgent(tools=[SpecStreamSearchTool(), SpecStreamReadTool()], model=...)
"""

from smolagents import Tool

from specstream_api import extract, search


class SpecStreamSearchTool(Tool):
    name = "web_search"
    description = ("Searches the live web with SpecStream. Returns up to `num` results as Markdown, each with its title, "
                   "url, publish date and the page lines that best match the query.")
    inputs = {
        "query": {"type": "string", "description": "The question in everyday words, in any language."},
        "num": {"type": "integer", "description": "How many results, 1 to 10.", "nullable": True},
    }
    output_type = "string"

    def forward(self, query: str, num: int | None = None) -> str:
        sources = search(query, num=max(1, min(num or 10, 10)))["sources"]
        if not sources:
            return "No results. Try other words."
        return "\n\n".join(f"## [{s.get('title') or s['url']}]({s['url']})\n"
                           f"{'Published ' + s['published'] + '. ' if s.get('published') else ''}{s.get('snippet') or ''}"
                           for s in sources)


class SpecStreamReadTool(Tool):
    name = "read_pages"
    description = ("Reads the main text of 1 to 20 web pages or documents (PDF, Word, Excel) with SpecStream and returns "
                   "each as Markdown under its url, without menus, footers or ads.")
    inputs = {"urls": {"type": "array", "description": "The full addresses of the pages to read."}}
    output_type = "string"

    def forward(self, urls: list) -> str:
        pages = extract([str(u) for u in urls], max_chars=12000)
        return "\n\n".join(f"# {p['url']} ({p.get('status')})\n{p.get('text') or ''}" for p in pages)
