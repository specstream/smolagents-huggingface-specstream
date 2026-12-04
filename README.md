# Hugging Face smolagents tools for live web search and page reading

Two smolagents `Tool` classes that give a `CodeAgent` or `ToolCallingAgent` the live web through [SpecStream](https://specstream.ai/integrations/smolagents?src=gh-smolagents), the live web data engine: search at $1 per 1,000 calls on the fast tier (937 ms median over 6,548 live calls in the 7 days to December 1, 2026), and page reading at $0.80 per 1,000 pages. A page with no text is not charged.

| File | What it is |
|---|---|
| `specstream_tools.py` | `SpecStreamSearchTool` (`web_search`) and `SpecStreamReadTool` (`read_pages`), each returning Markdown |
| `agent.py` | A `CodeAgent` on Hugging Face Inference Providers with both tools |
| `specstream_api.py` | The two calls underneath, `search()` and `extract()`, standard library only |

## Run it

Get a key under Agents & API at [specstream.ai/workspace](https://specstream.ai/workspace). A new account gets $2 of credit with no card: 2,000 fast searches or 2,500 pages read.

```bash
git clone https://github.com/specstream/smolagents-huggingface-specstream
cd smolagents-huggingface-specstream
python specstream_api.py check          # live, no key, no cost

pip install -r requirements.txt
export SPECSTREAM_API_KEY=your_key HF_TOKEN=your_hf_token
python agent.py "Which US states passed AI hiring laws in 2026?"
```

`AGENT_MODEL` picks a model on Inference Providers; without it smolagents uses its default. `LiteLLMModel`, `OpenAIServerModel` or a local `TransformersModel` work in its place.

## In your own agent

```python
from smolagents import CodeAgent, InferenceClientModel
from specstream_tools import SpecStreamReadTool, SpecStreamSearchTool

agent = CodeAgent(tools=[SpecStreamSearchTool(), SpecStreamReadTool()], model=InferenceClientModel())
agent.run("Compare the 2026 list prices of the three largest US cloud GPU providers, with sources.")
```

Inside a `CodeAgent` the tools are Python functions the model calls from its code: `web_search(query="...", num=5)` and `read_pages(urls=[...])`. `web_search` takes the place of the built in DuckDuckGo search tool with the same name.

## What the tools return

`web_search` returns each result's `title`, `url`, `published` date and a `snippet` of the page lines that best match the question. `read_pages` returns each page's main text as Markdown, without menus, footers or ads, with `title`, `published` and a `status`: `ok`, `blocked`, `not_found`, `empty`, `unsupported` or `invalid_url`. PDFs, Word and Excel files come back as text. When a live page is slow or refuses, the text comes from SpecStream's own dated copy, marked `read_from: archive`.

`python specstream_api.py check` runs live with no key and costs nothing: it reaches the API, counts the 70 drop-in APIs that answer there and searches the ready data lists. With `SPECSTREAM_API_KEY` set it also runs one fast search.

## Prices

| | Price |
|---|---|
| Fast web search | $1 per 1,000 searches |
| Web search, full engine | $5 per 1,000 searches |
| Extract API | $0.80 per 1,000 pages |
| Deep Search | 5¢, 15¢ or $1 a row; duplicates and rows a page contradicts are free |
| Free credit when you sign up | $2, which is 2,000 fast searches, no card |
| [Monthly Pro Pass](https://specstream.ai/v1/billing/credit-plans/checkout?plan=starter) | $49 a month: 5,000 ready list rows a month across every list and $49 of API credit |

## More

* SpecStream for agent builders: [specstream.ai/for/agent-builders](https://specstream.ai/for/agent-builders)
* MCP server setup for every client: [specstream.ai/docs/mcp](https://specstream.ai/docs/mcp)
* Prices: [specstream.ai/pricing](https://specstream.ai/pricing)
* More starters: [github.com/specstream](https://github.com/specstream)

## Compare and switch

* Side by side: [SerpApi alternative](https://specstream.ai/alternatives/serpapi), [Exa alternative](https://specstream.ai/alternatives/exa), [Tavily alternative](https://specstream.ai/alternatives/tavily), [Firecrawl alternative](https://specstream.ai/alternatives/firecrawl)
* Every request ready to run in Postman: [SpecStream API collection](https://www.postman.com/specstream-9463290/specstream/collection/b1o0cmn/specstream-api)
* EU compliance data on the same key: [DORA Register of Information template](https://specstream.ai/dora-register-of-information-template), [NIS2 vendor monitoring](https://specstream.ai/nis2-vendor-monitoring), [EU AI Act vendor inventory](https://specstream.ai/eu-ai-act-vendor-inventory) and [due diligence answers](https://specstream.ai/compliance-ddq)
* Ready datasets searched in plain words: [dataset finder](https://specstream.ai/tools/dataset-finder), and open samples with DOIs: [SpecStream tools](https://zenodo.org/records/23904369) and [Open Web Authority 100K](https://zenodo.org/records/24798026)
* Current offers: [specstream.ai/deals](https://specstream.ai/deals)
* Monthly plans: Starter $49, Growth $199 and Scale $499, each fee paid back as API credit; Enterprise from $2,500 a month. Every new account starts with $2 of credit, no card: [specstream.ai/pricing](https://specstream.ai/pricing)

## License

MIT
