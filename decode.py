import base64
import string


def rev_step1(s):
    table = str.maketrans(
        "mlkjihgfedcbaMLKJIHGFEDCBAzyxwvutsrqponZYXWVUTSRQPON",
        "zyxwvutsrqponZYXWVUTSRQPONmlkjihgfedcbaMLKJIHGFEDCBA"
    )
    return s.translate(table)


def rev_step2(s):
    return base64.b64decode(s)


def rev_step3(s, shift=4):
    lower = string.ascii_lowercase
    shifted = lower[shift:] + lower[:shift]
    table = str.maketrans(shifted, lower)
    return s.translate(table)


reverse_steps = {
    "1": rev_step1,
    "2": rev_step2,
    "3": rev_step3,
}


def decode_secret(ciphertext):
    data = ciphertext

    while True:
        # If no prefix → final plaintext
        if len(data) == 0 or data[0] not in ("1", "2", "3"):
            try:
                # maybe still base64?
                return base64.b64decode(data)
            except:
                return data.encode()

        prefix = data[0]
        payload = data[1:]

        func = reverse_steps[prefix]
        result = func(payload)

        if isinstance(result, bytes):
            try:
                data = result.decode()
            except:
                return result  # raw final bytes
        else:
            data = result


if __name__ == "__main__":
    with open("cipher.txt") as f:
        cipher = f.read().strip()

    plaintext = decode_secret(cipher)

    with open("output.bin", "wb") as f:
        f.write(plaintext)

    print("FINISHED. Saved final plaintext in output.bin")
