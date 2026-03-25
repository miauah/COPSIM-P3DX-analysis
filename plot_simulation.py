import csv
import matplotlib.pyplot as plt

def main():
    times = []
    linear_vels = []
    angular_vels = []
    phi_rights = []
    phi_lefts = []

    try:
        with open('simulation_data.csv', mode='r') as file:
            reader = csv.DictReader(file)
            for row in reader:
                times.append(float(row['Time']))
                linear_vels.append(float(row['Linear_Vel']))
                angular_vels.append(float(row['Angular_Vel']))
                phi_rights.append(float(row['phiRight']))
                phi_lefts.append(float(row['phiLeft']))
    except FileNotFoundError:
        print("Error: 'simulation_data.csv' not found. Please run the simulation first.")
        return

    plt.figure(figsize=(10, 8))

    # Plot Linear and Angular Velocities
    plt.subplot(2, 1, 1)
    plt.plot(times, linear_vels, label='Linear Velocity (m/s)')
    plt.plot(times, angular_vels, label='Angular Velocity (rad/s)')
    plt.title('Robot Velocities over Time')
    plt.xlabel('Time (s)')
    plt.ylabel('Velocity')
    plt.legend()
    plt.grid(True)

    # Plot Wheel Velocities
    plt.subplot(2, 1, 2)
    plt.plot(times, phi_rights, label='Right Wheel (rad/s)')
    plt.plot(times, phi_lefts, label='Left Wheel (rad/s)')
    plt.title('Wheel Joint Velocities over Time')
    plt.xlabel('Time (s)')
    plt.ylabel('Velocity (rad/s)')
    plt.legend()
    plt.grid(True)

    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    main()
