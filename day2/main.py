#!/usr/bin/python3
with open("program.txt") as f:
    program_str = f.read()
    f.close()

program_list = list()

for c in program_str:
    program_list.append(c)


waypoints = ['r','o','y','g','b','v']

curr_distance = 0
curr_pos = 0

last_ind = 0
last_char = ""

for i in range(len(program_list)):
    curr_distance += 1
    curr_pos += 1
    while program_list[i] != waypoints[curr_pos % 6]:
        curr_distance += 1
        curr_pos += 1

print(curr_distance)

#part two

# count all occurences of waypoints in program_str
waypoint_counts = {waypoint: program_str.count(waypoint) for waypoint in waypoints}

# order by most distance
ordered_waypoints = dict()

try:
    ordered_waypoints["r"] = waypoint_counts["r"]
    ordered_waypoints["v"] = waypoint_counts["v"]
    ordered_waypoints["b"] = waypoint_counts["b"]
    ordered_waypoints["g"] = waypoint_counts["g"]
    ordered_waypoints["y"] = waypoint_counts["y"]
    ordered_waypoints["o"] = waypoint_counts["o"]
except Exception as e:
    print(f"Key {e} doesn't exist, omitting.")

new_program_str = ""
print(ordered_waypoints)
for waypoint in ordered_waypoints:
    print(f"{waypoint}: {ordered_waypoints[waypoint]}")
    if ordered_waypoints[waypoint] > 0:
        i = 0
        while i < ordered_waypoints[waypoint]:
            new_program_str += waypoint
            i+=1

#listify

new_program_list = list(new_program_str)
print(new_program_list)

curr_distance = 0
curr_pos = 0

last_ind = 0
last_char = ""

for i in range(len(new_program_str)):
    curr_distance += 1
    curr_pos += 1
    while new_program_str[i] != waypoints[curr_pos % 6]:
        curr_distance += 1
        curr_pos += 1

print(curr_distance)