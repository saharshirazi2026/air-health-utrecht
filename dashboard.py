import streamlit as st
import geopandas as gpd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Air and Health in Utrecht", layout="wide")


@st.cache_data
def load_data():
    return gpd.read_file("dashboard_data.geojson")


data = load_data()


@st.cache_data
def load_missing():
    areas = gpd.read_file("buurten_utrecht.geojson").to_crs(4326)
    return areas[~areas["buurtcode"].isin(data["neighbourhood_code"])]


missing = load_missing()

st.title("Money trouble, not air pollution, goes with poorer health in Utrecht")
st.caption(
    "Dashboard for GGD Utrecht · 106 neighbourhoods · health 2024, NO2 2025, trees 2020")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Neighbourhoods", len(data))
c2.metric("Good health (avg)", f"{data['good_health_pct'].mean():.1f}%")
c3.metric("NO2 (avg)", f"{data['no2'].mean():.1f} µg/m³")
c4.metric("Money trouble (avg)", f"{data['money_trouble_pct'].mean():.1f}%")

tab1, tab2, tab3 = st.tabs(["Dashboard", "Visual essay", "Interactive story"])

with tab1:
    st.subheader("Which factor goes with health?")

    factors = {
        "Air pollution (NO2)": ("no2", "Reds", "NO2 (µg/m³)"),
        "Trees": ("trees_per_ha", "Greens", "Trees per hectare"),
        "Money trouble": ("money_trouble_pct", "YlOrBr", "Money trouble (%)"),
    }
    choice = st.radio("Compare health with:", list(
        factors.keys()), horizontal=True)
    column, colours, label = factors[choice]

    geo = data.__geo_interface__
    maps = make_subplots(
        rows=1, cols=2,
        specs=[[{"type": "map"}, {"type": "map"}]],
        subplot_titles=["Good health (%)", label],
        horizontal_spacing=0,
    )
    maps.add_trace(go.Choroplethmap(
        geojson=geo, featureidkey="id", locations=data.index,
        z=data["good_health_pct"], colorscale="Blues", marker_opacity=0.8,
        text=data["neighbourhood_name"],
        hovertemplate="<b>%{text}</b><br>Good health: %{z:.1f}%<extra></extra>",
        colorbar=dict(x=-0.05, xanchor="right",
                      title="", len=0.9, thickness=15,
                      tickvals=[data["good_health_pct"].min(
                      ), data["good_health_pct"].max()],
                      ticktext=["Low", "High"]),
    ), row=1, col=1)

    maps.add_trace(go.Choroplethmap(
        geojson=missing.__geo_interface__, featureidkey="id", locations=missing.index,
        z=[1] * len(missing), colorscale=[[0, "lightgrey"], [1, "lightgrey"]],
        showscale=False, marker_opacity=0.8,
        text=missing["buurtnaam"],
        hovertemplate="<b>%{text}</b><br>No health data: almost nobody lives here<extra></extra>",
    ), row=1, col=1)

    maps.add_trace(go.Choroplethmap(
        geojson=geo, featureidkey="id", locations=data.index,
        z=data[column], colorscale=colours, marker_opacity=0.8,
        text=data["neighbourhood_name"],
        hovertemplate="<b>%{text}</b><br>" +
        label + ": %{z:.1f}<extra></extra>",
        colorbar=dict(x=1.02, xanchor="left", title="", len=0.9, thickness=15,
                      tickvals=[data[column].min(), data[column].max()],
                      ticktext=["Low", "High"]),
    ), row=1, col=2)
    maps.update_maps(style="carto-positron",
                     center={"lat": 52.084, "lon": 5.083}, zoom=10.3)
    maps.update_layout(height=520, margin=dict(l=50, r=50, t=30, b=0))
    st.plotly_chart(maps, width="stretch")

    st.caption(
        "Grey areas on the health map have no health data, because almost nobody lives there.")
    with st.expander("5 areas not included"):
        st.markdown("""
These 5 areas are not in the dashboard. They are business areas or a lake area where almost nobody lives
(0 to 95 residents), so there is no health data for them.

- Bedrijventerrein en omgeving
- Bedrijventerrein De Wetering
- Bedrijvengebied Strijkviertel
- Bedrijvengebied Papendorp
- Haarrijn (lake and recreation area)
""")

    r = data[column].corr(data["good_health_pct"])
    titles = {
        "Air pollution (NO2)": "Dirtier air does not go with poorer health",
        "Trees": "Greener neighbourhoods are not healthier",
        "Money trouble": "More money trouble goes with poorer health",
    }
    if abs(r) < 0.2:
        strength = "no link"
    elif abs(r) < 0.4:
        strength = "weak link"
    elif abs(r) < 0.6:
        strength = "medium link"
    else:
        strength = "strong link"
    st.subheader(f"{titles[choice]} ({strength}, r = {r:.2f})")

    notes = {
        "Air pollution (NO2)": "The air is about the same in most neighbourhoods. Places with dirtier air are not less healthy than places with cleaner air.",
        "Trees": "Green neighbourhoods are not healthier. The few very green places with poor health are also places where many people have money problems.",
        "Money trouble": "This is the clearest pattern. Where more people struggle to pay their bills, fewer people feel healthy. Overvecht stands out.",
    }
    st.write(notes[choice])

    fig_scatter = px.scatter(
        data, x=column, y="good_health_pct",
        hover_name="neighbourhood_name",
        labels={column: label, "good_health_pct": "Good health (%)"},
        height=400,
    )
    st.plotly_chart(fig_scatter, width="stretch")

