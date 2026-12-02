waypoints = 'roygbv'

with open("2/input.txt", "r") as f:
    program = f.read().strip()

kind = {}
def execute_program(program):
    now = 0
    steps = 0
    kind = {}
    for step in program:
        kind[step] = kind.get(step, 0) + 1
        new_position = waypoints.find(step)
        if new_position > now:
            steps += new_position - now
        else:
            steps += len(waypoints) - now + new_position
        now = new_position
    return steps, kind

total_steps, kind = execute_program(program)
print("★ Total steps:", total_steps)
better_order = "rvbgyo"
better_steps = "".join(step * kind.get(step, 0) for step in better_order)
print("★Better program: " + str(execute_program(better_steps)[0]))

