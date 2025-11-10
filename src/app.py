import streamlit as st
from utils import get_country_info
import utils


st.set_page_config(
    page_title="Capital City Explorer", page_icon="🌍", layout="centered"
)

CSS = """
<style>
/* Center the main card */
.card {
  border-radius: 12px;
  padding: 18px;
  background: linear-gradient(180deg, #ffffffcc, #f3f7ffcc);
  box-shadow: 0 6px 18px rgba(29, 78, 216, 0.08);
}
.flag-img {
  border-radius: 8px;
  max-width: 320px;
}
.meta {
  color: #334155;
}
</style>
"""

st.markdown(CSS, unsafe_allow_html=True)

st.markdown("## 🌍 Capital City Explorer")
st.markdown(
    "Find the capital, flag, population, continent and a short fun fact for any country (DBpedia-backed)."
)

# quick popular countries
with st.container():
    st.markdown("**Popular:**")
    pcols = st.columns([1, 1, 1, 1, 1, 1, 1, 1])
    popular = [
        "United States",
        "India",
        "China",
        "Japan",
        "Mali",
        "United Kingdom",
        "France",
        "Brazil",
    ]
    for i, pc in enumerate(popular):
        if pcols[i].button(pc):
            st.session_state["country_input"] = pc
            st.session_state["country"] = pc
            st.rerun()

# developer mode
dev_mode = st.sidebar.checkbox("Developer mode")

with st.form(key="search_form"):
    # keep country in session state so suggestion clicks can populate it
    if "country" not in st.session_state:
        st.session_state["country"] = ""

    country = st.text_input(
        "Enter a country name",
        value=st.session_state.get("country", ""),
        placeholder="e.g. Mali, Japan, United States",
        key="country_input",
    )

    # show inline autosuggest (selectbox) under the input
    suggestions = []
    if country and len(country) >= 1:
        try:
            suggestions = utils.suggest_countries(country, limit=8)
        except Exception:
            suggestions = []

    if suggestions:
        # selectbox provides keyboard navigation and is accessible
        choice = st.selectbox("Suggestions", [""] + suggestions, key="suggest_select")
        if choice:
            st.session_state["country_input"] = choice
            st.session_state["country"] = choice
            st.rerun()

    cols = st.columns([1, 0.3])
    with cols[1]:
        submit = st.form_submit_button("Search")

q = None
if (
    submit
    and st.session_state.get("country_input")
    and st.session_state.get("country_input").strip()
):
    q = st.session_state.get("country_input").strip()
elif submit and country and country.strip():
    q = country.strip()

if q:
    try:
        with st.spinner("Looking up country information..."):
            info = get_country_info(q)
    except Exception as e:
        st.error(f"Error when looking up country: {e}")
        if dev_mode:
            st.exception(e)
        info = None

    if not info:
        st.warning(
            "No country found for '%s'. Try a different name or a common English name (e.g. 'United States')."
            % q
        )
    else:
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        col1, col2 = st.columns((1, 2))
        with col1:
            if info.get("flag"):
                st.image(
                    info.get("flag"), width="stretch", caption=info.get("name")
                )
            else:
                st.info("No flag image available")

        with col2:
            st.subheader(info.get("name") or q)
            st.write("\n")
            st.markdown(f"**Capital:** {info.get('capital') or '—'}")
            pop = info.get("population")
            if pop:
                st.markdown(f"**Population:** {utils.format_population(pop)}")
            else:
                st.markdown("**Population:** —")
            st.markdown(f"**Continent:** {info.get('continent') or '—'}")
            if info.get("dbpedia_uri"):
                st.markdown(f"[DBpedia page]({info.get('dbpedia_uri')})")

        st.markdown("</div>", unsafe_allow_html=True)

        if info.get("abstract"):
            with st.expander("Fun facts & short description"):
                st.write(info.get("abstract"))

        st.caption("Data provided by DBpedia (dbpedia.org)")
else:
    st.info(
        "Type a country name above and press Search. Try 'Mali' or 'Japan' to get started."
    )
