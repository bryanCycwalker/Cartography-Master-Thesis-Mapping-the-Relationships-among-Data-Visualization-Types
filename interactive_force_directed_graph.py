from pyvis.network import Network

# 建立 PyVis 網路圖
net = Network(height="600px", width="100%", bgcolor="#ffffff", font_color="black")

# 節點 ID 和名稱對應
id = [ 1,  2,  3,  4,  5,  6,  7,  8,  9, 10,
      11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
      21, 22, 23, 24, 25, 26, 27, 28, 29, 30,
      31, 32, 33, 34, 35, 36, 37, 38, 39, 40,
      41, 42, 43, 44, 45, 46, 47, 48, 49, 50,
      51, 52, 53, 54, 55, 56, 57, 58, 59, 60,
      1001, 1002, 1003, 1004, 1005,
      1006, 1007, 1008, 1009, 1010,
      1011, 1012, 1013, 1014, 1015,
      1016, 1017, 1018, 1019]
name = ['100%25_stacked_bar_chart', '100%25_stacked_area_chart', 'arc_diagram', 'area_cartogram', 'area_chart',
        'ordered_bar_chart', 'unordered_bar_chart', 'circular_bar_chart', 'clock_face', 'connected_scatter_plot',
        'dot_plot', 'dumbbell_chart', 'flow_chart', 'Gantt_chart', 'Gauge_chart',
        'Marimekko_chart', 'nested_circle_packing', 'network_diagram', 'picture', 'pie_chart',
        'polar_bar_chart', 'proportional_area_chart', 'proportional_symbol_map', 'proportional_Venn_diagram', 'pyramid_diagram',
        'radial_area_chart', 'range_area_chart', 'range_chart', 'Rosling_bubble_chart', 'scatter_plot',
        'shape-coded_scatter_plot', 'stacked_bar_chart', 'stacked_area_chart', 'streamgraph', 'vertical_tree_diagram',
        'treemap', 'variable_width_bar_chart', 'Venn_diagram', 'waffle_chart', 'pictorial_map',
        'connection_map', 'gradient_scale_map', 'quantitative_flow_map', 'word_clouds', 'small_multiple_of_scatter_plot',
        'parallel_coordinates', 'radar_chart', 'grouped_bar_chart', 'population_pyramid', 'icicle_chart',
        'sunburst_chart', 'Isotype_chart', 'spiral_timeline', 'table', 'heatmap',
        'bump_chart', 'warming_stripes', 'box_plot', 'doughnut_chart', 'line_plot',

        'Sizing', 'mapping', 'proportional_space-filling', 'nesting', 'positioning_along_a_coordinate_axis_HORIZONTAL',
        'grouping_by_boundary', 'positioning_into_ordered_slots', 'positioning_into_category_slots', 'connecting', 'spatial_ordering',
        'ranging_along_a_coordinate_axis', 'picturing', 'extending_along_a_coordinate_axis', 'diverging_along_a_coordinate_axis', 'coupling_by_adjacency',
        'UnitBasedTallying', 'GradientCoding', 'ColourCoding', 'ShapeCoding']
rf_size = 5

# 加入節點（粉紅色 + 大小）
for i, n in zip(id, name):
    if i >= 1000:
        color = "rgba(255, 0, 87, 1)"  # 紅色
        url = f"https://raw.githubusercontent.com/bryanCycwalker/visualization_icon/refs/heads/main/Visual%20Encodings/{n}.svg"
        net.add_node(i, label="", shape="image", image=url, size=30)
    else:
        color = "rgba(100, 100, 100, 1)"  # 原本灰色
        url = f"https://raw.githubusercontent.com/bryanCycwalker/visualization_icon/refs/heads/main/Visualization%20Types/{n}.svg"
        net.add_node(i, label="", shape="image", image=url, size=25)


