# Universiti Malaya Campus Mixed Traffic Simulation Framework

This repository houses a high-fidelity microscopic traffic simulation framework for the **Universiti Malaya (UM) campus network**, built using Python and the **Simulation of Urban MObility (SUMO)** platform. The primary research goal is to leverage Machine Learning, GIS, and Simulation-based surrogate safety measures to assess crash risks, exposure, and lane/trajectory filtering behaviors of **Power Two-Wheelers (PTWs)** and micromobility modes at unsignalized conflict points.

---

## 📂 Project Architecture & File Directory

The project currently contains the following core files within the workspace root:

* **`code.py`**: The core execution engine. It contains the automation pipeline written in Python via the TraCI API. It automates OpenStreetMap network conversion, applies sublane resolutions, generates demand structures, and initializes the visual GUI simulation loop.
* **`routes.rou.xml`**: A structural XML configuration file containing modal physics blueprints (`<vType>`) and structural traffic flow paths (`<flow>`).
* **`map.osm`**: The raw, uncompiled XML spatial infrastructure dataset exported directly from OpenStreetMap representing the local geometric configurations.
* **`map.net.xml`**: The compiled, navigate-ready road grid generated automatically by `netconvert`.
* **`simulation.sumocfg`**: The master runtime file mapping the network geometries, active demands, time steps, and step processing logic together.

---

## 🛠️ Code Logic Breakdown

### 1. The XML Configuration Scheme (`routes.rou.xml`)
The XML structure contains the operational blueprints for multi-modal simulation. It treats modes as distinct manufacturing blueprints (`<vType>`) before deploying them:
* **`latAlignment="arbitrary"`**: Implemented specifically on the **motorcycle** class. This overrides standard single-file queuing, granting the vehicles the freedom to utilize any lateral coordinate inside a lane—essential for capturing authentic lane-filtering and weaving at intersections.
* **`latAlignment="right"`**: Configured for **e-bikes** and **e-scooters**, forcing slow micromobility vehicles to dynamically hug the right shoulder of the road lanes, allowing passenger cars to overtake safely on their left.

### 2. The Python Pipeline Core (`code.py`)
The pipeline runs linearly to ensure consistent simulation states:
1.  **Network Compiling:** Calls `netconvert` with explicit parameters (`--sidewalks.guess`, `--crosswalks.guess`) to build crosswalk topologies and pedestrian walkways directly out of raw geographic metadata.
2.  **Lateral Processing Resolution:** Configures `<lateral-resolution value="0.4"/>` inside the runtime `.sumocfg`. Setting a grid size of $0.4\text{m}$ allows vehicles to share lanes laterally instead of snapping exclusively to the center line.
3.  **Pedestrian Model:** Deploys the `striping` pedestrian model, which simulates walkers as explicit physical coordinates on sidewalks rather than abstract queue objects.

---

## 🚀 Future Roadmap: Achieving Digital Twin Fidelity

To transition this framework from a standard simulation into an authentic, calibrated **Digital Twin**, the following expansion steps are recommended:

### 1. Spatial Network Extension (LRT KJ19 Connection)
* **Objective:** Re-export an expanded `.osm` perimeter from OpenStreetMap that extends past the immediate campus borders down to **Jalan Pantai Baharu** to enclose the **KJ19 Universiti LRT Station**.
* **Implementation:** Update `netconvert` configuration parameters to preserve explicit transit lane permissions, allowing precise replication of the entry and exit corridors for intermodal commuter traffic.

### 2. Fixed Public Transit Integration (RapidKL / UM Shuttle)
* **Objective:** Displace random demand generation along primary arterials with true public transit scheduling.
* **Implementation:** Define physical `<busStop>` components at exact coordinates along the campus loop. Incorporate fixed routing arrays (`<route id="bus_loop" edges="..." />`) driven by structured schedules (`<flow period="600" />`) to inject shuttle buses exactly every 10 minutes.

### 3. Safety Metric Extraction (TraCI Automation)
* **Objective:** Move beyond purely visual observations to acquire concrete scientific conflict data.
* **Implementation:** Extend the runtime `while step < max_steps:` loop in `code.py` using TraCI API bindings. Programmatically track parameters like individual vehicle speed differentials, lateral gaps ($minGapLat$), and trajectory coordinates to calculate surrogate safety measures—such as Time-to-Collision ($TTC$) and Conflict Indices—at high-risk unsignalized merging zones.

---