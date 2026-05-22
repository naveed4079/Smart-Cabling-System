from kruskal import mst_from_points
points=[(33.6844,73.0479),(33.7,73.06),(33.69,73.05)]
mst,total = mst_from_points(points)
print('edges:', list(mst.edges(data=True)))
print('total (m):', total)
