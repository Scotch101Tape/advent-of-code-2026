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

# Find top 3 freq
top_3 = [["", 0], ["", 0], ["", 0]]
for freq_key in freq:
  freq_value = freq[freq_key]
  if freq_value > top_3[0][1]:
    top_3[2][0] = top_3[1][0]
    top_3[2][1] = top_3[1][1]

    top_3[1][0] = top_3[0][0]
    top_3[1][1] = top_3[0][1]

    top_3[0][0] = freq_key
    top_3[0][1] = freq_value
  elif freq_value > top_3[1][1]:
    top_3[2][0] = top_3[1][0]
    top_3[2][1] = top_3[1][1]

    top_3[1][0] = freq_key
    top_3[1][1] = freq_value
  elif freq_value > top_3[2][1]:
    top_3[2][0] = freq_key
    top_3[2][1] = freq_value

solution = int(top_3[0][0]) * int(top_3[1][0]) * int(top_3[2][0])

write_output("day-01-part-01", solution)
 