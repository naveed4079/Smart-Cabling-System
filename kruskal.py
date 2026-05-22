import math
import networkx as nx


def haversine(coord1, coord2):
    # coord: (lat, lon) in degrees
    R = 6371000.0  # Earth radius in meters
    lat1, lon1 = math.radians(coord1[0]), math.radians(coord1[1])
    lat2, lon2 = math.radians(coord2[0]), math.radians(coord2[1])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
    return R * c


def compute_edges_from_points(points):
    """Given a list of points [(lat, lon), ...], return edges as
    list of (i, j, distance_meters) for all i < j."""
    edges = []
    n = len(points)
    for i in range(n):
        for j in range(i + 1, n):
            d = haversine(points[i], points[j])
            edges.append((i, j, d))
    return edges


def kruskal_mst(edges):
    """Compute MST using NetworkX. Edges should be (u, v, weight)."""
    G = nx.Graph()

    for u, v, w in edges:
        G.add_edge(u, v, weight=w)

    mst = nx.minimum_spanning_tree(G, algorithm='kruskal')

    return mst


def mst_from_points(points):
    """Helper: compute MST from geographic points.

    Returns: (mst_graph, total_length_meters)
    """
    edges = compute_edges_from_points(points)
    mst = kruskal_mst(edges)
    total = sum(data.get('weight', 0) for _, _, data in mst.edges(data=True))
    return mst, total
