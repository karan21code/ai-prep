def euclidean_distance(point1, point2):

    if len(point1) != len(point2):
        raise ValueError("points must have the same distance dimension")

    result = 0
    for i in range(len(point1)):
        result += (point1[i] - point2[i]) ** 2
    return result ** 0.5

print(euclidean_distance([2, 3], [4,5]))