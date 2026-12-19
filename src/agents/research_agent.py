import json
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

from src.orchestrator.state import AEGISState


class ResearchAgent:
    """
    Research Agent responsible for collecting
    information from configured research sources.
    """

    API_URL = "https://en.wikipedia.org/w/api.php"

    def search(self, query: str, limit: int = 3) -> list[dict]:

        if not query.strip():
            raise ValueError("Research query cannot be empty.")

        params = {
            "action": "query",
            "generator": "search",
            "gsrsearch": query,
            "gsrlimit": limit,
            "prop": "extracts",
            "exintro": True,
            "explaintext": True,
            "exchars": 1000,
            "format": "json"
        }

        url = f"{self.API_URL}?{urlencode(params)}"

        request = Request(
            url,
            headers={
                "User-Agent": "AEGISResearchAssistant/1.0"
            }
        )

        try:
            with urlopen(request, timeout=15) as response:
                data = json.loads(response.read().decode("utf-8"))

            pages = data.get("query", {}).get("pages", {})

            results = []

            for page in pages.values():

                title = page.get("title", "")

                results.append({
                    "title": title,
                    "content": page.get("extract", ""),
                    "source": (
                        "https://en.wikipedia.org/wiki/"
                        + title.replace(" ", "_")
                    )
                })

            return results

        except (URLError, HTTPError, TimeoutError, ValueError) as error:
            raise RuntimeError(
                f"Research source unavailable: {error}"
            ) from error


def run_research_agent(state: AEGISState) -> AEGISState:
    """
    Executes research using the AEGIS shared state.
    """

    agent = ResearchAgent()

    query = state["user_query"]

    state["execution_status"] = "running"

    try:
        research_results = agent.search(query, limit=3)

        state["research_results"] = research_results

        if not research_results:
            state["errors"].append(
                "No research results were found."
            )

    except RuntimeError as error:

        state["errors"].append(str(error))

        raise

    return state