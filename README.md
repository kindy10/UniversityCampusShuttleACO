# University Campus Shuttle Route Optimization Using Ant Colony Optimization

## 1. Project Overview

The **University Campus Shuttle Route Optimization** project aims to find an efficient shuttle route connecting 10 selected university locations in Isparta, Türkiye.

The project uses the **Ant Colony Optimization (ACO)** metaheuristic to solve a Traveling Salesperson Problem (TSP)-style routing problem. The shuttle must visit every selected stop exactly once and return to its starting location while minimizing total driving distance.

A Streamlit web application allows users to configure the optimization parameters, execute the algorithm, visualize the optimized route on an interactive map, and analyze the results.

## 2. Project Objectives

- Collect geographical coordinates for 10 university locations.
- Calculate real road-driving distances and estimated durations.
- Implement Ant Colony Optimization from scratch.
- Find an optimized closed shuttle route.
- Allow users to configure ACO parameters interactively.
- Visualize the optimized route using an interactive map.
- Analyze algorithm convergence and route performance.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical operations and distance matrices |
| Pandas | Data processing and result tables |
| Requests | HTTP requests to mapping services |
| OpenStreetMap Nominatim | Location geocoding |
| OSRM | Road distance, duration, and route geometry |
| Folium | Interactive route maps |
| Streamlit | Web application |
| Matplotlib | Data visualization |
| Git and GitHub | Version control and project hosting |
| Jupyter Notebook | Project analysis and experimentation |

## 4. Selected Campus Locations

The project includes 10 selected stops:

1. Orman Fakültesi
2. Ziraat Fakültesi
3. Isparta Meslek Yüksekokulu
4. Prof. Dr. Hasan Gürbüz Bilgi Merkezi
5. Atatürk Kapalı Spor Salonu
6. 29 Ekim Olimpik Yüzme Havuzu
7. Teknoloji Fakültesi
8. Erkek KYK Öğrenci Yurdu
9. Mihri Hatun Kız Öğrenci Yurdu
10. ISUBÜ Rektörlük

## 5. Methodology

### 5.1 Location Data Collection

OpenStreetMap Nominatim is used to obtain geographical coordinates for the selected campus locations.

Each location is represented by its latitude and longitude.

### 5.2 Road Distance Matrix

The OSRM Table API calculates driving distances and estimated travel durations between all selected locations.

The resulting matrices contain the road-network distances and durations between every pair of stops.

### 5.3 Ant Colony Optimization

The project implements Ant Colony Optimization to find an efficient closed route.

The algorithm uses the following parameters:

- **Number of ants:** Number of candidate solutions generated per iteration.
- **Number of iterations:** Number of optimization cycles.
- **Alpha (α):** Importance of pheromone trails.
- **Beta (β):** Importance of distance information.
- **Evaporation rate:** Controls how quickly pheromone trails decrease.

The algorithm constructs candidate routes, evaluates their total distance, updates pheromone trails, and retains the best solution found.

### 5.4 Route Visualization

The optimized route is displayed using Folium and OSRM route geometry.

The application also provides an iteration convergence graph and a table containing the distance and estimated duration of each route segment.

## 6. Project Architecture

```text
UniversityCampusShuttleACO/
│
├── main.py
├── config.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── coordinates.py
│   └── geocode_stops.py
│
├── core/
│   ├── ant_algorithm.py
│   ├── distance_matrix.py
│   ├── haversine.py
│   └── matrix_utils.py
│
├── visual/
│   ├── plotting.py
│   └── route_map.py
│
├── tests/
│   ├── test_ant_algorithm.py
│   └── test_distance_matrix.py
│
├── notebooks/
│
├── figure/
│
└── .streamlit/
```

## 7. Installation and Execution

### Prerequisites

- Python 3.11 or later
- Anaconda or another Python environment manager
- Internet connection

### Step 1: Clone the repository

```bash
git clone https://github.com/kindy10/UniversityCampusShuttleACO.git
cd UniversityCampusShuttleACO
```

### Step 2: Activate your Python environment

If you already have the project environment:

```bash
conda activate student-ml
```

### Step 3: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the application

```bash
streamlit run main.py
```

The application will open in your browser.

## 8. Application Features

- Interactive ACO parameter configuration.
- Selection of the starting campus stop.
- Optimization of the shuttle route.
- Display of total driving distance.
- Estimated total driving duration.
- Distance improvement since the first iteration.
- Interactive road-based route map.
- Route segment distance and duration table.
- ACO convergence graph.

## 9. Testing

The project includes tests for the distance matrix and Ant Colony Optimization implementation.

The ACO validation checks include:

- The route visits all 10 stops exactly once.
- The route starts and ends at the selected starting stop.
- The convergence history does not increase.
- The algorithm returns a valid best route.

Run the ACO test using:

```bash
python -m tests.test_ant_algorithm
```

Run the distance matrix test using:

```bash
python -m tests.test_distance_matrix
```

## 10. Data Sources and Limitations

The project uses the following OpenStreetMap-based services:

- [OpenStreetMap](https://www.openstreetmap.org/)
- [Nominatim](https://nominatim.org/)
- [OSRM](https://project-osrm.org/)

The application uses estimated road distances and travel durations provided by OSRM. These values do not represent live traffic conditions.

The public mapping services have usage policies and availability limitations. Their availability is not guaranteed.

## 11. Author

**GitHub:** [kindy10](https://github.com/kindy10)

**Repository:** [UniversityCampusShuttleACO](https://github.com/kindy10/UniversityCampusShuttleACO)
