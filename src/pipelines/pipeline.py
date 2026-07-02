from src.agents.agents import (
    build_search_agent,
    build_reader_agent,
    writer_chain,
    critic_chain
)


def run_research_pipeline(topic: str) -> dict:

    state = {}

    # =====================================================
    # STEP 1 : SEARCH AGENT
    # =====================================================

    print("\n" + "=" * 60)
    print("STEP 1 - SEARCH AGENT")
    print("=" * 60)

    search_agent = build_search_agent()

    search_result = search_agent.invoke({
        "messages": [
            (
                "user",
                f"""
                Use the web_search tool.

                Search about: {topic}

                Return all titles, URLs and snippets.
                """
            )
        ]
    })

    # Debug Output
    print("\nSEARCH AGENT MESSAGES\n")

    for msg in search_result["messages"]:
        print(type(msg))
        print(msg)
        print("=" * 60)

    state["search_results"] = search_result["messages"][-1].content

    print("\nSEARCH RESULTS:\n")
    print(state["search_results"])

    # =====================================================
    # STEP 2 : READER AGENT
    # =====================================================

    print("\n" + "=" * 60)
    print("STEP 2 - READER AGENT")
    print("=" * 60)

    reader_agent = build_reader_agent()

    reader_result = reader_agent.invoke({
        "messages": [
            (
                "user",
                f"""
                Search Results:

                {state["search_results"]}

                Extract the best URL.

                Then call scrape_url(url).

                Return only the scraped article content.
                """
            )
        ]
    })

    state["scraped_content"] = reader_result["messages"][-1].content

    print("\nSCRAPED CONTENT:\n")
    print(state["scraped_content"])

    # =====================================================
    # STEP 3 : WRITER
    # =====================================================

    print("\n" + "=" * 60)
    print("STEP 3 - WRITER AGENT")
    print("=" * 60)

    research_combined = f"""
SEARCH RESULTS:
{state['search_results']}

SCRAPED CONTENT:
{state['scraped_content']}
"""

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": research_combined
    })

    print("\nFINAL REPORT:\n")
    print(state["report"])

    # =====================================================
    # STEP 4 : CRITIC
    # =====================================================

    print("\n" + "=" * 60)
    print("STEP 4 - CRITIC AGENT")
    print("=" * 60)

    state["feedback"] = critic_chain.invoke({
        "report": state["report"]
    })

    print("\nCRITIC FEEDBACK:\n")
    print(state["feedback"])

    return state