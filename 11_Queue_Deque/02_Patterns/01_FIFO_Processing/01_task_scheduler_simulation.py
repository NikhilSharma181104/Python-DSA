"""
Task Scheduler Simulation — FIFO Queue
Tasks ko arrival order mein process karo.

Simulation:
  Tasks arrive at different times.
  Processor ek time mein ek kaam karta hai.
  Agar processor busy hai to tasks queue mein wait karte hain.

Time: O(n), Space: O(n)
"""

from collections import deque

# ============================================
# SIMPLE FIFO SIMULATION
# ============================================

print("--- Simple Task Queue Simulation ---")

"""
Tasks: [(task_id, arrival_time, duration)]
Processor: ek task ek baar
"""

tasks = [
    ("T1", 0, 3),   # arrives at t=0, takes 3 units
    ("T2", 1, 2),   # arrives at t=1, takes 2 units
    ("T3", 2, 4),   # arrives at t=2, takes 4 units
    ("T4", 5, 1),   # arrives at t=5, takes 1 unit
]

def simulate_fifo(tasks):
    queue = deque()
    current_time = 0
    task_idx = 0
    results = []

    while task_idx < len(tasks) or queue:
        # Naye tasks enqueue karo (jo ab tak aa chuke hain)
        while task_idx < len(tasks) and tasks[task_idx][1] <= current_time:
            queue.append(tasks[task_idx])
            print(f"  t={current_time}: {tasks[task_idx][0]} arrived → queued")
            task_idx += 1

        if queue:
            task_id, arrival, duration = queue.popleft()
            wait = current_time - arrival
            start_time = current_time
            end_time = current_time + duration
            current_time = end_time
            results.append((task_id, start_time, end_time, wait))
            print(f"  t={start_time}: Processing {task_id} (duration={duration}) → done at t={end_time}, wait={wait}")
        else:
            # No task ready — jump to next arrival
            current_time = tasks[task_idx][1]

    return results

results = simulate_fifo(tasks)
print(f"\n  Total tasks processed: {len(results)}")
avg_wait = sum(r[3] for r in results) / len(results)
print(f"  Average wait time: {avg_wait:.1f}")


# ============================================
# ROUND ROBIN SIMULATION
# ============================================

print("\n--- Round Robin Simulation (time_quantum=2) ---")

"""
Round Robin: Har task ko max time_quantum time milta hai.
Bacha hua kaam? Queue ke end mein wapas daalo.
"""

def round_robin(tasks, quantum):
    queue = deque()
    remaining = {t[0]: t[2] for t in tasks}   # task_id → remaining time
    current_time = 0
    task_idx = 0

    # Initial load
    while task_idx < len(tasks) and tasks[task_idx][1] <= current_time:
        queue.append(tasks[task_idx][0])
        task_idx += 1

    while queue:
        task_id = queue.popleft()
        run_time = min(quantum, remaining[task_id])
        remaining[task_id] -= run_time
        print(f"  t={current_time}: Run {task_id} for {run_time} → remaining={remaining[task_id]}")
        current_time += run_time

        # Naye tasks enqueue karo
        while task_idx < len(tasks) and tasks[task_idx][1] <= current_time:
            queue.append(tasks[task_idx][0])
            task_idx += 1

        # Agar kaam bacha hai to wapas queue mein daalo
        if remaining[task_id] > 0:
            queue.append(task_id)

round_robin(tasks, quantum=2)
