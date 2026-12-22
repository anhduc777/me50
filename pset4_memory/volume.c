# PSet 4: Volume - anhduc777
# Resize a WAV file

import sys

if len(sys.argv) != 4:
    print("Usage: python volume.py input.wav output.wav factor")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2]
factor = int(sys.argv[3])

# Read input file
with open(input_file, "rb") as f:
    header = f.read(44)
    data = f.read()

# Write output file
with open(output_file, "wb") as f:
    f.write(header)
    for i in range(0, len(data), 2):
        chunk = data[i:i+2]
        sample = int.from_bytes(chunk, byteorder="little", signed=True)
        sample *= factor
        if sample > 32767:
            sample = 32767
        if sample < -32768:
            sample = -32768
        f.write(sample.to_bytes(2, byteorder="little", signed=True))
