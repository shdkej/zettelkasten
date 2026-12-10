"""Deterministic overview layout. Only authored graph edges exert a spring force."""
import math
import random
from collections import Counter, defaultdict

NAMES = {'Idea':'아이디어','Integration':'일과 도구','Fundamental':'기술 기초','Health':'생활과 건강',
         'Human':'사람과 판단','Deep Knowledge':'깊이 읽기','Communication':'소통','blog':'블로그',
         'img':'그림 자료','other':'개념과 글'}


def overview(graph):
    notes = graph['notes']
    index = {n['id']: i for i, n in enumerate(notes)}
    groups = [n['group'].split('/')[0] if '/' in n['group'] else 'other' for n in notes]
    groups = [g if g in NAMES else 'other' for g in groups]
    counts = Counter(groups)
    ordered = [g for g in NAMES if g in counts]
    centers = {}
    angle = -math.pi
    for g in ordered:
        delta = 2*math.pi*counts[g]**.55 / sum(n**.55 for n in counts.values())
        centers[g] = (440*math.cos(angle+delta/2), 290*math.sin(angle+delta/2))
        angle += delta
    rng = random.Random(17)
    x, y = [], []
    for group in groups:
        cx, cy = centers[group]
        x.append(cx + rng.gauss(0,55))
        y.append(cy + rng.gauss(0,55))
    edges = {(min(a,b),max(a,b)) for u,v,_,_ in graph['edges'] for a,b in [(index[u],index[v])]}
    degree = Counter(i for pair in edges for i in pair)
    for iteration in range(85):
        dx = [(centers[g][0]-x[i])*.018 for i,g in enumerate(groups)]
        dy = [(centers[g][1]-y[i])*.018 for i,g in enumerate(groups)]
        grid = defaultdict(list)
        for i in range(len(notes)):
            cell = (math.floor(x[i]/28),math.floor(y[i]/28))
            for gx in range(cell[0]-1,cell[0]+2):
                for gy in range(cell[1]-1,cell[1]+2):
                    for j in grid.get((gx,gy),()):
                        ax, ay = x[i]-x[j], y[i]-y[j]
                        dist2 = max(1, ax*ax + ay*ay)
                        if dist2 < 784:
                            force = min(2.4, 25/dist2)
                            dx[i] += ax*force
                            dy[i] += ay*force
                            dx[j] -= ax*force
                            dy[j] -= ay*force
            grid[cell].append(i)
        for a,b in edges:
            ax,ay=x[b]-x[a],y[b]-y[a]
            pull=.085*(1-16/max(2,math.hypot(ax,ay)))
            for i,sign in ((a,1),(b,-1)):
                weight=sign*pull/math.sqrt(degree[i])
                dx[i]+=ax*weight
                dy[i]+=ay*weight
        for i in range(len(notes)):
            x[i]+=max(-11,min(11,dx[i]))
            y[i]+=max(-11,min(11,dy[i]))
    for i,n in enumerate(notes):
        n['xy']=[round(x[i],1),round(y[i],1)]
    # Labels identify the actual centroid of each group after relaxation.
    return [[NAMES[g],round(sum(x[i] for i,v in enumerate(groups) if v==g)/counts[g],1),
             round(sum(y[i] for i,v in enumerate(groups) if v==g)/counts[g],1)] for g in ordered]
