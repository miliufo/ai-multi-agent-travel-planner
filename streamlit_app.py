import streamlit as st

from app.graph.travel_graph import travel_graph


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="AI Multi-Agent Travel Planner",
    page_icon="🌍",
    layout="wide",
)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.title("🌍 AI Multi-Agent Travel Planner")

st.markdown(
    """
    Plan smarter trips with AI agents that:

    - build an initial travel plan
    - validate your budget
    - replan when necessary
    - create a final day-by-day itinerary
    """
)

st.divider()


# --------------------------------------------------
# USER INPUT
# --------------------------------------------------

st.subheader("✈️ Trip Details")

col1, col2 = st.columns(2)

with col1:
    origin = st.text_input(
        "Origin",
        placeholder="e.g. Bratislava"
    )

    days = st.number_input(
        "Number of days",
        min_value=1,
        max_value=30,
        value=4,
        step=1
    )


with col2:
    destination = st.text_input(
        "Destination",
        placeholder="e.g. Rome"
    )

    budget = st.number_input(
        "Total budget (€)",
        min_value=1,
        value=350,
        step=10
    )


st.divider()


# --------------------------------------------------
# GENERATE BUTTON
# --------------------------------------------------

generate_button = st.button(
    "🚀 Generate Travel Plan",
    use_container_width=True,
    type="primary"
)


# --------------------------------------------------
# RUN MULTI-AGENT WORKFLOW
# --------------------------------------------------

if generate_button:

    if not origin.strip() or not destination.strip():

        st.error(
            "Please enter both an origin and a destination."
        )

    elif origin.strip().lower() == destination.strip().lower():

        st.warning(
            "Origin and destination should be different."
        )

    else:

        initial_state = {
            "origin": origin.strip(),
            "destination": destination.strip(),
            "days": int(days),
            "budget": float(budget),

            "travel_plan": "",
            "budget_review": "",
            "budget_status": "",

            "revised_plan": "",

            "replan_count": 0,
            "max_replans": 2,

            "final_itinerary": "",
        }

        try:

            with st.spinner(
                "AI agents are planning, checking, and optimizing your trip..."
            ):

                result = travel_graph.invoke(
                    initial_state
                )


            # --------------------------------------------------
            # SUCCESS HEADER
            # --------------------------------------------------

            st.success(
                "✅ Your travel plan has been generated."
            )

            st.subheader(
                f"📍 {origin} → {destination}"
            )

            metric_col1, metric_col2, metric_col3 = st.columns(3)

            with metric_col1:
                st.metric(
                    "Duration",
                    f"{days} days"
                )

            with metric_col2:
                st.metric(
                    "Budget",
                    f"€{budget}"
                )

            with metric_col3:
                st.metric(
                    "Replans",
                    result["replan_count"]
                )


            # --------------------------------------------------
            # BUDGET STATUS
            # --------------------------------------------------

            status = result["budget_status"]

            if status == "FEASIBLE":

                st.success(
                    "💚 Budget Status: FEASIBLE"
                )

            elif status == "TIGHT":

                st.warning(
                    "🟡 Budget Status: TIGHT"
                )

            elif status == "NOT_FEASIBLE":

                st.error(
                    "🔴 Budget Status: NOT FEASIBLE"
                )

            else:

                st.info(
                    f"Budget Status: {status}"
                )


            st.divider()


            # --------------------------------------------------
            # FINAL ITINERARY
            # --------------------------------------------------

            st.header(
                "📅 Final Itinerary"
            )

            st.markdown(
                result["final_itinerary"]
            )


            st.divider()


            # --------------------------------------------------
            # AGENT DETAILS
            # --------------------------------------------------

            st.subheader(
                "🤖 Agent Workflow"
            )

            with st.expander(
                "🧭 Planner Agent",
                expanded=False
            ):

                st.markdown(
                    result["travel_plan"]
                )


            with st.expander(
                "💰 Budget Agent",
                expanded=False
            ):

                st.markdown(
                    result["budget_review"]
                )


            if result["revised_plan"]:

                with st.expander(
                    "🔄 Replanner Agent",
                    expanded=False
                ):

                    st.markdown(
                        result["revised_plan"]
                    )


            # --------------------------------------------------
            # WORKFLOW INFORMATION
            # --------------------------------------------------

            with st.expander(
                "🧠 How the Multi-Agent System Works",
                expanded=False
            ):

                st.markdown(
                    """
                    **Workflow**

                    `User Input`

                    ↓

                    **Planner Agent**

                    Creates the initial travel plan.

                    ↓

                    **Budget Agent**

                    Evaluates whether the plan fits the requested budget.

                    ↓

                    **Supervisor / Conditional Router**

                    Decides whether the plan can continue or needs revision.

                    ↓

                    **Replanner Agent**

                    Runs when the budget is not feasible and attempts to reduce costs.

                    ↓

                    **Budget Agent**

                    Reviews the revised plan again.

                    ↓

                    **Itinerary Agent**

                    Creates the final day-by-day travel itinerary.

                    The system allows a maximum of **2 replanning attempts**
                    to prevent infinite loops.
                    """
                )


            # --------------------------------------------------
            # DISCLAIMER
            # --------------------------------------------------

            st.divider()

            st.caption(
                "⚠️ Travel costs and recommendations are AI-generated estimates. "
                "The system currently does not use real-time flight, hotel, "
                "transportation, or attraction pricing."
            )


        except Exception as error:

            st.error(
                "An error occurred while generating the travel plan."
            )

            with st.expander(
                "Technical details"
            ):

                st.code(
                    str(error)
                )