with tab2:
    st.header("1. The question")
    st.markdown(
        "In some Utrecht neighbourhoods, almost 9 in 10 adults say their health is good. "
        "In others, it is only about 6 in 10. **Why is there such a big difference?** "
        "Is it the air people breathe, the green around them, or something else?"
    )
    essay_map = px.choropleth_map(
        data, geojson=data.geometry, locations=data.index,
        color="good_health_pct", color_continuous_scale="Blues",
        hover_name="neighbourhood_name",
        labels={"good_health_pct": "Good health (%)"},
        map_style="carto-positron", center={"lat": 52.084, "lon": 5.083},
        zoom=10.6, opacity=0.8, height=550,
    )
    essay_map.update_layout(margin=dict(l=0, r=0, t=0, b=0))
    essay_map.update_coloraxes(colorbar_tickvals=[data["good_health_pct"].min(), data["good_health_pct"].max()],
                               colorbar_ticktext=["Low", "High"])
    st.plotly_chart(essay_map, width="stretch")
    st.caption(
        "Darker blue = more people in good health. The palest areas are in Overvecht, in the north.")

    st.header("2. Is it the air?")
    st.markdown(
        "Air pollution (NO2) is a known health risk. But in Utrecht, the air is quite similar "
        "in most neighbourhoods. And neighbourhoods with dirtier air **do not** report worse health."
    )
    essay_air = px.scatter(
        data, x="no2", y="good_health_pct",
        hover_name="neighbourhood_name",
        labels={"no2": "NO2 (µg/m³)", "good_health_pct": "Good health (%)"},
        range_y=[54, 90],
        height=420,
    )
    essay_air.update_traces(marker=dict(color="#C0392B", size=9, opacity=0.7))
    st.plotly_chart(essay_air, width="stretch")
    st.caption(
        "Each dot is a neighbourhood. The dots form a cloud with no clear direction (r = 0.12).")

    st.header("3. Is it the green?")
    st.markdown(
        "Many people think green neighbourhoods are healthier. But in Utrecht, the greenest "
        "neighbourhoods are **not** healthier. Some of the greenest places even have the poorest health. "
        "The next part shows why."
    )
    essay_trees = px.scatter(
        data, x="trees_per_ha", y="good_health_pct",
        hover_name="neighbourhood_name",
        labels={"trees_per_ha": "Trees per hectare",
                "good_health_pct": "Good health (%)"},
        range_y=[54, 90],
        height=420,
    )
    essay_trees.update_traces(marker=dict(
        color="#27AE60", size=9, opacity=0.7))
    st.plotly_chart(essay_trees, width="stretch")
    st.caption(
        "Each dot is a neighbourhood. The very green neighbourhoods on the right have low health (r = -0.39).")

    st.header("4. It is money")
    st.markdown(
        "Money tells a very different story. Where more people struggle to pay their bills, "
        "**fewer people feel healthy**. This is the strongest pattern in the data. "
        "It also explains the trees: 8 of the 9 greenest neighbourhoods have a lot of money trouble."
    )
    essay_money = px.scatter(
        data, x="money_trouble_pct", y="good_health_pct",
        hover_name="neighbourhood_name",
        labels={
            "money_trouble_pct": "Money trouble (%)", "good_health_pct": "Good health (%)"},
        range_y=[54, 90],
        height=420,
    )
    essay_money.update_traces(marker=dict(
        color="#B87333", size=10, opacity=0.85, line=dict(color="#6E4420", width=1)))
    st.plotly_chart(essay_money, width="stretch")
    st.caption("Each dot is a neighbourhood. The dots go clearly downwards: more money trouble, less good health (r = -0.70).")

    st.subheader("And the air, once we take money into account?")
    st.markdown(
        "Because money matters so much, we look at the air again, now with the dots coloured by money trouble. "
        "In the low and medium groups there is still no clear link with the air. "
        "In the high group, dirtier neighbourhoods are even a bit **healthier** (r = 0.42). "
        "This is probably not because of the air: these neighbourhoods have fewer people over 65, "
        "and in this group, neighbourhoods with more older people report poorer health."
    )
    essay_air_groups = px.scatter(
        data, x="no2", y="good_health_pct", color="money_group",
        category_orders={"money_group": ["low", "medium", "high"]},
        color_discrete_map={"low": "#FDD49E",
                            "medium": "#FC8D59", "high": "#B30000"},
        hover_name="neighbourhood_name",
        labels={"no2": "NO2 (µg/m³)", "good_health_pct": "Good health (%)",
                "money_group": "Money trouble"},
        range_y=[54, 90],
        height=420,
    )
    essay_air_groups.update_traces(marker=dict(size=9, opacity=0.8))
    st.plotly_chart(essay_air_groups, width="stretch")

    st.header("5. What this means for the GGD")
    st.markdown("""
**The answer:** In Utrecht, neighbourhoods with dirtier air do **not** report worse health.
Green neighbourhoods are not healthier either. What goes with poor health is **money trouble**.

**Advice:** To improve health in neighbourhoods, focus first on places where many people
struggle to make ends meet, such as **Overvecht**.

**Keep in mind:** These numbers show what goes together, not what causes what.
The data is from different years, and the air data is on a 1 km grid, so small differences between neighbourhoods are lost.
""")

