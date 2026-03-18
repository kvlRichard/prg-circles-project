from math import sqrt

def radius_sum(r1, r2):
    return r1 + r2

def euclid_distance(x1, y1, x2, y2):
    d = sqrt((x2-x1)**2+(y2-y1)**2)
    return d

def has_intersection(circle_1, circle_2):
    intersection = {"intersects":False, "intersections_count":0}
    sucet_r = radius_sum(circle_1["r"],circle_2["r"])
    euclid = euclid_distance(circle_1["x"],circle_1["y"],circle_2["x"],circle_2["y"])
    if euclid > sucet_r:
        intersection["intersects"] = False
        intersection["intersections_count"] = 0
    elif euclid < sucet_r:
        intersection["intersects"] = True
        intersection["intersections_count"] = 2
    elif euclid == sucet_r:
        intersection["intersects"] = True
        intersection["intersections_count"] = 1
    return  intersection

if __name__ == "__main__":
    print(radius_sum(2,3))
    print(has_intersection(circle_1 = {"x": 0, "y": 0, "r": 2},
circle_2 = {"x": 3, "y": 0, "r": 1}))
