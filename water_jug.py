from collections import deque
def water_jug_problem(c_jug1,c_jug2,target):
    visited=set()
    queue=deque([(0,0,[])])
    while queue:
        jug1,jug2,steps=queue.popleft()

        if jug1==target and jug2==c_jug2:
            return steps+[(jug1,jug2)]
        if (jug1,jug2) in visited:
            continue
        visited.add((jug1,jug2))

        moves=[
            (c_jug1,jug2,"Fill jug 1"),
            (jug1,c_jug2,"Fill jug 2"),
            (0,jug2,"Empty jug 1"),
            (jug1,0,"Empty jug 2")
        ]
        pour1=min(jug1,c_jug2-jug2)
        moves.append((jug1-pour1,jug2+pour1,"Pour jug 1 to jug 2"))
        pour2=min(jug2,c_jug1-jug1)
        moves.append((jug1+pour2,jug2-pour2,"Pour jug 2 to jug 1"))

        for new_j1,new_j2, action in moves:
            label=f'{action}, ({new_j1},{new_j2})'
            queue.append((new_j1,new_j2,steps+[(jug1,jug2,label)]))

    return False

solution=water_jug_problem(4,3,2)
if solution:
    for i in solution:
        print(i)