with tab3:
    st.header("Explore your own neighbourhood")
    st.markdown(
        "Choose a neighbourhood and see how it compares with the average of Utrecht.")

    names = sorted(data["neighbourhood_name"])
    picked = st.selectbox("Neighbourhood:", names,
                          index=names.index("Neckardreef en omgeving"))
    row = data[data["neighbourhood_name"] == picked].iloc[0]

    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Good health", f"{row['good_health_pct']:.1f}%",
              f"{row['good_health_pct'] - data['good_health_pct'].mean():+.1f} vs Utrecht")
    k2.metric("NO2", f"{row['no2']:.1f} µg/m³",
              f"{row['no2'] - data['no2'].mean():+.1f} vs Utrecht", delta_color="inverse")
    k3.metric("Trees per hectare", f"{row['trees_per_ha']:.0f}",
              f"{row['trees_per_ha'] - data['trees_per_ha'].mean():+.0f} vs Utrecht")
    k4.metric("Money trouble", f"{row['money_trouble_pct']:.1f}%",
              f"{row['money_trouble_pct'] - data['money_trouble_pct'].mean():+.1f} vs Utrecht", delta_color="inverse")
    k5.metric("People over 65", f"{row['age65_pct']:.0f}%",
              f"{row['age65_pct'] - data['age65_pct'].mean():+.1f} vs Utrecht", delta_color="off")
    st.caption(
        "Age also plays a role: a very young neighbourhood can look healthy even with money trouble.")

    st.subheader("Where does your neighbourhood stand?")
    rank = (data["good_health_pct"] > row["good_health_pct"]).sum() + 1
    st.write(f"**{picked}** is in the group with **{row['money_group']}** money trouble. "
             f"For good health it is number **{rank}** of {len(data)} (1 = healthiest).")

    story = px.scatter(data, x="money_trouble_pct", y="good_health_pct",
                       hover_name="neighbourhood_name",
                       labels={
                           "money_trouble_pct": "Money trouble (%)", "good_health_pct": "Good health (%)"},
                       range_x=[0, 35], range_y=[54, 90], height=450)
    story.update_traces(marker=dict(color="lightgrey", size=8))
    story.add_scatter(x=[row["money_trouble_pct"]], y=[row["good_health_pct"]],
                      mode="markers+text", text=[picked], textposition="top left",
                      marker=dict(color="#B30000", size=16,
                                  line=dict(color="black", width=2)),
                      hoverinfo="skip", showlegend=False)
    st.plotly_chart(story, width="stretch")
    st.caption(
        "Each dot is a neighbourhood. The big red dot is the one you chose.")

    st.subheader("Where is it in Utrecht?")
    is_picked = (data["neighbourhood_name"] == picked).astype(int)
    where = go.Figure(go.Choroplethmap(
        geojson=data.__geo_interface__, featureidkey="id", locations=data.index,
        z=is_picked, colorscale=[[0, "lightgrey"], [1, "#B30000"]], zmin=0, zmax=1,
        showscale=False, marker_opacity=0.8,
        text=data["neighbourhood_name"],
        hovertemplate="<b>%{text}</b><extra></extra>",
    ))
    where.update_layout(map_style="carto-positron", map_center={"lat": 52.084, "lon": 5.083},
                        map_zoom=10.6, height=550, margin=dict(l=0, r=0, t=0, b=0))
    st.plotly_chart(where, width="stretch")
    st.caption("The red area is the neighbourhood you chose.")

