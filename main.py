from kruskal import kruskal_mst
from ui import create_map

# Example points (latitude, longitude)
points = [(33.6844, 73.0479), (33.7000, 73.0600), (33.6900, 73.0500)]

# Example edges (node1, node2, distance)
edges = [
    (0, 1, 5),
    (1, 2, 3),
    (0, 2, 4)
]

mst = kruskal_mst(edges)

print("MST Edges:", list(mst.edges(data=True)))

map_obj = create_map(points, mst)
map_obj.save("map.html")