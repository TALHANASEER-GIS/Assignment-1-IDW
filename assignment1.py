def idw(grid):
    # Copy the grid
    result = []
    for row in grid:
        result.append(row.copy())

    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] is None:
                # Reset the sums
                weighted_sum = 0.0
                weight_sum = 0.0

                # Find known values
                for x in range(len(grid)):
                    for y in range(len(grid[x])):
                        if grid[x][y] is not None:
                            # Calculate the weight
                            distance = ((i - x)**2 + (j - y)**2)**0.5
                            weight = 1 / distance**2
                            weighted_sum = weighted_sum + weight * grid[x][y]
                            weight_sum = weight_sum + weight
                              # Find the weighted average
                result[i][j] = weighted_sum / weight_sum

    return result


# Example grid
example_input = [
    [10.0, None, 30.0],
    [None, None, 20.0],
    [40.0, 50.0, None]
]

output = idw(example_input)
for row in output:
    print(row)

