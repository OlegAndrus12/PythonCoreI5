"""Run-length encoding (RLE): the simple compression used in fax machines and old image formats.

A row of black (B) and white (W) pixels is stored as "count + pixel" pairs.

rle_encode("WWWWBBBW")      -> "4W3B1W"
rle_decode("4W3B1W")        -> "WWWWBBBW"   (counts can have several digits: "12W")
saved_percent(original, encoded) -> how much shorter the encoded text is, in %
"""


def rle_encode(text):
    if not text:
        return ""

    result = ""
    current = text[0]
    count = 1
    for ch in text[1:]:
        if ch == current:
            count += 1
        else:
            result += f"{count}{current}"
            current = ch
            count = 1
    result += f"{count}{current}"  # the last run has no "next" letter to trigger it
    return result


def rle_decode(code):
    result = ""
    count = ""  # digits collected so far, as text: "1", then "12"
    for ch in code:
        if ch.isdigit():
            count += ch
        elif count == "":
            raise ValueError(f"missing count before {ch!r}")
        else:
            result += ch * int(count)
            count = ""
    if count:
        raise ValueError(f"count {count} at the end has no character")
    return result


def saved_percent(original, encoded):
    return round((1 - len(encoded) / len(original)) * 100)


print(rle_encode("WWWWBBBW"))  # 4W3B1W
print(rle_decode("4W3B1W"))  # WWWWBBBW
print(rle_decode("12W1B"))  # WWWWWWWWWWWWB
print(rle_encode(""))  # (empty line)
print()

row = "WWWWWWWWWWWWBWWWWWWWWWWWWBBBWWWWWWWWWWWWWWWWWWWWWWWWBWWWWWWWWWWWWWW"
encoded = rle_encode(row)
print(encoded)  # 12W1B12W3B24W1B14W
print(f"{len(row)} -> {len(encoded)} characters, saved {saved_percent(row, encoded)}%")  # 67 -> 18, saved 73%
print(rle_decode(encoded) == row)  # True: nothing was lost

# RLE only helps when there are long runs. Without them the "compressed" text grows:
text = "ABCD"
print(f"{text} -> {rle_encode(text)}, saved {saved_percent(text, rle_encode(text))}%")  # ABCD -> 1A1B1C1D, saved -100%

for bad in ["W3", "3W2"]:
    try:
        rle_decode(bad)
    except ValueError as error:
        print(f"{bad}: {error}")
