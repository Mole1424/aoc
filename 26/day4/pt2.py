from pathlib import Path

with Path("input.txt").open() as f:
    barcodes = f.read().splitlines()
    barcodes = ["".join(barcodes)]


def find_instruction_length(barcode: str) -> int:
    for instruction_len in range(1, len(barcode) + 1):
        instruction = ["?"] * instruction_len
        valid = True
        for base_idx in range(0, len(barcode), instruction_len):
            for dx in range(instruction_len):
                if base_idx + dx >= len(barcode) or barcode[base_idx + dx] == "?":
                    continue
                elif instruction[dx] == "?":
                    instruction[dx] = barcode[base_idx + dx]
                elif instruction[dx] == barcode[base_idx + dx]:
                    continue
                else:
                    valid = False
            if not valid:
                break
        if valid:
            return instruction_len
    return len(barcode)


print(sum(find_instruction_length(barcode) for barcode in barcodes))
