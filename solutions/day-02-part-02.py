from shared import get_raw_input, write_output

raw_input = get_raw_input("day-02", example_mode=False)

ORDER = {
  "r": 0,
  "o": 1,
  "y": 2,
  "g": 3,
  "b": 4,
  "v": 5
}

instruction_count = {}
for instruction in ORDER.keys():
  instruction_count[instruction] = raw_input.count(instruction)

new_program = ""
for char in "rvbgyo":
  new_program += char * instruction_count[char]

current_pos = "r"
current_distance = 0
for char in new_program:
  if char in ORDER.keys():
    d = (ORDER[char] - ORDER[current_pos]) % len(ORDER.keys())
    current_distance += d if d != 0 else 6
    current_pos = char

write_output("day-02-part-02", current_distance)
