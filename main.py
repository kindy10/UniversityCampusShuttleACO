
"""
University Campus Shuttle Route Optimization
Main Streamlit application.
"""

import streamlit as st
import pandas as pd

from data.coordinates import CAMPUS_STOPS
from core.distance_matrix import build_distance_matrix
from core.ant_algorithm import optimize_route
from streamlit_folium import st_folium
from visual.route_map import create_route_map


# --------------------------------------------------
# Page configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Campus Shuttle Optimization",
    page_icon="🚌",
    layout="wide",
)

st.title("🚌 University Campus Shuttle Optimization")

st.write(
    "Find an optimized shuttle route between 10 campus stops "
    "using the Ant Colony Optimization algorithm."
)


# --------------------------------------------------
# Initialize session state
# --------------------------------------------------

if "optimization_data" not in st.session_state:
    st.session_state["optimization_data"] = None

if "route_map" not in st.session_state:
    st.session_state["route_map"] = None


# --------------------------------------------------
# Load road distance and duration matrices
# --------------------------------------------------

@st.cache_data(show_spinner="Loading road distance data...")
def load_matrices():
    return build_distance_matrix(CAMPUS_STOPS)


# --------------------------------------------------
# Sidebar: ACO configuration
# --------------------------------------------------

st.sidebar.header("ACO Configuration")

n_ants = st.sidebar.slider(
    "Number of ants",
    min_value=5,
    max_value=100,
    value=20,
    step=5,
)

n_iterations = st.sidebar.slider(
    "Number of iterations",
    min_value=10,
    max_value=500,
    value=100,
    step=10,
)

alpha = st.sidebar.slider(
    "Alpha (pheromone importance)",
    min_value=0.1,
    max_value=5.0,
    value=1.0,
    step=0.1,
)

beta = st.sidebar.slider(
    "Beta (distance importance)",
    min_value=0.1,
    max_value=5.0,
    value=2.0,
    step=0.1,
)

evaporation_rate = st.sidebar.slider(
    "Evaporation rate",
    min_value=0.1,
    max_value=0.9,
    value=0.5,
    step=0.1,
)

start_name = st.sidebar.selectbox(
    "Starting stop",
    options=[stop["name"] for stop in CAMPUS_STOPS],
)

run_button = st.sidebar.button(
    "Run Optimization",
    type="primary",
    use_container_width=True,
)


# --------------------------------------------------
# Display campus stops
# --------------------------------------------------

st.subheader("Campus Stops")

st.dataframe(
    pd.DataFrame([
        {
            "Stop": stop["name"],
            "Institution": stop["institution"],
            "Latitude": stop["latitude"],
            "Longitude": stop["longitude"],
        }
        for stop in CAMPUS_STOPS
    ]),
    use_container_width=True,
    hide_index=True,
)


# --------------------------------------------------
# Run optimization when the button is clicked
# --------------------------------------------------

if run_button:

    try:
        # Load road distance and duration matrices.
        matrices = load_matrices()

        distance_matrix = matrices["distance_matrix"]
        duration_matrix = matrices["duration_matrix"]

        # Find the selected starting stop.
        start_node = next(
            index
            for index, stop in enumerate(CAMPUS_STOPS)
            if stop["name"] == start_name
        )

        # Execute the ACO algorithm.
        with st.spinner("Running Ant Colony Optimization..."):

            result = optimize_route(
                distance_matrix=distance_matrix,
                n_ants=n_ants,
                n_iterations=n_iterations,
                alpha=alpha,
                beta=beta,
                evaporation_rate=evaporation_rate,
                start_node=start_node,
            )

        # Save optimization results in session state.
        st.session_state["optimization_data"] = {
            "result": result,
            "distance_matrix": distance_matrix,
            "duration_matrix": duration_matrix,
        }

        # Generate and save the interactive road map.
        st.session_state["route_map"] = None

        try:
            with st.spinner("Generating the driving route map..."):
                st.session_state["route_map"] = create_route_map(
                    CAMPUS_STOPS,
                    result["best_route"],
                )

        except Exception as map_error:
            st.warning(
                f"The optimization succeeded, but the map could not "
                f"be generated: {map_error}"
            )

    except Exception as error:
        st.error(f"An error occurred: {error}")


