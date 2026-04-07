# SESSION 24 – NVIDIA (C-Space)

def inflate_obstacle(robot_radius):
    if robot_radius > 0:
        return "Collision-Free Space"
    else:
        return "Invalid Radius"

def main():
    robot_radius = 0.6  # in meters

    result = inflate_obstacle(robot_radius)

    print("Robot Radius:", robot_radius, "m")
    print("Result:", result)

if __name__ == "__main__":
    main()
