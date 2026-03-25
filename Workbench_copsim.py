# %%
import time
import math
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from coppeliasim_zmqremoteapi_client import RemoteAPIClient

# %%
# 1. Setup Connection
client = RemoteAPIClient()
sim = client.require('sim')

# %%
# 2. Start Simulation
sim.startSimulation()
print("Simulation Started")

# %%
# 3. SETUP
sim.addLog(1, "Hello from Python!")

p3dx_RW = sim.getObject("/PioneerP3DX/rightMotor")
p3dx_LW = sim.getObject("/PioneerP3DX/leftMotor")
rw = 0.195/2
rb = 0.381/2
d = 0.05

# %%
try:
    # Open CSV file for writing
    import csv
    csv_file = open('simulation_data.csv', mode='w', newline='')
    csv_writer = csv.writer(csv_file)
    # Write the header
    csv_writer.writerow(['Time', 'Linear_Vel', 'Angular_Vel', 'phiRight', 'phiLeft'])

    # 4. Main Loop (Run for 20 seconds)
    start_time = time.time()
    while (time.time() - start_time) < 20:
        
        # --- STUDENT CODE GOES HERE ---
        elapsed = time.time() - start_time
        wr_vel = sim.getJointTargetVelocity(p3dx_RW)
        wl_vel = sim.getJointTargetVelocity(p3dx_LW)

        # Measure actual joint velocities (rad/s)
        phiRight = sim.getJointVelocity(p3dx_RW)
        phiLeft = sim.getJointVelocity(p3dx_LW)

        Linear_Vel = (wr_vel + wl_vel)*rw/rb
        Angular_Vel = (wr_vel - wl_vel)*rw/rb

        sim.addLog(1, f"Linear_Vel:{Linear_Vel:.1f}m/s, Angular_Vel:{Angular_Vel:.1f}rad/s | phiRight:{phiRight:.1f}rad/s, phiLeft:{phiLeft:.1f}rad/s")

        # Write data to CSV
        csv_writer.writerow([elapsed, Linear_Vel, Angular_Vel, phiRight, phiLeft])

        print(f"Running... {elapsed:.1f}s", end="\r")
        
        time.sleep(0.1) 

finally:
    # Close the CSV file safely
    if 'csv_file' in locals() and not csv_file.closed:
        csv_file.close()
        
    # 5. Stop Simulation safely
    sim.stopSimulation()
    print("\nSimulation Stopped")