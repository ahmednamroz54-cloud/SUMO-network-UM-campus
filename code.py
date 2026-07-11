import os
import sys
import subprocess
import traci

# 1. Verify SUMO_HOME environment variable
if 'SUMO_HOME' in os.environ:
    tools = os.path.join(os.environ['SUMO_HOME'], 'tools')
    sys.path.append(tools)
else:
    sys.exit("Please declare environment variable 'SUMO_HOME'")

# Define file paths
osm_file = "map.osm"
net_file = "map.net.xml"
cfg_file = "simulation.sumocfg"

# 2. Convert OSM to SUMO Network using Netconvert
# This runs the command-line tool directly from Python
print("Converting OSM to SUMO network...")
try:
    subprocess.run([
        'netconvert',
        '--osm-files', osm_file,
        '--output-file', net_file,
        '--geometry.remove', 'true',  # Cleans up unnecessary geometry nodes
        '--ramps.guess', 'true',      # Guesses highway ramps
        '--tls.guess', 'true'         # Guesses traffic light positions
    ], check=True)
    print("Conversion successful!")
except subprocess.CalledProcessError as e:
    sys.exit(f"Error during netconvert: {e}")

# 3. Create a basic configuration file (Optional but recommended)
# SUMO needs a config or a direct network call to run
with open(cfg_file, "w") as f:
    f.write(f"""<configuration>
    <input>
        <net-file value="{net_file}"/>
    </input>
    <time>
        <begin value="0"/>
        <end value="1000"/>
    </time>
</configuration>""")

# 4. Start SUMO and connect via TraCI
# Use 'sumo-gui' to see it visually, or 'sumo' for headless/text-only execution
sumo_binary = "sumo-gui" 
sumo_cmd = [sumo_binary, "-c", cfg_file]

print("Starting SUMO simulation...")
traci.start(sumo_cmd)

# 5. Run the simulation loop
step = 0
while step < 100:
    traci.simulationStep()
    # Your vehicle spawning or traffic control logic goes here
    step += 1

# Close TraCI connection
traci.close()
print("Simulation finished.")