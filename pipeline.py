from agents import build_search_agent,build_reader_agent, writer_chain, critic_chain
import re
from tools import scrape_url

def run_research_pipeline(topic: str)->dict:
    state = {} 

    #search agent working
    print("\n" + "=" *50) 
    print("Step 1 - search agent is working...")
    print("\n" + "=" *50) 

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })

    state["search_results"] = search_result["messages"][-1].content 
    print("\n search result ",state['search_results']) 

#   STEP 2 : SCRAPING (reader agent)
#     
    print("\n"+"="*50)
    print("Step 2 - Reader agent is scrapping top resources...")
    print("="*50) 

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
            )]
    })
    state["scraped_content"] = reader_result["messages"][-1].content
    print("\nScraping completed.")
    print("\nScraped Content:\n", state["scraped_content"][:1000])


    #  Extract URLs from search results
    # urls = re.findall(r'https?://[^\s]+',state["search_results"])

    # print("Found URLs:", urls)

    # if len(urls)>0:

    #     print("\nStarting scrape...")

    #     state["scraped_content"] = scrape_url.invoke({
    #      "url": urls[0]
    #     })
    #     print("\nScraping completed.")

    # else:
    #     print("\nNo URLs found.")
    #     state["scraped_content"] = "No URL found."

    # print("\nscraped content\n",state['scraped_content'][:1000])  

   # STEP 3 : REPORT WRITING
    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report ...")
    print("\n"+"="*50)

    combined_research = ( 
        f"SEARCH_RESULTS: \n {state['search_results'][:3000]}\n\n"
        f"DETAILED_SCRAPED_CONTENT: \n {state['scraped_content'][:5000]}"
    ) 

    state["report"] = writer_chain.invoke({
        "topic": topic,
        "research": combined_research
    })

    print("\n Final Report\n ",state['report'])  

    # STEP 4 : CRITIC REVIEW
    print("\n"+" ="*50)
    print("step 4 - Critic is reviewing the report ...")
    print("\n"+"="*50)  

    state['feedback'] = critic_chain.invoke({
        "report": state['report']
    })

    print("\n critic report \n ",state['feedback']) 

    return state


if __name__== "__main__":
    topic = input("\n Enter a research topic: ")
    run_research_pipeline(topic) 