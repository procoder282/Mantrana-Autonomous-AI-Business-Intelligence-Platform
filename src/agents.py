import os, sys
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, MessagesState, START, END
from langgraph.prebuilt import ToolNode, tools_condition
from src.tools import TOOLS

load_dotenv()
llm = ChatGroq(model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0)

def analyst(state):
    system = ("system", "You are a data analyst. Call tools for every part of the question. "
                        "Stop only when you have all the data.")
    return {"messages": [llm.bind_tools(TOOLS).invoke([system] + state["messages"])]}

def reporter(state):
    results = "\n".join(f"{m.name}: {m.content}" for m in state["messages"] if m.type == "tool")
    prompt = ("Answer using only these results. Currency is GBP. "
              "If they cannot answer the question, say so.\n"
              f"Question: {state['messages'][0].content}\nResults:\n{results}")
    return {"messages": [llm.invoke(prompt)]}

graph = StateGraph(MessagesState)
graph.add_node("analyst", analyst)
graph.add_node("tools", ToolNode(TOOLS))
graph.add_node("reporter", reporter)
graph.add_edge(START, "analyst")
graph.add_conditional_edges("analyst", tools_condition, {"tools": "tools", END: "reporter"})
graph.add_edge("tools", "analyst")
app = graph.compile()

if __name__ == "__main__":
    out = app.invoke({"messages": [("user", sys.argv[1])]})
    for m in out["messages"]:
        for call in getattr(m, "tool_calls", []):
            print("Tool:", call["name"])
    print(out["messages"][-1].content)