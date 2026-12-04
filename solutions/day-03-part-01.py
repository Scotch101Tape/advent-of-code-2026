from shared import get_raw_input, write_output

raw_input = get_raw_input("day-03", example_mode=False)
lines = raw_input.splitlines()

TREE_CHAR = "#"
square_count = 0

for r in range(len(lines)):
  for c in range(len(lines[r])):
    char = lines[r][c]
    if char == TREE_CHAR:
      check_r, check_c = r+1, c+1
      while check_r < len(lines) and check_c < len(lines[0]):
        right_corner, bottom_corner, far_corner = lines[r][check_c], lines[check_r][c], lines[check_r][check_c]
        if right_corner == TREE_CHAR and bottom_corner == TREE_CHAR and far_corner == TREE_CHAR:
          square_count += 1
        check_r, check_c = check_r + 1, check_c + 1

write_output("day-03-part-01", square_count)