# --------------------------------------------------
# Display saved optimization results
# --------------------------------------------------

if st.session_state["optimization_data"] is not None:

    # Retrieve saved results.
    saved_data = st.session_state["optimization_data"]

    result = saved_data["result"]
    distance_matrix = saved_data["distance_matrix"]
    duration_matrix = saved_data["duration_matrix"]

    best_route = result["best_route"]
    best_distance = result["best_distance"]
    convergence = result["convergence_history"]

    # Calculate total driving duration.
    total_duration = sum(
        duration_matrix[best_route[i]][best_route[i + 1]]
        for i in range(len(best_route) - 1)
    )

    # Calculate improvement since the first iteration.
    initial_distance = convergence[0]
    improvement = initial_distance - best_distance

    improvement_percentage = (
        (improvement / initial_distance) * 100
        if initial_distance > 0
        else 0
    )

    st.success("Optimization completed successfully!")

    # --------------------------------------------------
    # Optimization performance metrics
    # --------------------------------------------------

    st.subheader("Optimization Results")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Best Distance",
        f"{best_distance / 1000:.2f} km",
    )

    col2.metric(
        "Estimated Driving Time",
        f"{total_duration / 60:.1f} min",
    )

    col3.metric(
        "Improvement Since Iteration 1",
        f"{improvement / 1000:.2f} km",
        f"{improvement_percentage:.2f}%",
    )

    col4.metric(
        "Iterations",
        len(convergence),
    )

    # --------------------------------------------------
    # Display optimized shuttle route
    # --------------------------------------------------

    st.subheader("Optimized Shuttle Route")

    route_names = [
        CAMPUS_STOPS[index]["name"]
        for index in best_route
    ]

    for position, stop_name in enumerate(route_names):
        st.write(f"**{position + 1}.** {stop_name}")

    # --------------------------------------------------
    # Interactive shuttle route map
    # --------------------------------------------------

    st.subheader("Interactive Shuttle Route Map")

    if st.session_state["route_map"] is not None:

        st_folium(
            st.session_state["route_map"],
            width=None,
            height=550,
            use_container_width=True,
            key="campus_shuttle_map",
        )

    else:
        st.info(
            "The route was optimized successfully, "
            "but the interactive map is currently unavailable."
        )

    # --------------------------------------------------
    # Route segment details
    # --------------------------------------------------

    st.subheader("Route Segment Details")

    route_segments = []

    for i in range(len(best_route) - 1):

        origin_index = best_route[i]
        destination_index = best_route[i + 1]

        route_segments.append({
            "From": CAMPUS_STOPS[origin_index]["name"],
            "To": CAMPUS_STOPS[destination_index]["name"],
            "Distance (km)": round(
                distance_matrix[origin_index][destination_index] / 1000,
                2,
            ),
            "Duration (minutes)": round(
                duration_matrix[origin_index][destination_index] / 60,
                1,
            ),
        })

    st.dataframe(
        pd.DataFrame(route_segments),
        use_container_width=True,
        hide_index=True,
    )

    # --------------------------------------------------
    # ACO convergence graph
    # --------------------------------------------------

    st.subheader("ACO Convergence")

    convergence_df = pd.DataFrame({
        "Iteration": range(1, len(convergence) + 1),
        "Best Distance (km)": [
            distance / 1000
            for distance in convergence
        ],
    }).set_index("Iteration")

    st.line_chart(convergence_df)

else:

    st.info(
        "Configure the ACO parameters in the sidebar "
        "and click **Run Optimization** to begin."
    )
