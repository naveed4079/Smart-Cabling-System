import folium

def create_map(points, mst):
    m = folium.Map(location=points[0], zoom_start=13)

    # Add markers
    for i, p in enumerate(points):
        folium.Marker(location=p, popup=f"Point {i}").add_to(m)

    # Draw MST lines
    for edge in mst.edges():
        p1 = points[edge[0]]
        p2 = points[edge[1]]

        folium.PolyLine([p1, p2], color='blue', weight=3).add_to(m)

    return m