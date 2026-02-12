import streamlit as st

from mcp_agent import run_mcp_query_sync

st.set_page_config(page_title="Agno MCP Search UI", page_icon="🔎", layout="centered")

st.title("Agno MCP Search UI")
st.write("Run queries using Airbnb MCP or Firecrawl MCP from one interface.")

tool_options = {
    "Firecrawl (Web Search/Crawl)": "firecrawl",
    "Airbnb (Stay Search)": "airbnb",
}

selected_tool = st.selectbox("Choose MCP Source", list(tool_options.keys()))
query = st.text_area(
    "Search Query",
    placeholder="Example: Find top 3 recent AI news with links.",
    height=120,
)

if st.button("Search", type="primary"):
    if not query.strip():
        st.warning("Please enter a query.")
    else:
        with st.spinner("Fetching response..."):
            try:
                answer = run_mcp_query_sync(tool_options[selected_tool], query.strip())
            except Exception as exc:
                st.error(f"Request failed: {exc}")
            else:
                st.subheader("Result")
                st.markdown(answer or "_No response returned._")

st.markdown("---")
st.markdown(
    """
    <div style="text-align:center; font-size:14px;">
      Developed and Designed By <strong>Anurag Singh</strong> |
      <a href="https://github.com/anurag-m1" target="_blank">github.com/anurag-m1</a> |
      <a href="https://instagram.com/ca_anuragsingh" target="_blank">instagram.com/ca_anuragsingh</a>
    </div>
    """,
    unsafe_allow_html=True,
)