# 邊的參數（灰色、透明度模擬）
rf = 0.1
edges = [
    (1, 1003, rf * 1),
    (2, 1003, rf * 1), (2, 1005, rf * 1),
    (3, 1009, rf * 1), (3, 1010, rf * 1),
    (4, 1001, rf * 1), (4, 1002, rf * 1),
    (5, 1005, rf * 1), (5, 1013, rf * 1),
    (6, 1010, rf * 1), (6, 1013, rf * 1),
    (7, 1013, rf * 1),
    (8, 1013, rf * 1),
    (9, 1005, rf * 1),
    (10, 1005, rf * 3), (10, 1009, rf * 1),
    (11, 1013, rf * 1), (11, 1016, rf * 1),
    (12, 1011, rf * 1),

    (13, 1009, rf * 1),
    (14, 1011, rf * 1),
    (15, 1005, rf * 1),
    (16, 1003, rf * 3),
    (17, 1001, rf * 1), (17, 1004, rf * 1),
    (18, 1009, rf * 1),
    (19, 1012, rf * 1),
    (20, 1003, rf * 1),
    (21, 1013, rf * 1),
    (22, 1001, rf * 1),
    (23, 1001, rf * 1), (23, 1002, rf * 1),
    (24, 1003, rf * 1), (24, 1006, rf * 1),
    (25, 1007, rf * 1),
    (26, 1005, rf * 1), (26, 1013, rf * 1),

    (27, 1005, rf * 1), (27, 1011, rf * 1),
    (28, 1011, rf * 1),
    (29, 1001, rf * 1), (29, 1005, rf * 3), (29, 1018, rf * 1),
    (30, 1005, rf * 3),
    (31, 1005, rf * 3), (31, 1019, rf * 1),
    (32, 1003, rf * 1), (32, 1013, rf * 1),
    (33, 1003, rf * 1), (33, 1005, rf * 1), (33, 1013, rf * 1),
    (34, 1001, rf * 1), (34, 1003, rf * 1), (34, 1005, rf * 1),
    (35, 1007, rf * 1), (35, 1009, rf * 1),
    (36, 1003, rf * 1), (36, 1004, rf * 1),
    (37, 1001, rf * 1), (37, 1013, rf * 1),
    (38, 1006, rf * 1),
    (39, 1003, rf * 1), (39, 1016, rf * 1),
    (40, 1002, rf * 1), (40, 1012, rf * 1),
    (41, 1002, rf * 1), (41, 1009, rf * 1),
    (42, 1002, rf * 1), (42, 1017, rf * 1),
    (43, 1001, rf * 1), (43, 1002, rf * 1), (43, 1009, rf * 1),

    (44, 1001, rf * 1),
    (45, 1005, rf * 3), (45, 1008, rf * 3),
    (46, 1005, rf * 5), (46, 1009, rf * 1),
    (47, 1005, rf * 5), (47, 1009, rf * 1),
    (48, 1008, rf * 1), (48, 1013, rf * 1), (48, 1018, rf * 1),
    (49, 1001, rf * 1), (49, 1005, rf * 1), (49, 1014, rf * 1),
    (50, 1003, rf * 1), (50, 1007, rf * 1), (50, 1015, rf * 1),
    (51, 1003, rf * 1), (51, 1007, rf * 1), (51, 1015, rf * 1),
    (52, 1012, rf * 1), (52, 1013, rf * 1), (52, 1016, rf * 1),
    (53, 1005, rf * 1),
    (54, 1008, rf * 3),
    (55, 1007, rf * 3), (55, 1017, rf * 1),
    (56, 1007, rf * 3), (56, 1009, rf * 1),
    (57, 1005, rf * 1), (57, 1017, rf * 1), (57, 1018, rf * 1),

    (58, 1005, rf * 1), (58, 1011, rf * 3),
    (59, 1003, rf * 1),
    (60, 1005, rf * 3),
]

vary_edges = [

#     (1, 2), (1, 3), (1, 4), (1, 5), (1, 7), (1, 12), (1, 16), (1, 17), (1, 21), (1, 22), (1, 23), (1, 24), (1, 25), (1,30),
#     (2, 3), (2, 4), (2, 5), (2, 7), (2, 12), (2, 16), (2, 17), (2, 21), (2, 22), (2, 23), (2, 24), (2, 25),
#     (3, 12), (3, 16), (3, 17), (3, 21), (3, 22), (3,30),
#     (4, 12), (4, 16), (4, 17), (4, 21), (4, 22), (4,30),
#     (5, 16), (5, 17), (5, 21), (5, 22), (5,30),
#     (7, 12), (7, 16), (7, 17), (7, 21), (7, 22), (7,30),
#     (12, 16), (12, 17), (12, 21), (12,22), (12,23), (12, 25), (12,30),
#     (16, 21), (16, 22), (16, 23), (16, 24), (16, 25), (16,30),
#     (17, 21), (17, 22), (17, 23), (17, 24), (17, 25), (17,30),
#     (21, 24), (21, 25), (21,30),
#     (22, 25), (22,30), (22,35),
#     (23, 30), (23,35),
#     (24, 30),
#     (25, 30),
#     (27, 28),
#     (33, 35)
]
#
link_edges = [
#     (6,7),
#     (8,13), (8,14), (8,15), (8,18), (8,30),
#     (13,14), (13,15), (13,18), (13,30), (13,34),
#     (14,15), (14,18), (14,30), (14,34),
#     (15, 30), (15,34),
#     (18, 30), (18,34),
#     (30, 34),
    ]

n_wid = 20
for u, v, w in edges:
    if (u, v) in vary_edges:
        net.add_edge(u, v, width=n_wid*w, color="rgba(0, 155, 255, 0.5)")
    elif (u, v) in link_edges:
        net.add_edge(u, v, width=n_wid*w, color="rgba(255, 152, 0, 0.5)")
    else:
        net.add_edge(u, v, width=n_wid*w, color="rgba(100, 100, 100, 1)")

# 顯示網路圖
net.write_html("network_graph_visualEncoding.html")
