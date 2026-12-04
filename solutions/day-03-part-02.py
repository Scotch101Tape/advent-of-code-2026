from shared import get_raw_input, write_output

raw_input = get_raw_input("day-03", example_mode=False)
lines = raw_input.splitlines()

TREE_CHAR = "#"
square_count = 0

def rotate_clockwise(r_c_pair):
  return (r_c_pair[1], -r_c_pair[0])

def bound_check(r_c_pair):
  return 0 <= r_c_pair[0] and r_c_pair[0] < len(lines) and 0 <= r_c_pair[1] and r_c_pair[1] < len(lines[0])

for r in range(len(lines)):
  for c in range(len(lines[r])):
    char = lines[r][c]
    if char == TREE_CHAR:
      for first_corner_check_r in range(r, len(lines)):
        for first_corner_check_c in range(c + 1 if first_corner_check_r == r else 0, len(lines[0])):
          first_corner_check_char = lines[first_corner_check_r][first_corner_check_c]
          if first_corner_check_char == TREE_CHAR:
            transformation = (first_corner_check_r - r, first_corner_check_c - c)
            rotated_transformation = rotate_clockwise(transformation)
            second_corner_check_r, second_corner_check_c = first_corner_check_r + rotated_transformation[0], first_corner_check_c + rotated_transformation[1]
            if bound_check((second_corner_check_r, second_corner_check_c)):
              second_corner_check_char = lines[second_corner_check_r][second_corner_check_c]
              if second_corner_check_char == TREE_CHAR:
                rotated_transformation_2 = rotate_clockwise(rotated_transformation)
                third_corner_check_r, third_corner_check_c = second_corner_check_r + rotated_transformation_2[0], second_corner_check_c + rotated_transformation_2[1]
                if bound_check((third_corner_check_r, third_corner_check_c)):
                  third_corner_check_char = lines[third_corner_check_r][third_corner_check_c]
                  if third_corner_check_char == TREE_CHAR:
                    if third_corner_check_r >= r and third_corner_check_c >= (c + 1 if third_corner_check_r == r else 0):
                      square_count += 1

write_output("day-03-part-02", square_count)