with st.sidebar:
    st.header("About this dashboard")
    st.markdown("""
**Question:** Do Utrecht neighbourhoods with more polluted air report worse health, even when income is taken into account?
 
**For:** GGD Utrecht public health team.
 
**How to use:** Choose a factor with the buttons. The left map shows health, the right map shows the factor. Hover over a neighbourhood to see its name and numbers.
""")
    st.divider()
    st.subheader("About the data")
    st.markdown("""
- **Health and money trouble:** [RIVM/CBS health survey per neighbourhood, 2024](https://data.overheid.nl/dataset/70128-gezondheid-per-wijk-en-buurt--2012-2016-2020-2022-2024--indeling-2024-)
- **Air (NO2):** [RIVM air map, 2025](https://data.overheid.nl/en/dataset/65788-stikstofdioxide--no2--grootschalige-concentratiekaarten-nederland--inspire-as-is-dataset-)
- **Trees:** [municipality of Utrecht tree register, 2020](https://data.overheid.nl/dataset/utrecht-bomen)
- **Neighbourhood borders:** [CBS, 2024](https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart-2024)
""")
    with st.expander("Limitations"):
        st.markdown("""
- The data comes from different years, because not every source was available for the same year. We assume this has little effect: the number of trees changes slowly, and air quality usually changes little from one year to the next.
- Only public trees are counted, not trees in gardens.
- The results show which things go together, not what causes what.
""")
