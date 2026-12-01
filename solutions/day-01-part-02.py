from shared import get_raw_input, write_output

raw_input = get_raw_input("day-01", example_mode = False)

# Get freq
lines = raw_input.splitlines()
freq = {}
for line in lines:
  if line not in freq:
    freq[line] = 1
  else:
    freq[line] += 1

# Find bottom 3 freq
bottom_3 = [["", 100], ["", 100], ["", 100]]
for freq_key in freq:
  freq_value = freq[freq_key]
  if freq_value < bottom_3[0][1]:
    bottom_3[2][0] = bottom_3[1][0]
    bottom_3[2][1] = bottom_3[1][1]

    bottom_3[1][0] = bottom_3[0][0]
    bottom_3[1][1] = bottom_3[0][1]

    bottom_3[0][0] = freq_key
    bottom_3[0][1] = freq_value
  elif freq_value < bottom_3[1][1]:
    bottom_3[2][0] = bottom_3[1][0]
    bottom_3[2][1] = bottom_3[1][1]

    bottom_3[1][0] = freq_key
    bottom_3[1][1] = freq_value
  elif freq_value < bottom_3[2][1]:
    bottom_3[2][0] = freq_key
    bottom_3[2][1] = freq_value

solution = int(bottom_3[0][0]) * int(bottom_3[1][0]) * int(bottom_3[2][0])

write_output("day-01-part-02", solution)
 